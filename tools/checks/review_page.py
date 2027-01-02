"""Build the review page the owner uses for the final check.

  python3 tools/checks/review_page.py ROUND --ids ... | --file pq_new.py | --sub 3.5.1.4 | --section 3.5  \
      [--reviews review1.json review2.json] [--solvers solver1.json solver2.json] [--figs fig.json] \
      [--title "..."] [--summary summary.html]
  python3 tools/checks/review_page.py ROUND --course stats --section S2 ...   (statistics questions)

Inputs live in tools/checks/out/ROUND/. Examiner JSON: {id: {verdict, difficulty, issues, suggested_fix}}; only
fix/reject verdicts become notes, shown as the issue and the reviewer's suggestion (so apply the fixes first). Pass the
checkers' own records: never edit their answers, verdicts or flags. Solver flags and figure problems are shown as flags.
--summary is an HTML fragment (headings, a table of the checks run and their results, an honest note on level).
Output: tools/checks/out/ROUND/review.html, self-contained; publish it as an artifact or send the file.
"""
import argparse, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import REPO, OUT, load_questions

ap = argparse.ArgumentParser()
ap.add_argument("round"); ap.add_argument("--course", choices=["phys", "stats", "chem"], default="phys"); ap.add_argument("--ids"); ap.add_argument("--file"); ap.add_argument("--section"); ap.add_argument("--sub")
ap.add_argument("--reviews", nargs="*", default=[]); ap.add_argument("--solvers", nargs="*", default=[]); ap.add_argument("--figs")
ap.add_argument("--title", default="Physics questions for review"); ap.add_argument("--summary")
a = ap.parse_args()
d = os.path.join(OUT, a.round)
stats = a.course == "stats"
sec = (lambda s: s.split(".")[0]) if stats else (lambda s: s.rsplit(".", 2)[0])
Q = load_questions(f"{a.course}-questions.js") if a.course != "phys" else [q for q in load_questions() if q["id"].startswith("P")]
if a.ids: want = set(a.ids.split(","))
elif a.file: want = set(re.findall(r'(?:num|txt|est|calc|word|q|n|nv|choose)\(\s*"((?:P|ST|C)\d+-\d+)"', open(os.path.join(REPO, "tools", a.file)).read()))
elif a.sub:
    a.sub = ("C" if a.course == "chem" and a.sub[0] != "C" else "") + a.sub
    want = {q["id"] for q in Q if a.sub in q["spec"]}
elif a.section: want = {q["id"] for q in Q if sec(q["spec"][0]) in a.section.split(",")}
else: sys.exit("choose questions with --ids, --file or --section")
spec = load_questions({"stats": "stats-spec.js", "chem": "chem-spec.js"}.get(a.course, "physics-spec.js"))
subs = {s["id"]: s["title"] for sec in spec for s in sec.get("subs", [])}
secs = {sec(q["spec"][0]) for q in Q if q["id"] in want}
srcs = "".join(open(os.path.join(REPO, "tools", f)).read() for f in os.listdir(os.path.join(REPO, "tools")) if f.endswith(".py"))
numeric = set(re.findall(r'num\(\s*"(P\d+-\d+)"', srcs)) | set(re.findall(r'est\(\s*"(P\d+-\d+)"', srcs))
reviews = [(f"Review {k + 1}", json.load(open(os.path.join(d, f)))) for k, f in enumerate(a.reviews)]
solvers = [(os.path.splitext(f)[0], json.load(open(os.path.join(d, f)))) for f in a.solvers]
figs = json.load(open(os.path.join(d, a.figs))) if a.figs else {}
key = {q["id"]: "ABCD"[q["answer"]] for q in Q}
out = []
for q in Q:
    if sec(q["spec"][0]) not in secs: continue
    i, batch = q["id"], q["id"] in want
    notes, flags = [], []
    if batch:
        for lab, r in reviews:
            v = r.get(i)
            if v and v.get("verdict") != "ok":
                notes.append({"round": lab, "issues": v.get("issues", [])[:3], "fix": "Reviewer's suggestion: " + (v.get("suggested_fix") or "none given") + " (The question shown is the version after this review.)"})
        f = figs.get(i)
        if f and not f.get("figure_ok", True):
            notes.append({"round": "Diagram review", "issues": f.get("issues", [])[:2], "fix": "The figure shown is the version after this review."})
        for name, s in solvers:
            v = s.get(i)
            if v and v.get("answer") != key[i]: flags.append(f"{name} answered {v['answer']} (key {key[i]})")
            elif v and v.get("flag"): flags.append(f"{name} ({v.get('confidence', '?')} confidence, answer matched the key): {v['flag']}")
    out.append({"id": i, "spec": q["spec"], "q": q["q"], "options": q["options"], "answer": q["answer"], "why": q["why"],
                "solution": q["solution"], "kind": q["kind"], "diff": q.get("diff", 2), "notes": notes, "flags": flags,
                "code": i in numeric or bool(q.get("numeric")), "fig": "<svg" in q["q"] + "".join(q["options"]), "batch": batch})
head = (f'<span class="tab">For your final check</span>\n<h1>{a.title}</h1>\n'
        + (open(os.path.join(d, a.summary)).read() if a.summary else "")
        + '\n<h2>Where to look first</h2>\n<ul class="look" id="look"></ul>\n')
t = open(os.path.join(os.path.dirname(__file__), "review_template.html")).read()
data = json.dumps({"q": out, "subs": subs}, ensure_ascii=False).replace("</", "<\\/")
html = t.replace("__TITLE__", a.title).replace("__HEAD__", head).replace("__DATA__", data)
open(os.path.join(d, "review.html"), "w").write(html)
print(sum(q["batch"] for q in out), "questions in the batch ->", os.path.join(d, "review.html"))
