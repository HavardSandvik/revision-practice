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
    # switching the clock during a session
    CUR = "JSON.parse(localStorage.getItem('esat-practice-v1')).current"
    secs = lambda: (lambda t: int(t.split(":")[0]) * 60 + int(t.split(":")[1]))(pg.inner_text("#timer"))
    def begin(full=False):
        pg.click('#tabs [data-tab="phys"]'); pg.click('.tile[data-id="3.5.1.6"]')
        pg.click('[data-act="pstart"][data-full="1"]' if full else '[data-act="pstart"]:not([data-full])'); pg.wait_for_timeout(200)
    def done():
        pg.click('[data-act="finish"]'); pg.click('[data-act="finish-now"]'); pg.wait_for_timeout(150)
        t = pg.inner_text("body"); a = pg.evaluate("JSON.parse(localStorage.getItem('esat-practice-v1')).attempts.at(-1)"); pg.click('[data-act="home"]'); return t, a
    begin(); assert secs() >= 298
    pg.evaluate(f"() => {{ const s = JSON.parse(localStorage.getItem('esat-practice-v1')); s.current.end = Date.now() + 100e3; localStorage.setItem('esat-practice-v1', JSON.stringify(s)); }}"); pg.reload(); pg.wait_for_timeout(400)
    assert 95 <= secs() <= 100
    pg.click("#clock"); assert pg.locator("#timer").is_hidden() and pg.locator("#clock").is_visible()
    assert pg.evaluate(CUR + ".end - Date.now()") > 2.9 * 3600e3, "no limit while hidden"
    pg.wait_for_timeout(2500); pg.reload(); pg.wait_for_timeout(300); assert pg.locator("#timer").is_hidden(), "stays hidden after a reload"
    pg.click("#clock"); assert 95 <= secs() <= 100, "carries on from the time left"
    pg.click('[data-act="next"]'); assert pg.locator("#timer").is_visible()
    t, a = done(); assert "Untimed · took" in t and a["untimed"] is True and a["timeUp"] is False
    # the choice is remembered; a session begun without a clock gets the full time when it is shown
    begin(); assert pg.locator("#timer").is_visible(); pg.click("#clock"); done()
    begin(); assert pg.locator("#timer").is_hidden(); pg.click("#clock"); assert secs() >= 298; done()
    # a session that never switched is still timed, and time still runs out
    begin(); t, a = done(); assert "Finished in" in t and a["untimed"] is False
    begin(); pg.click("#clock"); pg.click("#clock")
    pg.evaluate("() => { const s = JSON.parse(localStorage.getItem('esat-practice-v1')); s.current.end = Date.now() - 1; localStorage.setItem('esat-practice-v1', JSON.stringify(s)); }"); pg.reload(); pg.wait_for_timeout(400)
    assert "Time ran out" in pg.inner_text("body"); pg.click('[data-act="home"]')
    # the bar fits on phones, on the last question of a full set
    begin(full=True); pg.locator(".dot").last.click()
    for w in (390, 360, 320):
        pg.set_viewport_size({"width": w, "height": 700})
        for state in ("on", "off"):
            r = pg.evaluate("[...document.querySelectorAll('.brand, .tool-btn, #qcount, #clock')].map(e => e.getBoundingClientRect()).filter(r => r.width).map(r => [r.left, r.right])")
            assert all(x[1] <= y[0] + .5 for x, y in zip(r, r[1:])) and r[-1][1] <= w, (w, state, r)
            pg.screenshot(path=f"{OUT}/clock-{w}-{state}.png", clip={"x": 0, "y": 0, "width": w, "height": 60}); pg.click("#clock")
    pg.set_viewport_size({"width": 1000, "height": 900}); pg.screenshot(path=f"{OUT}/clock-1000-on.png", clip={"x": 0, "y": 0, "width": 1000, "height": 60})
    pg.click("#clock"); pg.screenshot(path=f"{OUT}/clock-1000-off.png", clip={"x": 0, "y": 0, "width": 1000, "height": 60})
    b.close()
print("errors:", errors); assert not errors
print("UNTIMED TESTS PASSED")
