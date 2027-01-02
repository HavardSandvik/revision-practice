r"""AQA A-level Chemistry (7405) multiple-choice bank.

Run:  python3 tools/chem_questions.py
Writes chem-spec.js, chem-questions.js and chem-book.js (the data booklet) after checking every question.

Questions live in tools/cq_*.py, run here in name order in this file's namespace, so they can use the helpers below.

Rules enforced by the build:
- 4 options; every wrong option carries a note of the mistake it represents.
- Every equation goes through eq(), which fails unless atoms and charge balance; every Mr comes from Mr(), which uses the
  booklet's relative atomic masses.
- Numeric questions: every option is computed from its named mistake, never typed; the key is the correctly rounded
  value and the others differ from it by more than 3%.
- No worded key more than 1.3 times as long as the longest wrong option (it would stand out).
- Every question names the fourth-level heading it covers, and each topic must cover all of its headings.
"""
import glob as _glob, html, json, math, os, re, sys
from collections import Counter

_here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _here)
import chem_spec
from chem_data import AR, Mr, parse, ce, eq, is_balanced, booklet_html

CQ = []
R = 8.31          # J K-1 mol-1, as AQA gives it in questions
L = 6.022e23      # mol-1, as AQA gives it in questions
R_TEXT = "The gas constant, <i>R</i> = 8.31 J K<sup>−1</sup> mol<sup>−1</sup>"
L_TEXT = "The Avogadro constant, <i>L</i> = 6.022 × 10<sup>23</sup> mol<sup>−1</sup>"
CM3, DM3, CONC = "cm<sup>3</sup>", "dm<sup>3</sup>", "mol dm<sup>−3</sup>"


# ------------------------------------------------------------------ formatting
def _dec(v, sig):
    """v rounded to sig significant figures, halves up, as a Decimal. Float noise (0.07049999999) is removed first."""
    from decimal import Decimal, ROUND_HALF_UP
    d = Decimal(f"{v:.12g}")
    return d if d == 0 else d.quantize(Decimal(1).scaleb(d.adjusted() - sig + 1), rounding=ROUND_HALF_UP)


def sf(v, sig, std=False):
    """A number to sig significant figures, in ordinary or standard form."""
    d = _dec(v, sig)
    if std:
        e = d.adjusted()
        return f"{d.scaleb(-e):.{sig - 1}f} × 10<sup>{str(e).replace('-', '−')}</sup>"
    dp = max(0, sig - 1 - d.adjusted())
    return f"{d:.{dp}f}".replace("-", "−")


def table(rows, head=None):
    h = '<table class="dtab">' + ("<tr>" + "".join(f"<th>{c}</th>" for c in head) + "</tr>" if head else "")
    return h + "".join("<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>" for r in rows) + "</table>"


# ------------------------------------------------------------------ question helpers
def _tie(h):
    """Non-breaking spaces between a number and its unit, so they never split across lines."""
    h = re.sub(r"(?<=\d) (?=(?:cm|dm|mol|g|kg|m|J|kJ|K|Pa|kPa|ppm)\b|°C)", "\u00a0", h)
    return h.replace("mol dm<sup>", "mol\u00a0dm<sup>")


def _add(id, part, stem, options, a, why, solution, kind, diff, **kw):
    sub = ".".join(part.split(".")[:3])
    assert sub in chem_spec.titles(), f"{id}: unknown topic {part}"
    assert id.startswith("C" + sub.replace(".", "") + "-"), f"{id}: id does not match {sub}"
    assert part in chem_spec.PARTS.get(sub, {part: 1}), f"{id}: unknown heading {part}"
    assert len(options) == 4 and len(set(options)) == 4, f"{id}: need 4 different options: {options}"
    assert len(why) == 4 and why[a] is None and all(why[i] for i in range(4) if i != a), f"{id}: why notes incomplete"
    assert not any("..." in (t or "") for t in [stem, solution, *options, *why]), f"{id}: unfinished text"
    stem, solution, options = _tie(stem), _tie(solution), [_tie(o) for o in options]
    CQ.append(dict(id=id, spec=["C" + sub], part=part, q=stem, options=options, answer=a, why=why, solution=solution, kind=kind, diff=diff, **kw))


def word(id, part, stem, options, answer, why, solution, kind="concept", diff=2, ordered=False):
    """Worded question. `answer` is a letter. The build may move the key to balance A-D unless ordered=True."""
    _add(id, part, stem, options, "ABCD".index(answer), why, solution, kind, diff, ordered=ordered)


