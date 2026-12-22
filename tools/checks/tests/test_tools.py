import sys, os
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from common import REPO, OUT, route, launch, watch_errors
SITE = sys.argv[1]
errors = []
with sync_playwright() as p:
    b = launch(p)
    for vw, name in ((1000, "desk"), (390, "phone")):
        pg = b.new_page(viewport={"width": vw, "height": 844 if vw < 500 else 900})
        watch_errors(pg, errors)
        pg.route("**/*", route)
        pg.goto(SITE + "/index.html"); pg.evaluate("localStorage.clear()"); pg.reload(); pg.wait_for_timeout(500)
        # ESAT session: no tools
        pg.click('#tabs [data-tab="esat"]'); pg.wait_for_timeout(200)
        pg.locator('[data-act="start"]').first.click(); pg.wait_for_timeout(300)
        assert pg.locator("#ptools").is_hidden(), "tools visible in ESAT"
        pg.click('[data-act="finish"]'); pg.wait_for_timeout(200)
        if pg.locator('[data-act="finish-now"]').count(): pg.click('[data-act="finish-now"]')
        pg.wait_for_timeout(300)
        pg.evaluate("() => { const s = JSON.parse(localStorage.getItem('esat-practice-v1')); s.current = null; s.tab = 'phys'; localStorage.setItem('esat-practice-v1', JSON.stringify(s)); }")
        pg.reload(); pg.wait_for_timeout(500)
        pg.click('.tile[data-id="3.5.1.1"]'); pg.click('[data-act="pstart"]'); pg.wait_for_timeout(400)
        assert pg.locator("#ptools").is_visible(), "tools hidden in physics"
        pg.click('[data-tool-open="book"]'); pg.wait_for_timeout(300)
        assert pg.locator("#book").is_visible() and pg.locator("#book .katex").count() > 50, pg.locator("#book .katex").count()
        assert pg.locator("#book .katex-error").count() == 0
        pg.screenshot(path=f"{OUT}/t-{name}-book.png")
        pg.click('[data-tool-close="book"]')
        pg.click('[data-tool-open="calc"]'); pg.wait_for_timeout(100)
        for k in ["1", ".", "6", "E", "-", "1", "9", "*", "3"]: pg.click(f'#calc [data-k="{k}"]')
        pg.click('#calc [data-k="eq"]')
        out = pg.inner_text("#calc-out"); assert out == "4.8 × 10⁻¹⁹", out
        for k in ["/", "2"]: pg.click(f'#calc [data-k="{k}"]')
        pg.click('#calc [data-k="eq"]'); out = pg.inner_text("#calc-out"); assert out == "2.4 × 10⁻¹⁹", out
        pg.click('#calc [data-k="asin("]'); pg.click('#calc [data-k="0"]'); pg.click('#calc [data-k="."]'); pg.click('#calc [data-k="5"]'); pg.click('#calc [data-k="eq"]')
        assert pg.inner_text("#calc-out") == "30", pg.inner_text("#calc-out")
        # natural log and exponential (Year 13)
        def keys(*ks):
            for k in ks: pg.click(f'#calc [data-k="{k}"]')
            pg.click('#calc [data-k="eq"]'); return pg.inner_text("#calc-out")
        out = keys("ln(", "2", ")", "/", "4"); assert out.startswith("0.17328"), out
        out = keys("8", "exp(", "-", "2", ")"); assert out.startswith("1.0826"), out
        out = keys("ln(", "0"); assert pg.locator("#calc-out.err").count() == 1, out
        pg.click('#calc [data-k="ac"]')
        pg.screenshot(path=f"{OUT}/t-{name}-calc.png")
        # keyboard: typing goes to calc, letters still answer
        pg.click('#calc [data-k="ac"]'); pg.keyboard.type("12/4"); pg.keyboard.press("Enter")
        assert pg.inner_text("#calc-out") == "3"
        qbefore = pg.inner_text("#qcount")
        pg.keyboard.press("Escape"); assert pg.locator("#calc").is_hidden()
        pg.click('[data-act="finish"]'); pg.wait_for_timeout(200)
        if pg.locator('[data-act="finish-now"]').count(): pg.click('[data-act="finish-now"]')
        pg.wait_for_timeout(300)
        assert pg.locator("#ptools").is_hidden()
        pg.close()
    b.close()
print("errors:", errors); assert not errors
print("TOOLS TESTS PASSED")
