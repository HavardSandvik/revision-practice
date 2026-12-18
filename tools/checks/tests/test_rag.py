import sys, os, json
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from common import REPO, OUT, route, launch, watch_errors
SITE = sys.argv[1]
Q = json.loads((lambda s: s[s.index('['):s.rstrip().rindex(']')+1])(open(os.path.join(REPO, 'physics-questions.js')).read()))
sub = "3.5.1.4"
warm = [q['id'] for q in Q if sub in q['spec'] and q['diff'] == 1]
exam = [q['id'] for q in Q if sub in q['spec'] and q['diff'] >= 2]
DAY = 864e5
def state(entries):
    hist = {}
    for e in entries:
        qid, t, c = e[:3]; d = {"t": t, "c": c}
        if len(e) > 3: d["s"] = e[3]
        hist.setdefault(qid, []).append(d)
    return {"version": 1, "tab": "phys", "phys": {"covered": {}, "conf": {}, "hist": hist, "years": "12"}}
def run(pg, entries):
    pg.evaluate("s => localStorage.setItem('esat-practice-v1', s)", json.dumps(state(entries))); pg.reload(); pg.wait_for_timeout(300)
    t = pg.locator(f'.tile[data-id="{sub}"]'); cls = t.get_attribute("class"); return [c for c in ("green", "amber", "red", "grey") if c in cls.split()][0], t.inner_text()
with sync_playwright() as p:
    b = launch(p)
    pg = b.new_page(); pg.route("**/*", route); pg.goto(SITE + "/index.html"); pg.wait_for_timeout(300)
    now = pg.evaluate("Date.now()")
    W = lambda n, t0=0, c=True: [(warm[i % len(warm)], now - t0 - i * 1000, c) for i in range(n)]
    X = lambda n, t0=0, right=None: [(exam[i], now - t0 - (100 + i) * 1000, True if right is None else i < right) for i in range(n)]
    cases = [
        ("3 right: grey", W(3), "grey"),
        ("4/4 warm-ups: amber (few questions)", W(4), "amber"),
        ("8/8 warm-ups: amber (no exam level)", W(8), "amber"),
        ("5 warm + 3 exam all right: amber (needs 4 exam)", W(5) + X(3), "amber"),
        ("5 warm + 4 exam all right: green", W(5) + X(4), "green"),
        ("6 warm + 3 of 4 exam right: green (75%)", W(6) + [(exam[i], now - (100 + i) * 1000, i != 3) for i in range(4)], "green"),
        ("8 warm + 2 of 3 exam right: amber", W(8) + X(3, right=2), "amber"),
        ("same 4 warm-ups twice each: amber (not enough different questions)", [(warm[i % 3], now - i * 1000, True) for i in range(9)] + X(4), "amber"),
        ("green set 30 days old: amber", W(5, 30 * DAY) + X(4, 30 * DAY), "amber"),
        ("faded, then 1 new wrong answer: amber", W(5, 30 * DAY) + X(4, 30 * DAY) + [(exam[5], now, False)], "amber"),
        ("faded, then 4 new right answers: green", W(5, 30 * DAY) + X(4, 30 * DAY) + [(exam[k], now - k, True) for k in range(4)], "green"),
        ("same timestamps keep working", [(q, now, True) for q in warm[:5] + exam[:4]], "green"),
        ("green answers but slow (3 min each): amber", [(q, now - k, True) for k, q in enumerate(warm[:5])] + [(exam[i], now - (100 + i) * 1000, True, 180) for i in range(4)], "amber"),
        ("green answers at 100 s each: green", [(q, now - k, True) for k, q in enumerate(warm[:5])] + [(exam[i], now - (100 + i) * 1000, True, 100) for i in range(4)], "green"),
        ("mostly wrong: red", [(exam[i], now - i * 1000, i < 2) for i in range(8)], "red"),
    ]
    bad = 0
    for name, ents, want in cases:
        got, txt = run(pg, ents); ok = got == want; bad += not ok
        print(("ok  " if ok else "FAIL"), name, "->", got, "|", txt.replace("\n", " / "))
    b.close()
assert not bad
print("RAG TESTS PASSED")
