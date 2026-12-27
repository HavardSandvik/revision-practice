"""Scratchpad: drawing with mouse, touch and stylus, eraser, undo, pages per question, reload, and clean-up."""
import sys, os
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from common import OUT, route, launch, watch_errors
SITE = sys.argv[1]
errors = []
SAVED = "() => JSON.parse(sessionStorage.getItem('revision-scratch') || 'null')"
INK = """() => { const c = document.querySelector('#pad canvas'), d = c.getContext('2d').getImageData(0, 0, c.width, c.height).data;
  let n = 0; for (let i = 3; i < d.length; i += 4) if (d[i] > 40) n++; return n; }"""
POINTER = """([steps, type]) => { const c = document.querySelector('#pad canvas'), r = c.getBoundingClientRect();
  steps.forEach(([ev, id, x, y]) => c.dispatchEvent(new PointerEvent(ev, { pointerId: id, pointerType: type, clientX: r.left + x, clientY: r.top + y, button: 0, bubbles: true, cancelable: true }))); }"""

def strokes(pg):
    """Number of saved strokes on the page of the question now shown."""
    n = int(pg.inner_text("#qcount").split("/")[0]) - 1
    return pg.evaluate("""n => { const s = JSON.parse(sessionStorage.getItem('revision-scratch')), c = JSON.parse(localStorage.getItem('esat-practice-v1')).current;
      const p = s.pages[c.qs[n]]; return p ? p.strokes.length : 0; }""", n)

def line(pg, x0, y0, x1, y1):
    b = pg.locator("#pad canvas").bounding_box()
    pg.mouse.move(b["x"] + x0, b["y"] + y0); pg.mouse.down(); pg.mouse.move(b["x"] + x1, b["y"] + y1, steps=8); pg.mouse.up()

def start(pg, tab="phys"):
    pg.goto(SITE + "/index.html"); pg.evaluate("localStorage.clear(); sessionStorage.clear()"); pg.reload(); pg.wait_for_timeout(300)
    pg.click(f'#tabs [data-tab="{tab}"]'); pg.wait_for_timeout(100)
    if tab == "esat": pg.locator('[data-act="start"]').first.click()
    else: pg.locator('.tile[data-id="3.5.1.1"]').click(); pg.click('[data-act="pstart"]')
    pg.wait_for_timeout(200)

def finish(pg):
    pg.click('[data-act="finish"]')
    if pg.locator('[data-act="finish-now"]').count(): pg.click('[data-act="finish-now"]')
    pg.wait_for_timeout(150)

