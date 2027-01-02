"""Export questions for checking.

  python3 tools/checks/export.py ROUND --ids P35-401,P35-402   (or --section 3.5, --sub 3.5.1.4, --file pq_new.py)
  python3 tools/checks/export.py ROUND --course chem --sub 3.1.2             (chemistry questions)
  python3 tools/checks/export.py ROUND --course stats --section S2   (statistics questions; --sub S2.3 also works)

Writes to tools/checks/out/ROUND/:
  blind.md       questions and options only, figures as their text descriptions (for blind solvers)
  keyed.md       the same plus key, worked solution, wrong-option notes and current difficulty (for the examiner)
  key.json       {id: letter}
  bank_stems.md  every existing question stem in the same sections (for the repeat check)
"""
import argparse, html, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import REPO, OUT, load_questions

HEADER = ("# A-level Physics multiple-choice questions (AQA 7408 style)\n"
          "Students have the AQA data and formulae booklet (g = 9.81 N kg⁻¹, e = 1.60 × 10⁻¹⁹ C, c = 3.00 × 10⁸ m s⁻¹, h = 6.63 × 10⁻³⁴ J s, G = 6.67 × 10⁻¹¹ N m² kg⁻², ε₀ = 8.85 × 10⁻¹² F m⁻¹, μ₀ = 4π × 10⁻⁷ H m⁻¹, N_A = 6.02 × 10²³ mol⁻¹, R = 8.31 J K⁻¹ mol⁻¹, k = 1.38 × 10⁻²³ J K⁻¹, 1 u = 1.661 × 10⁻²⁷ kg = 931.5 MeV) "
          "and a calculator. The booklet also gives m_e = 9.11 × 10⁻³¹ kg, m_p = 1.673 × 10⁻²⁷ kg, m_n = 1.675 × 10⁻²⁷ kg, and the particle tables "
          "(rest energies in MeV: e± 0.510999, μ± 105.659, π± 139.576, π⁰ 134.972, K± 493.821, K⁰ 497.762, p 938.257, n 939.551; "
          "quark charge, baryon number and strangeness; lepton numbers). Maths is in LaTeX. Figures are given as text descriptions; graphs as the coordinates of the plotted lines "
          "(read values as a student would read the graph, to about the nearest half grid square).\n")


STATS_HEADER = ("# University statistics multiple-choice questions (first-year biology course, statistics with R)\n"
                "Students have a calculator but no formula sheet and no computer. R console output is shown as plain text, "
                "exactly as R printed it. Maths is in LaTeX.\n")


CHEM_HEADER = ("# A-level Chemistry multiple-choice questions (AQA 7405 style)\n"
               "Students have a calculator and the AQA data booklet: a periodic table with relative atomic masses to 1 decimal place "
               "(H 1.0, C 12.0, N 14.0, O 16.0, Na 23.0, Mg 24.3, P 31.0, Si 28.1, S 32.1, Cl 35.5, K 39.1, Ca 40.1, V 50.9, Fe 55.8, Cu 63.5, Sr 87.6, Ba 137.3) and infrared and NMR tables. "
               "It has no constants or equations. ^ marks a superscript; maths is in LaTeX. Figures are given as text descriptions.\n")


def clean(t):
    t = re.sub(r"<svg.*?<desc>(.*?)</desc>.*?</svg>", lambda m: "[Figure: " + html.unescape(m.group(1)) + "]", t, flags=re.S)
    t = re.sub(r"<svg.*?</svg>", "[Figure with no description: add a <desc> to it]", t, flags=re.S)
    t = t.replace("<br>", "\n").replace("<pre", "\n<pre").replace("</pre>", "</pre>\n")
    # keep superscripts and subscripts readable: cm^3, 10^-3, Ba^2+, C_nH_2n (plain subscripts in formulae stay inline)
    t = re.sub(r"<sup>(.*?)</sup>", r"^\1", t)
    t = t.replace("</table>", "</table>\n")
    t = re.sub(r"<tr>(.*?)</tr>", lambda m: "\n" + " | ".join(re.findall(r"<t[dh]>(.*?)</t[dh]>", m.group(1))), t)
    return html.unescape(re.sub(r"<[^>]+>", "", t)).strip()


def body(q):
    return f"\n## {q['id']} (spec {q['spec'][0]})\n{clean(q['q'])}\n" + "".join(f"{'ABCD'[i]}. {clean(o)}\n" for i, o in enumerate(q["options"]))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("round")
    ap.add_argument("--course", choices=["phys", "stats", "chem"], default="phys")
    ap.add_argument("--ids"); ap.add_argument("--section"); ap.add_argument("--sub"); ap.add_argument("--file")
    a = ap.parse_args()
    stats = a.course == "stats"
    Q = load_questions(f"{a.course}-questions.js") if a.course != "phys" else [q for q in load_questions() if q["id"].startswith("P")]
    header = {"stats": STATS_HEADER, "chem": CHEM_HEADER}.get(a.course, HEADER)
    if a.ids:
        want = set(a.ids.split(","))
    elif a.file:
        src = open(os.path.join(REPO, "tools", a.file)).read()
        want = set(re.findall(r'(?:num|txt|est|calc|word|q|n|nv|choose)\(\s*"((?:P|ST|C)\d+-\d+)"', src))
    elif a.sub:
        a.sub = ("C" if a.course == "chem" and a.sub[0] != "C" else "") + a.sub
        want = {q["id"] for q in Q if a.sub in q["spec"]}
    elif a.section:
        a.section = ("C" if a.course == "chem" else "") + a.section
        want = {q["id"] for q in Q if q["spec"][0].startswith(a.section + ".")}
        if stats: want = {q["id"] for q in Q if q["spec"][0].split(".")[0] == a.section}
    else:
        sys.exit("choose questions with --ids, --file, --sub or --section")
    sel = [q for q in Q if q["id"] in want]
    missing = want - {q["id"] for q in sel}
    if missing: sys.exit(f"not in the built bank (rebuild first?): {sorted(missing)}")
    d = os.path.join(OUT, a.round); os.makedirs(d, exist_ok=True)
    blind = header + "".join(body(q) for q in sel)
    keyed = header + "".join(body(q) + f"KEY: {'ABCD'[q['answer']]}\nSOLUTION: {clean(q['solution'])}\nWRONG-OPTION NOTES: "
                             + " | ".join(f"{'ABCD'[i]}: {w}" for i, w in enumerate(q["why"]) if w) + f"\nCURRENT DIFFICULTY: {q.get('diff')}\n" for q in sel)
    sec = (lambda s: s.split(".")[0]) if stats else (lambda s: ".".join(s.split(".")[:2]))
    secs = {sec(q["spec"][0]) for q in sel}
    stems = "# Stems of every question in the same sections, for the repeat check\n" + "".join(
        f"\n{q['id']} ({q['spec'][0]}): " + clean(q["q"])[:300].replace("\n", " ") for q in Q if sec(q["spec"][0]) in secs and q["id"] not in want)
    open(os.path.join(d, "blind.md"), "w").write(blind)
    open(os.path.join(d, "keyed.md"), "w").write(keyed)
    open(os.path.join(d, "bank_stems.md"), "w").write(stems)
    json.dump({q["id"]: "ABCD"[q["answer"]] for q in sel}, open(os.path.join(d, "key.json"), "w"), indent=0)
    bad = [q["id"] for q in sel if "no description" in clean(q["q"]) + "".join(clean(o) for o in q["options"])]
    print(f"{len(sel)} questions -> {d}" + (f"\nWARNING: figures without a description: {bad}" if bad else ""))


if __name__ == "__main__":
    main()
