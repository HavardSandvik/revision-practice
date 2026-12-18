import sys, os, json, time
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from common import REPO, OUT, route, launch, watch_errors

SITE = sys.argv[1]
os.makedirs(OUT, exist_ok=True)


errors = []
with sync_playwright() as p:
    b = launch(p)
    pg = b.new_page(viewport={"width": 1000, "height": 900})
    watch_errors(pg, errors)
    pg.route("**/*", route)
    pg.goto(SITE + "/index.html"); pg.wait_for_timeout(800)
    pg.screenshot(path=f"{OUT}/1-home.png", full_page=True)

    # module chips: turn off Biology
    pg.click("text=Biology >> nth=0"); pg.wait_for_timeout(100)
    assert pg.locator(".card h2", has_text="Biology").count() == 0, "biology card should hide"

    # manual mark as done on Maths 2
    pg.click('[data-act="toggle"][data-id="m2-f1"]')
    assert pg.locator('[data-act="toggle"][data-id="m2-f1"]').inner_text() == "Mark not done"
    assert "1/9" in pg.locator(".stat b").first.inner_text()

    # start Maths 1 set 1
    pg.click('[data-act="start"][data-id="m1-f1"]'); pg.wait_for_timeout(500)
    assert pg.locator(".katex").count() > 0, "KaTeX did not render"
    pg.screenshot(path=f"{OUT}/2-question.png", full_page=True)
    state = pg.evaluate("JSON.parse(localStorage.getItem('esat-practice-v1'))")
    cur = state["current"]
    Q = {q["id"]: q for q in pg.evaluate("window.QUESTIONS")}
    # answer: correct for first 7, wrong for 8th, skip last 2
    for i, qid in enumerate(cur["qs"]):
        if i < 8:
            ans = Q[qid]["answer"] if i < 7 else (Q[qid]["answer"] + 1) % len(Q[qid]["options"])
            pos = cur["order"][qid].index(ans)
            pg.locator(".opt").nth(pos).click()
        if i == 3:
            pg.click('[data-act="flag"]')
        if i < 9:
            pg.click('[data-act="next"]')
    # reload mid-session -> resumes
    pg.reload(); pg.wait_for_timeout(600)
    assert not pg.locator("#session-bar").is_hidden(), "should resume after reload"
    pg.click('[data-act="finish"]'); pg.wait_for_timeout(100)
    assert "2 unanswered and 1 flagged" in pg.inner_text("#confirm")
    pg.click('[data-act="finish-now"]'); pg.wait_for_timeout(500)
    assert "7/10" in pg.inner_text(".score"), pg.inner_text(".score")
    assert pg.locator(".rq.ok").count() == 7 and pg.locator(".rq.no").count() == 1 and pg.locator(".rq.skip").count() == 2
    pg.screenshot(path=f"{OUT}/3-review.png", full_page=True)

    pg.click('[data-act="home"]'); pg.wait_for_timeout(200)
    assert "best 7/10" in pg.inner_text("body")
    assert "2/9" in pg.locator(".stat b").first.inner_text()
    assert pg.locator(".topics tr").count() >= 7
    # quick mix + time-up via fast-forward
    pg.click('[data-act="mix"]'); pg.wait_for_timeout(300)
    mods = {Q[i]["module"] for i in pg.evaluate("JSON.parse(localStorage.getItem('esat-practice-v1')).current.qs")}
    assert "bio" not in mods, mods
    lv = {Q[i]["level"] for i in pg.evaluate("JSON.parse(localStorage.getItem('esat-practice-v1')).current.qs")}
    assert lv == {"esat"}, lv
    pg.evaluate("""() => { const s = JSON.parse(localStorage.getItem('esat-practice-v1')); s.current.end = Date.now() - 1; localStorage.setItem('esat-practice-v1', JSON.stringify(s)); }""")
    pg.reload(); pg.wait_for_timeout(600)
    assert "Time ran out" in pg.inner_text("body"), pg.inner_text("body")[:400]
    # keyboard
    pg.click('[data-act="mix"]'); pg.wait_for_timeout(300)
    pg.keyboard.press("b"); pg.wait_for_timeout(100)
    assert pg.locator(".opt.sel").count() == 1
    pg.click("#home-link"); pg.wait_for_timeout(200)
    assert "Session in progress" in pg.inner_text("body")
    pg.click('[data-act="abandon"]'); pg.wait_for_timeout(100)
    assert pg.locator("#session-bar").is_hidden(), "session bar should hide on home"
    assert "8" == pg.locator(".stat b").nth(1).inner_text(), pg.locator(".stat b").nth(1).inner_text()
    # ESAT-level set: statement options keep natural order, tables render
    pg.click('[data-act="start"][data-id="bio-e1"]') if False else None
    pg.click('[data-act="start"][data-id="chem-e1"]'); pg.wait_for_timeout(300)
    cur = pg.evaluate("JSON.parse(localStorage.getItem('esat-practice-v1')).current")
    assert cur["order"]["CE-04"] == list(range(8)), cur["order"]["CE-04"]
    assert "ESAT level 1" in pg.inner_text(".qmeta")
    pg.click("#home-link"); pg.click('[data-act="abandon"]'); pg.wait_for_timeout(100)
    # migration of an old-format key
    pg.evaluate("""() => { const s = JSON.parse(localStorage.getItem('esat-practice-v1')); s.sets['chem-1'] = {done:true}; localStorage.setItem('esat-practice-v1', JSON.stringify(s)); }""")
    pg.reload(); pg.wait_for_timeout(500)
    assert pg.locator('[data-act="toggle"][data-id="chem-f1"]').inner_text() == "Mark not done"
    # mobile
    pg.set_viewport_size({"width": 390, "height": 844}); pg.wait_for_timeout(200)
    pg.screenshot(path=f"{OUT}/4-home-mobile.png", full_page=True)
    pg.click('[data-act="start"][data-id="phys-e1"]'); pg.wait_for_timeout(400)
    pg.screenshot(path=f"{OUT}/5-question-mobile.png", full_page=True)
    pg.click("#home-link"); pg.click('[data-act="abandon"]'); pg.wait_for_timeout(100)
    pg.click('[data-act="mod"][data-id="bio"]'); pg.wait_for_timeout(200)
    pg.click('[data-act="start"][data-id="bio-e1"]'); pg.wait_for_timeout(300)
    pg.click('[data-act="go"][data-i="1"]'); pg.wait_for_timeout(300)
    pg.screenshot(path=f"{OUT}/6-table-mobile.png", full_page=True)

    # render every question + solution once to catch KaTeX errors
    pg.set_viewport_size({"width": 1000, "height": 900})
    bad = pg.evaluate("""() => {
      const out = [];
      for (const q of window.QUESTIONS) {
        const d = document.createElement('div');
        d.innerHTML = q.q + q.options.join(' ') + q.solution;
        renderMathInElement(d, {delimiters:[{left:'\\\\(',right:'\\\\)',display:false}], throwOnError:false});
        if (d.querySelector('.katex-error') || /\\\\\\(/.test(d.textContent)) out.push(q.id);
      }
      return out; }""")
    assert not bad, f"KaTeX problems: {bad}"
    b.close()

print("errors:", errors)
print("ALL TESTS PASSED" if not errors else "page errors present")
