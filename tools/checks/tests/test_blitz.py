import sys, os, json
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from common import REPO, OUT, route, launch, watch_errors
SITE = sys.argv[1]
KEY = "esat-practice-v1"
errors = []
with sync_playwright() as p:
    b = launch(p)
    pg = b.new_page(viewport={"width": 1000, "height": 900}); pg.route("**/*", route)
    watch_errors(pg, errors)
    pg.goto(SITE + "/index.html"); pg.evaluate(f"localStorage.clear(); localStorage.setItem('{KEY}', JSON.stringify({{version:1,tab:'phys'}}))"); pg.reload(); pg.wait_for_timeout(400)
    PQ = {q["id"]: q for q in pg.evaluate("window.PHYS_QUESTIONS")}

    # the blitz is the default: 4 questions, 2 warm-ups then 2 exam level, a 5-minute clock
    pg.click('.tile[data-id="3.2.2.1"]'); pg.wait_for_timeout(150)
    assert "5-minute blitz" in pg.inner_text('[data-act="pstart"]:not([data-full])')
    pg.click('[data-act="pstart"]:not([data-full])'); pg.wait_for_timeout(300)
    cur = pg.evaluate(f"JSON.parse(localStorage.getItem('{KEY}')).current")
    diffs = [PQ[q]["diff"] for q in cur["qs"]]
    assert len(cur["qs"]) == 4 and cur["blitz"] is True, cur
    assert sum(d == 1 for d in diffs) == 2 and diffs == sorted(diffs), diffs
    assert 295 <= (cur["end"] - cur["start"]) / 1000 <= 300
    assert "5:00" in pg.inner_text("#timer") or "4:5" in pg.inner_text("#timer"), pg.inner_text("#timer")
    for i, qid in enumerate(cur["qs"]):
        pg.locator(".opt").nth(PQ[qid]["answer"]).click()
        if i < 3: pg.click('[data-act="next"]')
    pg.click('[data-act="finish"]'); pg.wait_for_timeout(300)
    assert "4/4" in pg.inner_text(".score")
    assert "Blitz" in pg.inner_text("body") and "Another blitz on this topic" in pg.inner_text("body")
    a = pg.evaluate(f"JSON.parse(localStorage.getItem('{KEY}')).attempts")[-1]
    assert a["blitz"] is True and a["used"] <= 300

    # a second blitz on the same topic still has at most 2 warm-ups
    pg.click('[data-act="pstart"]'); pg.wait_for_timeout(300)
    cur = pg.evaluate(f"JSON.parse(localStorage.getItem('{KEY}')).current")
    assert len(cur["qs"]) == 4 and sum(PQ[q]["diff"] == 1 for q in cur["qs"]) <= 2
    assert not set(cur["qs"]) & set(a["items"][i]["id"] for i in range(4)), "repeated questions answered correctly last time"
    pg.click('[data-act="finish"]'); pg.wait_for_timeout(150); pg.click('[data-act="finish-now"]'); pg.wait_for_timeout(200)

    # the full set is still there: 10 questions, 15 minutes, not a blitz
    pg.click('[data-act="home"]'); pg.click('.tile[data-id="3.2.2.1"]'); pg.wait_for_timeout(150)
    pg.click('[data-act="pstart"][data-full]'); pg.wait_for_timeout(300)
    cur = pg.evaluate(f"JSON.parse(localStorage.getItem('{KEY}')).current")
    assert len(cur["qs"]) == 10 and not cur["blitz"] and 895 <= (cur["end"] - cur["start"]) / 1000 <= 900
    pg.click("#home-link"); pg.click('[data-act="abandon"]'); pg.wait_for_timeout(100)

    # weakest topics: blitz by default, full set on the second button
    pg.click('[data-act="pweak"]:not([data-full])'); pg.wait_for_timeout(300)
    cur = pg.evaluate(f"JSON.parse(localStorage.getItem('{KEY}')).current")
    assert len(cur["qs"]) == 4 and cur["blitz"] is True
    b.close()
print("errors:", errors); assert not errors
print("BLITZ TESTS PASSED")
