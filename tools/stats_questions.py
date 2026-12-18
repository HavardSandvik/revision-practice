r"""Statistics and R multiple-choice bank (university statistics with R, for life scientists).

Run:  python3 tools/stats_questions.py
Writes stats-spec.js and stats-questions.js after checking every question.

Questions live in tools/sq_*.py, run here in name order in this file's namespace, so they can use the helpers below.
R output shown in questions is real: it comes from R via tools/stats_r.py and is cached in tools/stats_r_out.json.

Rules enforced by the build:
- 4 options; every wrong option carries a note of the mistake it represents.
- Numeric questions: the key is recomputed here, must match exactly one option, and the other options must
  differ from it by more than 3%; each distractor listed in `wrongvals` must equal its option.
- Every question is tagged with a sub-topic from tools/stats_spec.py.
"""
import html, json, math, os, sys
from math import sqrt, comb, exp, log, log10

_here = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, _here)
import stats_spec
from stats_r import R
import stats_r

SQ = []


# ------------------------------------------------------------------ formatting
def _rounded(v, dp):
    from decimal import Decimal, ROUND_HALF_UP
    q = Decimal(1).scaleb(-dp)
    return float(Decimal(repr(v)).quantize(q, rounding=ROUND_HALF_UP))


def f(v, dp):
    """A number to `dp` decimal places, rounding halves up, with a proper minus sign."""
    s = f"{_rounded(v, dp):.{dp}f}"
    if s.startswith("-") and float(s) == 0:
        s = s[1:]
    return s.replace("-", "−")


def code(s):
    """Inline R code."""
    return f"<code>{html.escape(s)}</code>"


def rout(text, cmd=None, prompt=True):
    """A block of R console output, optionally preceded by the command (shown with R's > and + prompts,
    or as a plain script when prompt=False)."""
    lines = []
    if cmd:
        for i, l in enumerate(cmd.strip("\n").split("\n")):
            lines.append((("> " if i == 0 else "+ ") if prompt else "") + l)
    if text:
        lines.append(text.expandtabs(8))
    return '<pre class="rout">' + html.escape("\n".join(lines)) + "</pre>"


def table(rows, head=None):
    """A small data table: rows of cells (strings or numbers)."""
    h = "<table class=\"dtab\">"
    if head:
        h += "<tr>" + "".join(f"<th>{c}</th>" for c in head) + "</tr>"
    for r in rows:
        h += "<tr>" + "".join(f"<td>{c}</td>" for c in r) + "</tr>"
    return h + "</table>"


# ------------------------------------------------------------------ question helpers
def _check_why(id, why, a):
    assert len(why) == 4 and why[a] is None and all(why[i] for i in range(4) if i != a), f"{id}: why notes incomplete"
    assert not any(w and "..." in w for w in why), f"{id}: unfinished note"


def q(id, sub, stem, options, answer, why, solution, kind="concept", diff=2, ordered=False):
    """Worded question. `answer` is a letter. The build may move the key to balance A-D unless ordered=True."""
    a = "ABCD".index(answer)
    assert len(options) == 4 and len(set(options)) == 4, f"{id}: need 4 different options"
    _check_why(id, why, a)
    SQ.append(dict(id=id, spec=[sub], q=stem, options=options, answer=a, why=why,
                   solution=solution, kind=kind, diff=diff, ordered=ordered))


def n(id, sub, stem, values, correct, dp, why, solution, kind="calc", diff=2, wrongvals=None, unit="", fmt=None):
    """Numeric question. `values` are the four option values in ascending order; `correct` is recomputed from
    the data. Options are shown to `dp` decimal places (or with fmt(v) if given) followed by `unit`."""
    assert values == sorted(values), f"{id}: options not ascending"
    show = fmt or (lambda v: f(v, dp))
    rv = [_rounded(v, dp) for v in values]
    hits = [i for i, v in enumerate(rv) if v == _rounded(correct, dp)]
    assert len(hits) == 1, f"{id}: computed {correct} (shown {_rounded(correct, dp)}) matches options {hits} of {rv}"
    a = hits[0]
    for i, v in enumerate(values):
        if i != a:
            assert abs(v - correct) > 0.03 * abs(correct), f"{id}: option {i} ({v}) too close to the answer {correct}"
    _check_why(id, why, a)
    for i, v in (wrongvals or {}).items():
        assert i != a and _rounded(v, dp) == rv[i], f"{id}: distractor {i} is {rv[i]} but its mistake gives {_rounded(v, dp)}"
    opts = [show(v) + unit for v in values]
    assert len(set(opts)) == 4, f"{id}: options look the same when shown: {opts}"
    SQ.append(dict(id=id, spec=[sub], q=stem, options=opts, answer=a, why=why,
                   solution=solution, kind=kind, diff=diff, numeric=True))


