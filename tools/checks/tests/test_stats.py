"""The Statistics tab: topics, blitz sessions, R output rendering, no data booklet, and separation from Physics."""
import sys, os
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from common import route, launch, watch_errors
SITE = sys.argv[1]
KEY = "esat-practice-v1"
errors = []
with sync_playwright() as p:
    b = launch(p)
    pg = b.new_page(viewport={"width": 1000, "height": 900}); pg.route("**/*", route)
    watch_errors(pg, errors)
    pg.goto(SITE + "/index.html"); pg.evaluate(f"localStorage.clear(); localStorage.setItem('{KEY}', JSON.stringify({{version:1,tab:'stats'}}))"); pg.reload(); pg.wait_for_timeout(400)
    SQ = {q["id"]: q for q in pg.evaluate("window.STATS_QUESTIONS")}
    spec = pg.evaluate("window.STATS_SPEC")
    subs = [s["id"] for sec in spec for s in sec["subs"]]
    assert len(SQ) > 250 and all(i.startswith("ST") for i in SQ)
    assert all(SQ[i]["spec"][0] in subs for i in SQ)

    # home: one tile per sub-topic, every one with questions, and no Physics tiles
    tiles = pg.eval_on_selector_all(".tile[data-id]", "els => els.map(e => e.dataset.id)")
    assert sorted(tiles) == sorted(subs), tiles
    for s in subs:
        qs = [q for q in SQ.values() if q["spec"][0] == s]
        assert sum(q["diff"] == 1 for q in qs) >= 1 and sum(q["diff"] >= 2 for q in qs) >= 4, s
    assert "Statistics" in pg.inner_text("h1, h2") or "R" in pg.inner_text(".lede")

    # a blitz on t-tests: 4 questions, R output shown as a block, calculator but no data booklet
    pg.click('.tile[data-id="S2.1"]'); pg.wait_for_timeout(150)
    assert "covered in lectures" in pg.inner_text("body").lower()
    pg.click('[data-act="pstart"]:not([data-full])'); pg.wait_for_timeout(300)
    cur = pg.evaluate(f"JSON.parse(localStorage.getItem('{KEY}')).current")
    assert len(cur["qs"]) == 4 and cur["blitz"] is True and cur["course"] == "stats", cur
    assert all(SQ[q]["spec"][0] == "S2.1" for q in cur["qs"])
    assert pg.locator('[data-tool-open="calc"]').is_visible()
    assert not pg.locator('[data-tool-open="book"]').is_visible()
    for i, qid in enumerate(cur["qs"]):
        pg.locator(".opt").nth(SQ[qid]["answer"]).click()
        if i < 3: pg.click('[data-act="next"]')
    pg.click('[data-act="finish"]'); pg.wait_for_timeout(300)
    assert "4/4" in pg.inner_text(".score")
    st = pg.evaluate(f"JSON.parse(localStorage.getItem('{KEY}'))")
    assert all(k.startswith("ST") for k in st["phys"]["hist"]), st["phys"]["hist"].keys()

    # every question with R output renders it as a <pre> block, and no question breaks the page
    rq = [i for i in SQ if 'class="rout"' in SQ[i]["q"]]
    assert len(rq) > 40, len(rq)
    pg.click('[data-act="home"]'); pg.click('.tile[data-id="S2.3"]'); pg.wait_for_timeout(150)
    pg.click('[data-act="pstart"][data-full]'); pg.wait_for_timeout(300)
    for _ in range(10):
        if pg.locator("pre.rout").count():
            box = pg.locator("pre.rout").first.bounding_box()
            assert box and box["width"] <= 1000
        if pg.locator('[data-act="next"]').count(): pg.click('[data-act="next"]')
    pg.click('[data-act="finish"]'); pg.wait_for_timeout(150)
    if pg.locator('[data-act="finish-now"]').count(): pg.click('[data-act="finish-now"]'); pg.wait_for_timeout(200)

    # Physics still shows only Physics topics
    pg.click('#tabs [data-tab="phys"]'); pg.wait_for_timeout(300)
    tiles = pg.eval_on_selector_all(".tile[data-id]", "els => els.map(e => e.dataset.id)")
    assert tiles and not any(t.startswith("S") for t in tiles), tiles

    # on a phone the R output scrolls inside its box rather than widening the page
    m = b.new_page(viewport={"width": 375, "height": 800}); m.route("**/*", route); watch_errors(m, errors)
    m.goto(SITE + "/index.html"); m.evaluate(f"localStorage.clear(); localStorage.setItem('{KEY}', JSON.stringify({{version:1,tab:'stats'}}))"); m.reload(); m.wait_for_timeout(400)
    m.click('.tile[data-id="S3.7"]'); m.wait_for_timeout(150); m.click('[data-act="pstart"][data-full]'); m.wait_for_timeout(300)
    for _ in range(10):
        assert m.evaluate("document.documentElement.scrollWidth") <= 376, "page wider than the phone"
        if m.locator('[data-act="next"]').count(): m.click('[data-act="next"]')
    b.close()
print("errors:", errors); assert not errors
print("STATS TESTS PASSED")
