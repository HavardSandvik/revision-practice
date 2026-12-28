import sys, os, json
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from common import REPO, OUT, route, launch, watch_errors

SITE = sys.argv[1]
os.makedirs(OUT, exist_ok=True)


errors = []
KEY = "esat-practice-v1"
with sync_playwright() as p:
    b = launch(p)
    pg = b.new_page(viewport={"width": 1000, "height": 900})
    watch_errors(pg, errors)
    pg.route("**/*", route)

    # old ESAT-only progress must survive
    pg.goto(SITE + "/index.html"); pg.wait_for_timeout(300)
    pg.evaluate(f"""() => localStorage.setItem('{KEY}', JSON.stringify({{version:1, sets:{{'m1-1':{{done:true,best:7}}}}, attempts:[], q:{{}}, modules:null, current:null}}))""")
    pg.reload(); pg.wait_for_timeout(700)
    assert "ESAT practice" in pg.inner_text("h1")
    assert "best 7/10" in pg.inner_text("body")

    # switch to physics
    pg.click('#tabs [data-tab="phys"]'); pg.wait_for_timeout(300)
    assert "A-level Physics" in pg.inner_text("h1")
    assert pg.locator(".tile").count() == 36, pg.locator(".tile").count()   # Y12: 3+11+6+10+6
    pg.screenshot(path=f"{OUT}/p1-overview.png", full_page=True)

    # topic view, mark covered and confidence
    pg.click('.tile[data-id="3.4.1.6"]'); pg.wait_for_timeout(200)
    assert "3.4.1.6 Momentum" in pg.inner_text("h1")
    pg.click('[data-act="covered"]'); pg.click('[data-act="conf"][data-v="green"]'); pg.wait_for_timeout(100)
    st = pg.evaluate(f"JSON.parse(localStorage.getItem('{KEY}')).phys")
    assert st["covered"]["3.4.1.6"] and st["conf"]["3.4.1.6"] == "green"
    pg.screenshot(path=f"{OUT}/p2-topic.png", full_page=True)

    # practise: answer 3 right, 5 wrong
    pg.click('[data-act="pstart"][data-full]'); pg.wait_for_timeout(400)
    pass
    cur = pg.evaluate(f"JSON.parse(localStorage.getItem('{KEY}')).current")
    assert len(cur["qs"]) == 10 and all(q.startswith("P34-6") for q in cur["qs"])
    PQ = {q["id"]: q for q in pg.evaluate("window.PHYS_QUESTIONS")}
    for i, qid in enumerate(cur["qs"]):
        assert cur["order"][qid] == [0, 1, 2, 3]   # AQA order kept
        ans = PQ[qid]["answer"] if i < 3 else (PQ[qid]["answer"] + 1) % 4
        pg.locator(".opt").nth(ans).click()
        if i == 0: pg.screenshot(path=f"{OUT}/p3-question.png", full_page=True)
        if i < 9: pg.click('[data-act="next"]')
    pg.click('[data-act="finish"]'); pg.wait_for_timeout(400)
    assert "3/10" in pg.inner_text(".score")
    assert pg.locator(".why").count() == 7
    # report a problem
    pg.locator('[data-act="report"]').first.click()
    pg.locator("textarea").first.fill("Test report")
    pg.click('[data-act="report-save"]'); pg.wait_for_timeout(100)
    assert len(pg.evaluate(f"JSON.parse(localStorage.getItem('{KEY}')).reports")) == 1
    pg.screenshot(path=f"{OUT}/p4-review.png", full_page=True)

    # back to topics: momentum is red; mismatch message in topic view
    pg.click('[data-act="home"]'); pg.wait_for_timeout(200)
    assert "red" in pg.get_attribute('.tile[data-id="3.4.1.6"]', "class")
    pg.click('.tile[data-id="3.4.1.6"]'); pg.wait_for_timeout(100)
    assert "misconception" in pg.inner_text("body")
    pg.click('[data-act="home"]'); pg.wait_for_timeout(100)

    # suggested next prioritises covered red topic
    assert "3.4.1.6" in pg.inner_text(".sug")
    pg.click('[data-act="pweak"]'); pg.wait_for_timeout(300)
    cur = pg.evaluate(f"JSON.parse(localStorage.getItem('{KEY}')).current")
    assert all(PQ[q]["spec"][0] == "3.4.1.6" for q in cur["qs"]), cur["qs"]  # only one covered topic
    pg.click("#home-link"); pg.click('[data-act="abandon"]'); pg.wait_for_timeout(100)

    # year 13 + option
    pg.click('[data-act="years"][data-v="all"]'); pg.wait_for_timeout(100)
    n13 = pg.locator(".tile").count()
    pg.click('[data-act="option"][data-v="3.9"]'); pg.wait_for_timeout(100)
    assert pg.locator(".tile").count() == n13 + 3
    pg.click('.tile[data-id="3.9.1"]'); pg.wait_for_timeout(100)  # no questions written for this option
    assert "coming soon" in pg.inner_text("body")
    pg.click('[data-act="home"]'); pg.wait_for_timeout(100)
    # the option picker works in the Year 12 view too, and one option shows at a time
    pg.click('[data-act="years"][data-v="12"]'); pg.wait_for_timeout(100)
    assert pg.locator('.tile[data-id^="3.9."]').count() == 3 and pg.locator('.tile[data-id^="3.6."]').count() == 0
    pg.click('[data-act="option"][data-v="3.12"]'); pg.wait_for_timeout(100)
    assert pg.locator('.tile[data-id^="3.12."]').count() == 15 and pg.locator('.tile[data-id^="3.9."]').count() == 0
    pg.click('.tile[data-id="3.12.3.3"]'); pg.wait_for_timeout(100)
    assert "Time dilation" in pg.inner_text("body") and "coming soon" not in pg.inner_text("body")
    pg.click('[data-act="home"]'); pg.wait_for_timeout(100)
    pg.screenshot(path=f"{OUT}/p-option.png", full_page=True)
    pg.click('[data-act="option"][data-v="3.12"]'); pg.wait_for_timeout(100)
    assert pg.locator('.tile[data-id^="3.12."]').count() == 0

    # ESAT still intact, tabs remembered
    pg.click('#tabs [data-tab="esat"]'); pg.wait_for_timeout(200)
    assert "ESAT practice" in pg.inner_text("h1")
    pg.reload(); pg.wait_for_timeout(500)
    assert "ESAT practice" in pg.inner_text("h1")
    pg.click('#tabs [data-tab="phys"]'); pg.wait_for_timeout(200)

    # mobile
    pg.set_viewport_size({"width": 390, "height": 844}); pg.wait_for_timeout(200)
    pg.screenshot(path=f"{OUT}/p5-overview-mobile.png", full_page=True)
    pg.click('.tile[data-id="3.4.1.3"]'); pg.click('[data-act="pstart"]'); pg.wait_for_timeout(400)
    cur = pg.evaluate(f"JSON.parse(localStorage.getItem('{KEY}')).current")
    gi = next((i for i, q in enumerate(cur["qs"]) if "<svg" in PQ[q]["q"]), None)
    if gi is None:  # questions are drawn at random: put a graph question in if none came up
        gi, gid = 1, next(q for q in PQ if "3.4.1.3" in PQ[q]["spec"] and "<svg" in PQ[q]["q"])
        pg.evaluate("""([k, i, id]) => { const s = JSON.parse(localStorage.getItem(k)); s.current.qs[i] = id; s.current.order[id] = [0, 1, 2, 3]; localStorage.setItem(k, JSON.stringify(s)); }""", [KEY, gi, gid])
        pg.reload(); pg.wait_for_timeout(400)
    pg.click(f'[data-act="go"][data-i="{gi}"]'); pg.wait_for_timeout(300)
    pg.screenshot(path=f"{OUT}/p6-graph-mobile.png", full_page=True)

    # every physics question renders without KaTeX errors
    bad = pg.evaluate("""() => {
      const out = [];
      for (const q of window.PHYS_QUESTIONS) {
        const d = document.createElement('div');
        d.innerHTML = q.q + q.options.join(' ') + q.solution;
        renderMathInElement(d, {delimiters:[{left:'\\\\(',right:'\\\\)',display:false}], throwOnError:false});
        if (d.querySelector('.katex-error') || /\\\\\\(/.test(d.textContent)) out.push(q.id);
      }
      return out; }""")
    assert not bad, f"KaTeX problems: {bad}"
    b.close()
print("errors:", errors)
print("ALL PHYSICS TESTS PASSED" if not errors else "page errors present")
