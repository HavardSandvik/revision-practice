"""Render every question that has a figure (or the given ids) to PNG, plus contact sheets for quick inspection.

  python3 tools/checks/figs.py ROUND [--ids P35-401,...] [--prefix P35]

Writes tools/checks/out/ROUND/figs/ID.png and sheet-N.png (six questions per sheet). Look at every sheet.
"""
import argparse, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import OUT, serve, route, launch
from playwright.sync_api import sync_playwright

ap = argparse.ArgumentParser(); ap.add_argument("round"); ap.add_argument("--ids"); ap.add_argument("--prefix", default="P")
a = ap.parse_args()
d = os.path.join(OUT, a.round, "figs"); os.makedirs(d, exist_ok=True)
with serve() as site, sync_playwright() as p:
    b = launch(p)
    pg = b.new_page(viewport={"width": 640, "height": 900}); pg.route("**/*", route)
    pg.goto(site + "/index.html"); pg.wait_for_timeout(600)
    pg.add_style_tag(content="header, .topbar, nav { display: none !important }")  # the sticky header would cover tall questions
    ids = a.ids.split(",") if a.ids else pg.evaluate("p => window.PHYS_QUESTIONS.concat(window.CHEM_QUESTIONS || []).filter(q => q.id.startsWith(p) && /<svg/.test(q.q + q.options.join(''))).map(q => q.id)", a.prefix)
    for i in ids:
        pg.evaluate("""id => { const q = window.PHYS_QUESTIONS.concat(window.CHEM_QUESTIONS || []).find(x => x.id === id);
          document.getElementById('app').innerHTML = `<div class='card'><div class='qmeta'><span>${id}</span></div><div class='qtext'>${q.q}</div><div class='opts'>${q.options.map((o,k)=>`<div class='opt'><span class='L'>${'ABCD'[k]}</span><span>${o}</span></div>`).join('')}</div></div>`;
          renderMathInElement(document.getElementById('app'), {delimiters:[{left:'\\\\(',right:'\\\\)',display:false}]}); }""", i)
        pg.wait_for_timeout(80)
        pg.locator(".card").screenshot(path=f"{d}/{i}.png")
    b.close()
try:
    from PIL import Image
    files = [f"{d}/{i}.png" for i in ids]
    for n in range(0, len(files), 6):
        ims = [Image.open(f) for f in files[n:n + 6]]
        w = max(i.width for i in ims); rows = [ims[k:k + 2] for k in range(0, len(ims), 2)]
        S = Image.new("RGB", (w * 2, sum(max(i.height for i in r) for r in rows)), "white"); y = 0
        for r in rows:
            for k, im in enumerate(r): S.paste(im, (k * w, y))
            y += max(i.height for i in r)
        S.save(f"{d}/sheet-{n // 6 + 1}.png")
except ImportError:
    print("pip install pillow for contact sheets")
print(len(ids), "rendered ->", d)
