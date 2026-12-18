import sys, os, json
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from common import REPO, OUT, route, launch, watch_errors
SITE = sys.argv[1]
errors = []
with sync_playwright() as p:
    b = launch(p)
    pg = b.new_page(viewport={"width": 1000, "height": 900}); pg.route("**/*", route)
    watch_errors(pg, errors)
    pg.goto(SITE + "/index.html"); pg.evaluate("localStorage.clear(); localStorage.setItem('esat-practice-v1', JSON.stringify({version:1,tab:'phys'}))"); pg.reload(); pg.wait_for_timeout(400)
    pg.click('[data-act="timer"][data-v="hidden"]'); pg.wait_for_timeout(100)
    assert pg.evaluate("JSON.parse(localStorage.getItem('esat-practice-v1')).timer") == "hidden"
    pg.click('.tile[data-id="3.5.1.6"]'); pg.click('[data-act="pstart"]'); pg.wait_for_timeout(300)
    assert pg.locator("#timer").is_hidden(), "timer shown"
    pg.wait_for_timeout(1300); pg.keyboard.press("a"); pg.click('[data-act="next"]'); pg.wait_for_timeout(1200); pg.keyboard.press("b")
    pg.click('[data-act="finish"]'); pg.wait_for_timeout(150); pg.click('[data-act="finish-now"]'); pg.wait_for_timeout(300)
    body = pg.inner_text("body"); assert "Untimed · took" in body, body[:300]
    st = pg.evaluate("JSON.parse(localStorage.getItem('esat-practice-v1'))")
    hs = [e for h in st["phys"]["hist"].values() for e in h]
    assert len(hs) == 2 and all(e.get("s", 0) >= 1 for e in hs), hs
    assert st["attempts"][-1]["untimed"] is True
    pg.click('[data-act="home"]'); pg.wait_for_timeout(200)
    pg.click('[data-act="timer"][data-v="countdown"]'); pg.click('.tile[data-id="3.5.1.6"]'); pg.click('[data-act="pstart"]'); pg.wait_for_timeout(300)
    assert pg.locator("#timer").is_visible()
    # ESAT home also has the setting
    pg.click('[data-act="finish"]'); pg.wait_for_timeout(150); pg.click('[data-act="finish-now"]'); pg.wait_for_timeout(200)
    pg.click('[data-act="home"]'); pg.click('#tabs [data-tab="esat"]'); pg.wait_for_timeout(200)
    assert pg.locator('[data-act="timer"]').count() == 2
    b.close()
print("errors:", errors); assert not errors
print("UNTIMED TESTS PASSED")
