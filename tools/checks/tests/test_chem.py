"""The Chemistry tab: topics, year filter, sessions, its own data booklet, results, and separation from Physics."""
import sys, os
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from common import route, launch, watch_errors, OUT
SITE = sys.argv[1]
KEY = "esat-practice-v1"
errors = []
with sync_playwright() as p:
    b = launch(p)
    pg = b.new_page(viewport={"width": 1000, "height": 900}); pg.route("**/*", route); watch_errors(pg, errors)
    def start(page, tab="chem"):
        page.goto(SITE + "/index.html"); page.evaluate(f"localStorage.clear(); localStorage.setItem('{KEY}', JSON.stringify({{version:1,tab:'{tab}'}}))"); page.reload(); page.wait_for_timeout(400)
    tiles = lambda: pg.eval_on_selector_all(".tile[data-id]", "els => els.map(e => e.dataset.id)")
    start(pg)
    CQ = {q["id"]: q for q in pg.evaluate("window.CHEM_QUESTIONS")}
    spec = pg.evaluate("window.CHEM_SPEC")
    subs = {s["id"] for sec in spec for s in sec["subs"]}
    assert CQ and all(i[0] == "C" and q["spec"][0] in subs for i, q in CQ.items())
    phys = {s["id"] for sec in pg.evaluate("window.PHYS_SPEC") for s in sec["subs"]}
    assert not subs & phys, "chemistry and physics topic ids clash"

    # Year 12 by default, then both years; codes are shown without the C
    y12 = {s["id"] for sec in spec if sec["year"] == 12 for s in sec["subs"]}
    assert set(tiles()) == y12, tiles()
    assert pg.inner_text('.tile[data-id="C3.1.2"] .tcode').startswith("3.1.2")
    pg.click('[data-act="years"][data-v="all"]'); pg.wait_for_timeout(150); assert set(tiles()) == subs
    assert pg.locator('[data-act="option"]').count() == 0
    pg.click('[data-act="covall"][data-id="C3.2a"]'); pg.wait_for_timeout(150)
    cov = pg.evaluate(f"JSON.parse(localStorage.getItem('{KEY}')).phys.covered"); assert {k for k, v in cov.items() if v} == {"C3.2.1", "C3.2.2", "C3.2.3"}, cov

    # a full set: one wrong answer, the rest right; formulae render, and the booklet is the chemistry one
    pg.click('.tile[data-id="C3.1.2"]'); pg.wait_for_timeout(150)
    assert "3.1.2 Amount of substance" in pg.inner_text("h1")
    pg.click('[data-act="pstart"][data-full]'); pg.wait_for_timeout(300)
    cur = pg.evaluate(f"JSON.parse(localStorage.getItem('{KEY}')).current")
    assert len(cur["qs"]) == 10 and cur["course"] == "chem" and all(q in CQ for q in cur["qs"]), cur
    pg.click('[data-tool-open="book"]'); pg.wait_for_timeout(200)
    book = pg.inner_text("#book").lower(); assert "periodic table" in book and "13c nmr" in book and "planck" not in book
    assert pg.locator("#book .ptable .el").count() == 92
    pg.screenshot(path=os.path.join(OUT, "chem-book.png"))
    pg.click('[data-tool-close="book"]')
    for i, qid in enumerate(cur["qs"]):
        pg.locator(".opt").nth((CQ[qid]["answer"] + (1 if i == 0 else 0)) % 4).click()
        if i < 9: pg.click('[data-act="next"]')
    pg.click('[data-act="finish"]'); pg.wait_for_timeout(300)
    assert "9/10" in pg.inner_text(".score"), pg.inner_text(".score")
    body = pg.inner_text("#app"); assert "<sub>" not in body and "<sup>" not in body and "A common slip here" in body
    assert pg.locator(".katex-error").count() == 0
    h = pg.evaluate(f"JSON.parse(localStorage.getItem('{KEY}')).phys.hist"); assert len(h) == 10 and all(k in CQ for k in h)
    pg.click('[data-act="home"]'); pg.wait_for_timeout(150); assert "grey" not in pg.get_attribute('.tile[data-id="C3.1.2"]', "class")

    # Physics keeps its own topics and its own booklet
    pg.click('#tabs [data-tab="phys"]'); pg.wait_for_timeout(200); assert tiles() and not set(tiles()) & subs
    pg.click('.tile[data-id="3.5.1.1"]'); pg.click('[data-act="pstart"]:not([data-full])'); pg.wait_for_timeout(200)
    pg.click('[data-tool-open="book"]'); pg.wait_for_timeout(200)
    book = pg.inner_text("#book").lower(); assert "planck" in book and "periodic table" not in book and pg.locator("#book .katex").count() > 50

    # phone: no sideways scrolling of the page, in any question or with the periodic table open
    m = b.new_page(viewport={"width": 375, "height": 800}); m.route("**/*", route); watch_errors(m, errors)
    start(m); wide = lambda: m.evaluate("document.documentElement.scrollWidth") > 376
    assert not wide(), "home page wider than the phone"
    m.screenshot(path=os.path.join(OUT, "chem-phone.png"))
    m.click('.tile[data-id="C3.1.2"]'); m.click('[data-act="pstart"][data-full]'); m.wait_for_timeout(300)
    for _ in range(10):
        assert not wide(), "question wider than the phone"
        if m.locator('[data-act="next"]').count(): m.click('[data-act="next"]')
    m.click('[data-tool-open="book"]'); m.wait_for_timeout(200); assert not wide(), "booklet wider than the phone"
    m.screenshot(path=os.path.join(OUT, "chem-phone-book.png"))
    b.close()
print("errors:", errors); assert not errors
print("CHEM TESTS PASSED")