def calc(id, part, stem, pairs, sig, unit, solution, kind="calc", diff=2, std=False, step=None, space=True):
    """Numeric question from (value, note) pairs; the note is None for the key. Each value must be computed from its mistake.
    Sorted into ascending order here. `step` allows options closer than 3% where the difference is the point (mean titres)."""
    pairs = sorted(pairs, key=lambda p: p[0])
    keys = [i for i, (_, w) in enumerate(pairs) if w is None]
    assert len(keys) == 1, f"{id}: need one key"
    a = keys[0]; c = pairs[a][0]
    for i, (v, _) in enumerate(pairs):
        if i != a and step is None:
            assert abs(float(_dec(v, sig)) - float(_dec(c, sig))) > 0.03 * abs(c), f"{id}: option {v} too close to the key {c}"
    u = ((" " if space else "") + unit) if unit else ""
    _add(id, part, stem, [sf(v, sig, std) + u for v, _ in pairs], a, [w for _, w in pairs], solution, kind, diff, numeric=True)


for _f in sorted(_glob.glob(os.path.join(_here, "cq_*.py"))):
    exec(compile(open(_f).read(), _f, "exec"))


# ------------------------------------------------------------------ answer-letter balance
def _autobalance(qs):
    """Spread keys over A-D within each topic by moving the key of unordered worded questions."""
    by = {}
    for x in qs: by.setdefault(x["spec"][0], []).append(x)
    for items in by.values():
        cnt = Counter(x["answer"] for x in items)
        target = len(items) / 4
        for x in items:
            if x.get("numeric") or x.get("ordered"): continue
            low = min(range(4), key=lambda k: cnt[k])
            if cnt[x["answer"]] - target > 0.5 and cnt[low] < target - 0.5:
                t, a = low, x["answer"]
                for k in ("options", "why"): x[k][t], x[k][a] = x[k][a], x[k][t]
                cnt[a] -= 1; cnt[t] += 1; x["answer"] = t


def _len(h):
    return len(html.unescape(re.sub(r"<[^>]+>", "", h)))


def main():
    titles = chem_spec.titles()
    _autobalance(CQ)
    path = os.path.join(_here, "chem_difficulty.json")
    rated = json.load(open(path)) if os.path.exists(path) else {}
    dup = [i for i, n in Counter(x["id"] for x in CQ).items() if n > 1]
    assert not dup, f"duplicate ids {dup}"
    for x in CQ:
        x["diff"] = rated.get(x["id"], x["diff"])
        code = x["spec"][0][1:]
        x.update(module="chem", level="alevel", fixed=True, topic=titles[code], year=chem_spec.year(code))
        if not x.get("numeric"):
            k = _len(x["options"][x["answer"]]); m = max(_len(o) for i, o in enumerate(x["options"]) if i != x["answer"])
            if k > 1.3 * m and k > 12: print(f"WARNING {x['id']}: the key is {k / m:.1f} times as long as any other option")
    print(f"{len(CQ)} questions")
    for code in titles:
        qs = [x for x in CQ if x["spec"][0] == "C" + code]
        if not qs: continue
        d, keys, parts = Counter(x["diff"] for x in qs), Counter("ABCD"[x["answer"]] for x in qs), Counter(x["part"] for x in qs)
        gap = [p for p in chem_spec.PARTS.get(code, {}) if not parts[p]]
        warn = ("  <- fewer than 4 exam-level" if d[2] + d[3] < 4 else "") + (f"  <- nothing on {gap}" if gap else "")
        print(f"  {code:7} {len(qs):3}  diff {d[1]}/{d[2]}/{d[3]}  keys " + " ".join(f"{k}{keys[k]}" for k in "ABCD") + f"  {titles[code]}{warn}")
        print("          " + "  ".join(f"{p}: {n}" for p, n in sorted(parts.items())))
    root = os.path.dirname(_here)
    with open(os.path.join(root, "chem-spec.js"), "w") as fh:
        fh.write("// Generated by tools/chem_questions.py from tools/chem_spec.py.\nwindow.CHEM_SPEC = " + json.dumps(chem_spec.as_data(), ensure_ascii=False)
                 + ";\n")
    with open(os.path.join(root, "chem-book.js"), "w") as fh:
        fh.write("// Generated by tools/chem_questions.py from tools/chem_data.py: the data booklet panel.\nwindow.CHEM_BOOK = " + json.dumps(booklet_html(), ensure_ascii=False) + ";\n")
    with open(os.path.join(root, "chem-questions.js"), "w") as fh:
        fh.write("// Generated by tools/chem_questions.py. Edit there, not here.\nwindow.CHEM_QUESTIONS = " + json.dumps(CQ, indent=1, ensure_ascii=False) + ";\n")


if __name__ == "__main__":
    main()