def nv(id, sub, stem, pairs, correct, dp, solution, **kw):
    """Numeric question from (value, note) pairs in any order; the note is None for the key. Sorted here."""
    pairs = sorted(pairs, key=lambda p: p[0])
    wv = {i: v for i, (v, w) in enumerate(pairs) if w is not None}
    n(id, sub, stem, [v for v, _ in pairs], correct, dp, [w for _, w in pairs], solution, wrongvals=wv, **kw)


def summary_vals(out):
    """The six numbers printed by R's summary() of a numeric vector."""
    nums = out.strip().split("\n")[-1].split()
    return dict(zip(["min", "q1", "med", "mean", "q3", "max"], map(float, nums)))


# ------------------------------------------------------------------ the questions
import glob as _glob
for _f in sorted(_glob.glob(os.path.join(_here, "sq_*.py"))):
    exec(compile(open(_f).read(), _f, "exec"))


# ------------------------------------------------------------------ answer-letter balance
def _autobalance(qs):
    """Spread keys over A-D within each sub-topic by moving the key of unordered worded questions."""
    from collections import Counter
    by = {}
    for x in qs:
        by.setdefault(x["spec"][0], []).append(x)
    for items in by.values():
        cnt = Counter(x["answer"] for x in items)
        target = len(items) / 4
        for x in items:
            if x.get("numeric") or x.get("ordered"):
                continue
            low = min(range(4), key=lambda k: cnt[k])
            if cnt[x["answer"]] - target > 0.5 and cnt[low] < target - 0.5:
                t, a = low, x["answer"]
                for k in ("options", "why"):
                    x[k][t], x[k][a] = x[k][a], x[k][t]
                cnt[a] -= 1; cnt[t] += 1; x["answer"] = t


def main():
    leaves = stats_spec.leaf_ids()
    titles = {i: t for _, _, subs in stats_spec.SECTIONS for i, t in subs}
    _autobalance(SQ)
    rated_path = os.path.join(_here, "stats_difficulty.json")
    rated = json.load(open(rated_path)) if os.path.exists(rated_path) else {}
    for x in SQ:
        x["diff"] = rated.get(x["id"], x["diff"])
    ids = [x["id"] for x in SQ]
    dup = {i for i in ids if ids.count(i) > 1}
    assert not dup, f"duplicate ids {dup}"
    for x in SQ:
        assert x["spec"][0] in leaves, f"{x['id']}: unknown sub-topic {x['spec']}"
        assert x["id"].startswith("ST" + x["spec"][0][1] + "-"), f"{x['id']}: id prefix does not match {x['spec'][0]}"
        x.update(module="stats", level="uni", fixed=True, topic=titles[x["spec"][0]])
    stats_r.save()

    from collections import Counter
    print(f"{len(SQ)} questions")
    for sec, title, subs in stats_spec.SECTIONS:
        for i, t in subs:
            qs = [x for x in SQ if x["spec"][0] == i]
            d = Counter(x["diff"] for x in qs)
            keys = Counter("ABCD"[x["answer"]] for x in qs)
            warn = "  <- fewer than 4 exam-level" if d[2] + d[3] < 4 else ""
            print(f"  {i:5} {len(qs):3}  diff {d[1]}/{d[2]}/{d[3]}  keys " + " ".join(f"{k}{keys[k]}" for k in "ABCD") + f"  {t}{warn}")

    root = os.path.dirname(_here)
    with open(os.path.join(root, "stats-spec.js"), "w") as fh:
        fh.write("// Generated by tools/stats_questions.py from tools/stats_spec.py.\nwindow.STATS_SPEC = " + json.dumps(stats_spec.as_json()) + ";\n")
    with open(os.path.join(root, "stats-questions.js"), "w") as fh:
        fh.write("// Generated by tools/stats_questions.py. Edit there, not here.\nwindow.STATS_QUESTIONS = " + json.dumps(SQ, indent=1, ensure_ascii=False) + ";\n")


if __name__ == "__main__":
    main()