with sync_playwright() as p:
    b = launch(p)
    for vw, vh, name in ((1000, 900, "desk"), (768, 1024, "tablet"), (390, 844, "phone"), (320, 568, "small")):
        cx = b.new_context(viewport={"width": vw, "height": vh}, has_touch=vw < 1000, device_scale_factor=2)
        pg = cx.new_page(); watch_errors(pg, errors); pg.route("**/*", route)
        start(pg)
        assert pg.locator("#pad").is_hidden()
        assert pg.evaluate("document.documentElement.scrollWidth <= innerWidth"), f"{name}: header too wide"
        pg.click('[data-tool-open="pad"]'); assert pg.locator("#pad").is_visible()
        assert pg.evaluate("""() => { const p = document.getElementById('pad').getBoundingClientRect();
          return p.left >= 0 && p.right <= innerWidth && [...document.querySelectorAll('#pad button')].every(x => { const r = x.getBoundingClientRect(); return !r.width || (r.left >= p.left && r.right <= p.right); }); }"""), f"{name}: buttons outside the pad"
        # draw, rub out, undo, clear
        line(pg, 30, 40, 150, 60); line(pg, 30, 90, 150, 95)
        assert strokes(pg) == 2 and pg.evaluate(INK) > 200
        assert pg.locator(".pad-hint").is_hidden()
        pg.screenshot(path=f"{OUT}/s-{name}.png")
        pg.click('[data-pad="rub"]'); line(pg, 90, 20, 90, 70); assert strokes(pg) == 1, "eraser should remove one line"
        pg.click('[data-pad="undo"]'); assert strokes(pg) == 2
        pg.click('[data-pad="pen"]'); pg.click('[data-pad="clear"]'); assert strokes(pg) == 0 and pg.evaluate(INK) == 0
        pg.keyboard.press("Control+z"); assert strokes(pg) == 2, "clear can be undone"
        # picking an answer keeps the pad open and the page as it is
        pg.keyboard.press("a"); assert pg.locator("#pad").is_visible() and strokes(pg) == 2
        if name == "phone":  # room for an on-screen keyboard
            pg.evaluate("document.getElementById('pad').style.setProperty('--kb', '300px')"); bx = pg.locator("#pad").bounding_box()
            assert bx["y"] >= 0 and abs(bx["y"] + bx["height"] - (vh - 300)) < 2, bx
            pg.evaluate("document.getElementById('pad').style.setProperty('--kb', '0px')")
        # one page per question, kept while moving about and after a reload
        pg.keyboard.press("ArrowRight"); assert pg.evaluate(INK) == 0 and "question 2" in pg.locator("#pad-q").text_content()
        pg.click('[data-pad="type"]'); pg.keyboard.type("v = abcd"); assert pg.input_value(".pad-notes") == "v = abcd"
        assert pg.inner_text("#qcount").startswith("2"), "typing notes must not move or answer"
        assert pg.locator(".opt.sel").count() == 0
        pg.click('[data-pad="draw"]'); pg.locator('.dot').first.click(); assert pg.evaluate(INK) > 200
        pg.reload(); pg.wait_for_timeout(300); pg.click('[data-tool-open="pad"]'); assert strokes(pg) == 2 and pg.evaluate(INK) > 200
        # more space further down the page
        pg.click('[data-pad="down"]'); pg.click('[data-pad="down"]'); assert pg.evaluate(INK) == 0
        line(pg, 30, 40, 100, 40); assert strokes(pg) == 3
        pg.click('[data-pad="up"]'); pg.click('[data-pad="up"]'); assert pg.locator('[data-pad="up"]').is_disabled()
        pg.click('[data-pad="tall"]'); assert pg.locator("#pad").bounding_box()["height"] > vh * 0.7; pg.click('[data-pad="tall"]')
        if vw > 430:
            pg.click('[data-pad="right"]'); pg.click('[data-pad="right"]'); assert pg.evaluate(INK) == 0
            pg.click('[data-pad="left"]'); pg.click('[data-pad="left"]'); assert pg.evaluate(INK) > 200 and pg.locator('[data-pad="left"]').is_disabled()
        # with the calculator: side by side if there is room, otherwise the newest wins; working is kept
        pg.click('[data-tool-open="calc"]')
        assert pg.locator("#calc").is_visible() and pg.locator("#pad").is_visible() == (vw > 640)
        if vw > 640:
            a, c = pg.locator("#pad").bounding_box(), pg.locator("#calc").bounding_box(); assert a["x"] + a["width"] <= c["x"]
            pg.screenshot(path=f"{OUT}/s-{name}-calc.png")
        pg.keyboard.press("Escape"); assert pg.locator("#calc").is_hidden()
        if vw <= 640: pg.click('[data-tool-open="pad"]')
        assert pg.locator("#pad").is_visible() and strokes(pg) == 3
        pg.click('[data-tool-open="book"]'); assert pg.locator("#pad").is_visible() == (vw >= 1000)
        pg.click('[data-tool-close="book"]')
        # leaving for the home page hides it; resuming brings the working back
        pg.click("#home-link"); assert pg.locator("#pad").is_hidden() and pg.locator("#pscratch").is_hidden()
        pg.click('[data-act="resume"]'); pg.click('[data-tool-open="pad"]'); assert strokes(pg) == 3
        # finishing drops the pages; nothing went into the saved progress
        finish(pg)
        assert pg.locator("#pad").is_hidden() and pg.evaluate(SAVED) is None
        assert "strokes" not in pg.evaluate("JSON.stringify(localStorage)")
        cx.close()

    # real touch input, on a phone-sized page
    cx = b.new_context(viewport={"width": 390, "height": 844}, has_touch=True, is_mobile=True, device_scale_factor=2)
    pg = cx.new_page(); watch_errors(pg, errors); pg.route("**/*", route); start(pg)
    pg.tap('[data-tool-open="pad"]'); pg.wait_for_timeout(100)
    bb = pg.locator("#pad canvas").bounding_box(); cdp = cx.new_cdp_session(pg)
    def touch(kind, *pts): cdp.send("Input.dispatchTouchEvent", {"type": kind, "touchPoints": [{"x": bb["x"] + x, "y": bb["y"] + y, "id": i} for i, x, y in pts]})
    y0 = pg.evaluate("scrollY")
    touch("touchStart", (0, 60, 150)); [touch("touchMove", (0, 60 + 8 * k, 150 - 10 * k)) for k in range(1, 12)]; touch("touchEnd")
    pg.wait_for_timeout(100)
    assert strokes(pg) == 1 and pg.evaluate("scrollY") == y0, "a finger draws without scrolling the page"
    # two fingers scroll the pad and leave no mark
    touch("touchStart", (0, 100, 150)); touch("touchStart", (0, 100, 150), (1, 180, 150))
    [touch("touchMove", (0, 100, 150 - 10 * k), (1, 180, 150 - 10 * k)) for k in range(1, 11)]; touch("touchEnd"); pg.wait_for_timeout(100)
    assert strokes(pg) == 1 and pg.locator('[data-pad="up"]').is_enabled(), "two fingers scroll"
    pg.tap('[data-pad="up"]')
    # and sideways, for blank space to the right of the writing; a slightly slanted drag stays straight
    LAST = """() => { const p = Object.values(JSON.parse(sessionStorage.getItem('revision-scratch')).pages)[0].strokes.at(-1); return p.slice(0, 2); }"""
    def two(dx, dy):
        x, y = (300, 120) if dx < 0 else (60, 120)
        touch("touchStart", (0, x, y)); touch("touchStart", (0, x, y), (1, x + 50, y + 30))
        [touch("touchMove", (0, x + dx * k / 10, y + dy * k / 10), (1, x + 50 + dx * k / 10, y + 30 + dy * k / 10)) for k in range(1, 11)]; touch("touchEnd"); pg.wait_for_timeout(80)
    def dash(): touch("touchStart", (0, 50, 60)); [touch("touchMove", (0, 50 + 6 * k, 60)) for k in range(1, 6)]; touch("touchEnd"); pg.wait_for_timeout(80); return pg.evaluate(LAST)
    ox, oy = dash(); two(-240, 30); assert strokes(pg) == 2, "scrolling sideways leaves no mark"
    x, y = dash(); assert 200 <= x - ox <= 245 and abs(y - oy) < 1, (ox, oy, x, y)
    two(-240, 0); two(-240, 0); assert pg.evaluate(INK) == 0, "a blank screen to the right of the writing"
    for k in range(4): two(240, 0)
    x, y = dash(); assert abs(x - ox) < 1 and abs(y - oy) < 1, "back to the left edge"
    [pg.tap('[data-pad="undo"]') for k in range(3)]; assert strokes(pg) == 1
    # stylus: a palm that lands first leaves nothing, and fingers then scroll instead of drawing
    P = lambda kind, *steps: pg.evaluate(POINTER, [list(steps), kind])
    P("touch", ["pointerdown", 50, 200, 200], ["pointermove", 50, 210, 205])
    P("pen", ["pointerdown", 60, 40, 40], ["pointermove", 60, 80, 60], ["pointermove", 60, 120, 40])
    P("touch", ["pointermove", 50, 230, 220]); P("pen", ["pointerup", 60, 120, 40]); P("touch", ["pointerup", 50, 230, 220])
    assert strokes(pg) == 2, "stylus stroke only, no palm mark"
    P("touch", ["pointerdown", 51, 200, 180], ["pointermove", 51, 200, 120], ["pointerup", 51, 200, 120])
    assert strokes(pg) == 2 and pg.locator('[data-pad="up"]').is_enabled(), "after a stylus, a finger scrolls"
    assert pg.locator('[data-pad="finger"]').is_visible()
    SPILL = """() => [...document.querySelectorAll('#pad button, #pad .tp-head b')].filter(x => x.offsetWidth && (x.scrollWidth > x.clientWidth + 1 || x.getBoundingClientRect().right > innerWidth)).map(x => x.textContent)"""
    for w in (390, 320):
        pg.set_viewport_size({"width": w, "height": 844}); pg.wait_for_timeout(100)
        assert pg.evaluate(SPILL) == [], (w, pg.evaluate(SPILL))
        pg.screenshot(path=f"{OUT}/s-finger{w}.png")
    pg.set_viewport_size({"width": 768, "height": 1024}); pg.tap('[data-tool-open="calc"]'); pg.wait_for_timeout(100)
    assert pg.evaluate("() => { const p = document.getElementById('pad').getBoundingClientRect(); return [...document.querySelectorAll('#pad button')].every(b => b.getBoundingClientRect().right <= p.right); }"), "tablet with calculator and stylus"
    pg.screenshot(path=f"{OUT}/s-tablet-stylus.png"); pg.tap('[data-tool-close="calc"]')
    pg.set_viewport_size({"width": 390, "height": 844}); pg.wait_for_timeout(100)
    pg.tap('[data-pad="finger"]')
    P("touch", ["pointerdown", 52, 60, 100], ["pointermove", 52, 90, 120], ["pointerup", 52, 90, 120]); assert strokes(pg) == 3
    P("touch", ["pointerdown", 53, 60, 100], ["pointermove", 53, 90, 120], ["pointercancel", 53, 90, 120]); assert strokes(pg) == 3
    cx.close()

    # ESAT: scratchpad only. A new session starts empty.
    pg = b.new_page(viewport={"width": 1400, "height": 900}); watch_errors(pg, errors); pg.route("**/*", route); start(pg, "esat")
    assert pg.locator("#ptools").is_hidden() and pg.locator("#pscratch").is_visible()
    pg.click('[data-tool-open="pad"]'); line(pg, 30, 40, 150, 60); assert strokes(pg) == 1
    start_again = pg.evaluate("JSON.parse(localStorage.getItem('esat-practice-v1')).current.start")
    finish(pg); pg.locator('[data-act="start"]').first.click(); pg.wait_for_timeout(200)
    assert pg.evaluate(SAVED)["session"] != start_again and strokes(pg) == 0 and pg.locator("#pad").is_hidden()
    # a wide screen has room for all three panels
    finish(pg); start(pg)
    for t in ("book", "calc", "pad"): pg.click(f'[data-tool-open="{t}"]')
    r = [pg.locator("#" + t).bounding_box() for t in ("pad", "calc", "book")]
    assert r[0]["x"] + r[0]["width"] <= r[1]["x"] and r[1]["x"] + r[1]["width"] <= r[2]["x"], r
    pg.screenshot(path=f"{OUT}/s-wide.png")
    b.close()
print("errors:", errors); assert not errors
print("SCRATCHPAD TESTS PASSED")
