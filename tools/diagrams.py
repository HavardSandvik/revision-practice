"""SVG diagrams for the physics bank, drawn from the same numbers as the questions.

Style follows AQA papers: plain line drawings, labels on the drawing, "not to scale" where the
geometry is exaggerated. Each figure carries a <desc> so screen readers (and text-only checks)
get the same information.
"""
import math
from math import sin, cos, tan, radians

_uid = [0]

def svg(w, h, body, desc, not_to_scale=False):
    _uid[0] += 1
    u = _uid[0]
    defs = (f'<defs><marker id="ah{u}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
            f'<path d="M0,0 L10,5 L0,10 z" class="ahd"/></marker></defs>')
    body = body.replace("MARK", f"url(#ah{u})")
    nts = f'<text x="{w-6}" y="{h-6}" class="nts" text-anchor="end">not to scale</text>' if not_to_scale else ""
    return (f'<svg class="fig dg" viewBox="0 0 {w} {h}" style="max-width:{w}px" role="img" aria-label="{desc}">'
            f'<desc>{desc}</desc>{defs}{body}{nts}</svg>')

def ln(x1, y1, x2, y2, cls="sd"):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="{cls}"/>'

def arrow(x1, y1, x2, y2, cls="ar"):
    return f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{x2:.1f}" y2="{y2:.1f}" class="{cls}" marker-end="MARK"/>'

def tx(x, y, s, anchor="middle", cls="lb"):
    return f'<text x="{x:.1f}" y="{y:.1f}" class="{cls}" text-anchor="{anchor}">{s}</text>'

def rect(x, y, w, h, cls="bx", extra=""):
    return f'<rect x="{x:.1f}" y="{y:.1f}" width="{w:.1f}" height="{h:.1f}" class="{cls}" {extra}/>'

def poly(pts, cls="bx"):
    return f'<polygon points="{" ".join(f"{x:.1f},{y:.1f}" for x, y in pts)}" class="{cls}"/>'

def dim(x1, x2, y, label):
    """Horizontal dimension line with end ticks and a centred label."""
    return (ln(x1, y, x2, y, "dm") + ln(x1, y - 5, x1, y + 5, "dm") + ln(x2, y - 5, x2, y + 5, "dm")
            + f'<rect x="{(x1+x2)/2-(4+3.6*len(label)):.1f}" y="{y-8:.1f}" width="{8+7.2*len(label):.1f}" height="15" class="lbg"/>' + tx((x1 + x2) / 2, y + 4, label))

def vdim(x, y1, y2, label, side=-1):
    return (ln(x, y1, x, y2, "dm") + ln(x - 5, y1, x + 5, y1, "dm") + ln(x - 5, y2, x + 5, y2, "dm")
            + tx(x + side * 8, (y1 + y2) / 2 + 4, label, "end" if side < 0 else "start"))

def ground(x1, x2, y):
    h = ln(x1, y, x2, y, "sd")
    for x in range(int(x1) + 4, int(x2), 10):
        h += ln(x, y, x - 7, y + 7, "ht")
    return h

def wall(x, y1, y2):
    h = ln(x, y1, x, y2, "sd")
    for y in range(int(y1) + 4, int(y2), 10):
        h += ln(x, y, x - 7, y + 7, "ht")
    return h

def ceiling(x1, x2, y):
    h = ln(x1, y, x2, y, "sd")
    for x in range(int(x1) + 4, int(x2), 10):
        h += ln(x, y, x - 7, y - 7, "ht")
    return h

def pivot(x, y):
    return poly([(x, y), (x - 9, y + 15), (x + 9, y + 15)], "pv")

def arc(cx, cy, r, a1, a2, label, lr=None):
    """Angle arc from a1 to a2 (degrees, measured anticlockwise from +x, SVG y down)."""
    p1 = (cx + r * cos(radians(a1)), cy - r * sin(radians(a1)))
    p2 = (cx + r * cos(radians(a2)), cy - r * sin(radians(a2)))
    large = 1 if abs(a2 - a1) > 180 else 0
    sweep = 0 if a2 > a1 else 1
    am = radians((a1 + a2) / 2); lr = lr or r + 14
    return (f'<path d="M{p1[0]:.1f},{p1[1]:.1f} A{r},{r} 0 {large} {sweep} {p2[0]:.1f},{p2[1]:.1f}" class="dm"/>'
            + tx(cx + lr * cos(am), cy - lr * sin(am) + 4, label))

# ------------------------------------------------------------------ mechanics set-ups
def beam(L, label_len, supports=(), loads=(), weight=None, dims=(), up=(), w=380, h=200, desc=""):
    """Horizontal beam. supports: list of (x_m, 'pivot'). loads: (x_m, label, 'down'|'up').
    weight: (x_m, label) drawn dashed from centre. dims: (x1_m, x2_m, label, row)."""
    X0, X1, Y = 30, w - 30, 70
    X = lambda x: X0 + (X1 - X0) * x / L
    b = rect(X0, Y, X1 - X0, 10, "bm")
    for x, kind in supports:
        b += pivot(X(x), Y + 10)
    for x, lab, d in loads:
        if d == "down":
            b += arrow(X(x), Y - 38, X(x), Y - 2) + tx(X(x), Y - 44, lab)
        else:
            b += arrow(X(x), Y + 62, X(x), Y + 12) + tx(X(x), Y + 76, lab)
    if weight:
        x, lab = weight
        b += arrow(X(x), Y + 10, X(x), Y + 48, "ar dash") + tx(X(x) + 6, Y + 58, lab, "start")
    for x1, x2, lab, row in dims:
        b += dim(X(x1), X(x2), Y + 96 + 22 * row, lab)
    return svg(w, h, b, desc)

def slope(angle, block_label, forces=(), rope=False, w=380, h=210, desc="", weight=None):
    """Incline rising to the right. forces: (direction 'up'|'down', label) parallel to the slope.
    rope: rope parallel to the slope, tied to a post at the top. weight: label for a vertical weight arrow."""
    a = radians(angle)
    x0, y0 = 30, h - 30
    run = w - 90
    rise = min(run * tan(a), h - 60)
    run = rise / tan(a)
    tx_, ty_ = x0 + run, y0 - rise
    b = ground(x0 - 10, tx_ + 30, y0) + poly([(x0, y0), (tx_, y0), (tx_, ty_)], "sl")
    b += arc(x0, y0, 34, 0, angle, f"{angle:g}°", 48)
    t = 0.5
    bx, by = x0 + run * t, y0 - rise * t
    bw, bh = 46, 30
    g = f'<g transform="translate({bx:.1f},{by:.1f}) rotate({-angle})">{rect(-bw/2, -bh, bw, bh)}'
    if block_label:
        g += tx(0, -bh / 2 + 4, block_label)
    for d, lab in forces:
        if d == "up":
            g += arrow(bw / 2, -bh / 2, bw / 2 + 60, -bh / 2) + tx(bw / 2 + 40, -bh / 2 - 8, lab)
        else:
            g += arrow(-bw / 2, -bh / 2 + 6, -bw / 2 - 52, -bh / 2 + 6) + tx(-bw / 2 - 36, -bh / 2 - 2, lab)
    g += "</g>"
    b += g
    # centre of the box in page coordinates
    cxb, cyb = bx - (bh / 2) * sin(a), by - (bh / 2) * cos(a)
    if rope:
        # post at the top of the slope; rope from the box's upper face, parallel to the slope
        sx, sy = bx + (bw / 2) * cos(a) - (bh / 2) * sin(a), by - (bw / 2) * sin(a) - (bh / 2) * cos(a)
        L = (tx_ - sx) / cos(a) + 6
        ex, ey = sx + L * cos(a), sy - L * sin(a)
        b += ln(sx, sy, ex, ey, "rp") + rect(ex - 3, ey - 6, 8, (ty_ - ey) + 6, "pv") + tx((sx + ex) / 2 - 8, (sy + ey) / 2 - 10, "rope", cls="lbs")
    if weight:
        b += arrow(cxb, cyb, cxb, cyb + 56) + tx(cxb + 8, cyb + 52, weight, "start")
    return svg(w, h, b, desc)

def two_strings(a1, a2, wlabel, w=380, h=190, desc=""):
    """Weight hanging from two strings; a1 left string angle to horizontal, a2 right string."""
    yC, yK = 24, 140
    dy = yK - yC
    run_l, run_r = dy / tan(radians(a1)), dy / tan(radians(a2))
    kx = 30 + run_l + (w - 60 - run_l - run_r) / 2
    xl = kx - run_l; xr = kx + run_r
    b = ceiling(xl - 20, xr + 20, yC) + ln(xl, yC, kx, yK, "rp") + ln(xr, yC, kx, yK, "rp")
    b += ln(kx - 70, yK, kx + 70, yK, "dm dash")
    b += arc(kx, yK, 30, 180 - a1, 180, f"{a1:g}°", 46) + arc(kx, yK, 30, 0, a2, f"{a2:g}°", 46)
    b += rect(kx - 22, yK, 44, 28) + tx(kx, yK + 19, wlabel)
    return svg(w, h, b, desc)

def lamp(angle, mlabel, w=380, h=150, desc=""):
    y0 = 40
    xl, xr = 40, w - 40
    sag = (xr - xl) / 2 * tan(radians(angle))
    kx, ky = w / 2, y0 + sag
    b = wall(xl, y0 - 25, y0 + 60) + wall(xr, y0 - 25, y0 + 60)
    b = ln(xl, y0 - 25, xl, y0 + 60) + ln(xr, y0 - 25, xr, y0 + 60)
    b += ln(xl, y0, kx, ky, "rp") + ln(xr, y0, kx, ky, "rp") + ln(xl, y0, xr, y0, "dm dash")
    b += arc(xl, y0, 70, -angle, 0, f"{angle:g}°", 84) + arc(xr, y0, 70, 180, 180 + angle, f"{angle:g}°", 84)
    b += f'<circle cx="{kx:.1f}" cy="{ky + 16:.1f}" r="12" class="bx"/>' + ln(kx, ky, kx, ky + 4) + tx(kx, ky + 46, mlabel)
    return svg(w, h, b, desc, not_to_scale=False)

def pulley(m1, m2, w=300, h=230, desc=""):
    cx, cy, r = w / 2, 46, 30
    b = ceiling(cx - 40, cx + 40, 12) + ln(cx, 12, cx, cy - r) + f'<circle cx="{cx}" cy="{cy}" r="{r}" class="bx"/>' + f'<circle cx="{cx}" cy="{cy}" r="3" class="pvd"/>'
    b += ln(cx - r, cy, cx - r, 150, "rp") + ln(cx + r, cy, cx + r, 120, "rp")
    b += rect(cx - r - 24, 150, 48, 40) + tx(cx - r, 175, m1) + rect(cx + r - 20, 120, 40, 34) + tx(cx + r, 142, m2)
    return svg(w, h, b, desc)

def blocks(m1, m2, flabel, w=380, h=120, desc=""):
    y = 90
    b = ground(20, w - 20, y) + rect(140, y - 50, 80, 50) + tx(180, y - 21, m1) + rect(220, y - 36, 62, 36) + tx(251, y - 14, m2)
    b += arrow(60, y - 25, 138, y - 25) + tx(90, y - 33, flabel)
    return svg(w, h, b, desc)

def truck(mT, mC, F, RT, RC, w=420, h=130, desc=""):
    y = 110
    b = ground(10, w - 10, y)
    b += rect(220, y - 52, 110, 40) + rect(330, y - 40, 34, 28) + f'<circle cx="245" cy="{y-8}" r="8" class="bx"/><circle cx="345" cy="{y-8}" r="8" class="bx"/>'
    b += tx(275, y - 28, mT) + ln(150, y - 26, 220, y - 26, "sd") + tx(185, y - 32, "tow bar", cls="lbs")
    b += rect(70, y - 42, 80, 30) + f'<circle cx="110" cy="{y-8}" r="8" class="bx"/>' + tx(110, y - 22, mC)
    b += arrow(366, y - 26, 404, y - 26) + tx(390, y - 46, F)
    return svg(w, h, b, desc)

def spanner(Llabel, F, ang, w=380, h=170, desc=""):
    cx, cy = 50, 110
    hexa = [(cx + 16 * cos(radians(60 * k)), cy + 16 * sin(radians(60 * k))) for k in range(6)]
    b = poly(hexa, "pv") + f'<rect x="{cx}" y="{cy-7}" width="240" height="14" rx="6" class="bm"/>'
    ex = cx + 240
    ax, ay = ex + 70 * cos(radians(180 - ang)) * -1, cy - 70 * sin(radians(ang))
    b += arrow(ex, cy, ex - 90 * cos(radians(ang)) * -1 if False else ex + 0, cy, "dm")
    b = poly(hexa, "pv") + f'<rect x="{cx}" y="{cy-7}" width="240" height="14" rx="6" class="bm"/>'
    tipx, tipy = ex + 80 * cos(radians(ang)), cy - 80 * sin(radians(ang))
    b += arrow(ex, cy, tipx, tipy) + tx(tipx + 6, tipy, F, "start")
    b += ln(ex, cy, ex + 80, cy, "dm dash") + arc(ex, cy, 30, 0, ang, f"{ang:g}°", 44)
    b += dim(cx, ex, cy + 36, Llabel)
    return svg(w, h, b, desc)

def cliff(H_label, v_label, d_label, w=380, h=210, theta=False, desc=""):
    top, base = 40, h - 30
    cx = 90
    b = poly([(10, top), (cx, top), (cx, base), (10, base)], "sl") + ground(cx, w - 10, base)
    b += f'<circle cx="{cx-6}" cy="{top-6}" r="6" class="bx"/>' + arrow(cx, top - 6, cx + 56, top - 6) + tx(cx + 30, top - 14, v_label)
    # dashed trajectory
    lx = w - 60
    pts = " ".join(f"{cx + (lx - cx) * s:.1f},{top - 6 + (base - top + 6) * s * s:.1f}" for s in [i / 20 for i in range(21)])
    b += f'<polyline points="{pts}" class="dm dash" fill="none"/>'
    b += vdim(cx + 16, top, base, H_label, 1)
    if d_label:
        b += dim(cx, lx, base + 18, d_label)
    if theta:
        s_ = 0.8
        px, py = cx + (lx - cx) * s_, top - 6 + (base - top + 6) * s_ * s_
        dx, dy = (lx - cx), 2 * (base - top + 6) * s_
        n = math.hypot(dx, dy); ux, uy = dx / n, dy / n
        b += arrow(px, py, px + 40 * ux, py + 40 * uy) + ln(px, py, px + 46, py, "dm dash")
        ang = math.degrees(math.atan2(dy, dx))
        b += arc(px, py, 22, -ang, 0, "θ", 34)
    return svg(w, h + 10, b, desc, not_to_scale=True)

def table(H_label, v_label, w=360, h=190, desc=""):
    top, base = 60, h - 34
    b = ground(10, w - 10, base) + rect(20, top, 110, 10, "bm") + ln(30, top + 10, 30, base) + ln(120, top + 10, 120, base)
    b += f'<circle cx="124" cy="{top-6}" r="6" class="bx"/>' + arrow(130, top - 6, 186, top - 6) + tx(160, top - 14, v_label)
    lx = w - 40
    pts = " ".join(f"{124 + (lx - 124) * s:.1f},{top - 6 + (base - top + 6) * s * s:.1f}" for s in [i / 20 for i in range(21)])
    b += f'<polyline points="{pts}" class="dm dash" fill="none"/>' + vdim(150, top + 10, base, H_label, 1).replace('x1="150', 'x1="150')
    b = b  # height dimension drawn just right of the table edge
    return svg(w, h, b, desc, not_to_scale=True)

def sledge(F, ang, w=360, h=130, desc=""):
    y = 100
    b = ground(10, w - 10, y) + poly([(110, y - 26), (190, y - 26), (200, y - 8), (100, y - 8)], "bx") + ln(96, y - 2, 204, y - 2)
    tipx, tipy = 190 + 120 * cos(radians(ang)), y - 26 - 120 * sin(radians(ang))
    b += arrow(190, y - 26, tipx, tipy) + tx(tipx + 4, tipy + 4, F, "start") + ln(190, y - 26, 300, y - 26, "dm dash") + arc(190, y - 26, 40, 0, ang, f"{ang:g}°", 54)
    return svg(w, h, b, desc)

def topple(w=300, h=180, desc=""):
    x0, y0, ang = 30, h - 30, 20
    L = 240
    b = ground(x0 - 10, x0 + L + 10, y0) + f'<g transform="translate({x0},{y0}) rotate({-ang})">{rect(0, -8, L, 8, "bm")}{rect(130, -78, 34, 70)}</g>'
    b += arc(x0, y0, 40, 0, ang, "θ", 54)
    return svg(w, h, b, desc)

def _spring(x, y1, y2, n=7):
    pts = [(x, y1), (x, y1 + 6)]
    for i in range(1, n * 2):
        pts.append((x + (8 if i % 2 else -8), y1 + 6 + (y2 - y1 - 12) * i / (n * 2)))
    pts += [(x, y2 - 6), (x, y2)]
    return f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" class="sd" fill="none"/>'

def springs_series(k_label, load, w=380, h=220, desc=""):
    b = ceiling(30, 350, 20)
    b += _spring(100, 20, 90) + rect(80, 90, 40, 24) + tx(100, 106, load) + tx(100, 140, "one spring", cls="lbs")
    b += _spring(260, 20, 84) + f'<circle cx="260" cy="88" r="4" class="bx"/>' + _spring(260, 92, 156) + rect(240, 156, 40, 24) + tx(260, 172, load) + tx(260, 204, "two springs in series", cls="lbs")
    return svg(w, h, b, desc)

def springs_parallel(load, w=380, h=190, desc=""):
    b = ceiling(30, 350, 20)
    b += _spring(100, 20, 120) + rect(80, 120, 40, 24) + tx(100, 136, load) + tx(100, 170, "one spring", cls="lbs")
    b += _spring(230, 20, 70) + _spring(290, 20, 70) + rect(220, 70, 80, 8, "bm") + ln(260, 78, 260, 84) + rect(240, 84, 40, 24) + tx(260, 100, load) + tx(260, 134, "two springs in parallel", cls="lbs")
    return svg(w, h, b, desc)

def wires_joined(load, w=260, h=230, desc=""):
    b = ceiling(80, 180, 16) + ln(130, 16, 130, 100, "wire") + f'<circle cx="130" cy="100" r="4" class="pvd"/>' + ln(130, 100, 130, 184, "wire2")
    b += tx(142, 62, "steel", "start") + tx(142, 146, "brass", "start") + rect(110, 184, 40, 26) + tx(130, 201, load)
    return svg(w, h, b, desc)

def wheelbarrow(load, F, d1, d2, w=380, h=200, desc=""):
    y = 80
    ax, hx = 50, 50 + 290
    gy = y + 24
    lx = ax + (hx - ax) * (0.40 / 1.2)
    b = ground(20, hx + 30, gy)
    b += f'<circle cx="{ax}" cy="{y}" r="24" class="bx"/><circle cx="{ax}" cy="{y}" r="3" class="pvd"/>'
    b += ln(ax, y, hx, y, "bmL") + poly([(lx - 50, y - 2), (lx + 60, y - 2), (lx + 46, y - 30), (lx - 40, y - 30)], "bx") + ln(hx - 34, y, hx - 34, gy)
    b += arrow(lx, y - 58, lx, y - 32) + tx(lx, y - 62, load)
    b += arrow(hx, y + 2, hx, y - 40) + tx(hx + 6, y - 30, F, "start")
    b += ln(ax, y + 26, ax, gy + 70, "dm dash") + ln(hx, y + 4, hx, gy + 70, "dm dash") + dim(ax, lx, gy + 40, d1) + dim(ax, hx, gy + 64, d2)
    return svg(w, h, b, desc)

def hinged_beam(Llabel, W, load, ang, w=380, h=None, desc=""):
    X0, X1 = 40, 330
    rise = (X1 - X0) * tan(radians(ang))
    Y = 20 + rise
    hy = Y - rise
    b = wall(X0, 10, Y + 30) + rect(X0, Y, X1 - X0, 10, "bm") + f'<circle cx="{X0+4}" cy="{Y+5}" r="4" class="pvd"/>'
    b += ln(X0, hy, X1, Y, "rp") + arc(X1, Y, 40, 180 - ang, 180, f"{ang:g}°", 54) + tx(X0 + 156, hy + 156 * tan(radians(ang)) - 8, "cable", "start", "lbs")
    b += arrow((X0 + X1) / 2, Y + 10, (X0 + X1) / 2, Y + 44, "ar dash") + tx((X0 + X1) / 2 + 6, Y + 40, W, "start")
    b += arrow(X1, Y + 12, X1, Y + 46) + tx(X1 + 8, Y + 42, load, "start") + tx(X0 + 8, Y + 28, "hinge", "start", "lbs")
    b += dim(X0, X1, Y + 70, Llabel)
    return svg(w, int(Y + 90), b, desc)

def mini_graph(segments, xlabel="t", ylabel="v", w=220, h=130, zero_mid=True, xmid=False, xlab_up=False):
    """xlab_up=True writes the x label above the axis, for a curve that ends just below it.
    xmid=True puts the vertical axis in the middle, for graphs with negative x (e.g. I-V characteristics)."""
    L, T, R, B = 26, 10, 10, 20
    pw, ph = w - L - R, h - T - B
    ymid = T + ph / 2 if zero_mid else T + ph
    x0 = L + pw / 2 if xmid else L
    sx = pw / 2 if xmid else pw
    b = ln(x0, T, x0, T + ph, "ax") + ln(L, ymid, L + pw, ymid, "ax") + tx(x0 - 8, T + 10, ylabel, "end", "tk") + tx(L + pw, ymid - 7 if xlab_up else ymid + 14, xlabel, "end", "tk") + (tx(x0 + 5, ymid + 13, "0", "start", "tk") if xmid else tx(x0 - 6, ymid + 4, "0", "end", "tk"))
    for seg in segments:
        pts = " ".join(f"{x0 + sx * x:.1f},{ymid - (ph / 2 if zero_mid else ph) * y:.1f}" for x, y in seg)
        b += f'<polyline points="{pts}" class="ln" fill="none"/>'
    # text description for screen readers and blind checkers: axes and a few points along each line (x and y on a 0–1 scale)
    def pick(seg):
        k = max(1, len(seg) // 5)
        return " → ".join(f"({x:.2g}, {y:.2g})" for x, y in (seg[::k] + ([seg[-1]] if (len(seg) - 1) % k else [])))
    d = f"Small sketch graph of {ylabel} (vertical) against {xlabel} (horizontal), origin {'at the centre' if xmid else 'on the left'}{', zero half-way up' if zero_mid else ''}; lines: " + "; ".join(pick(seg) for seg in segments)
    return f'<svg class="fig mini" viewBox="0 0 {w} {h}" role="img"><desc>{d}</desc>{b}</svg>'


# ------------------------------------------------------------------ circuits (AQA symbols)
def _comp(kind, x1, y1, x2, y2, label="", lpos=None):
    """Component centred on the segment (x1,y1)-(x2,y2), which must be horizontal or vertical."""
    horiz = abs(y2 - y1) < 1e-6
    cx, cy = (x1 + x2) / 2, (y1 + y2) / 2
    half = {"res": 20, "var": 20, "therm": 20, "ldr": 20, "cell": 5, "batt": 12, "lamp": 11, "A": 11, "V": 11,
            "diode": 10, "switch": 14, "switchc": 14}[kind]
    out = ""
    if horiz:
        a, b = (min(x1, x2), max(x1, x2))
        out += ln(a, y1, cx - half, y1, "sd") + ln(cx + half, y1, b, y1, "sd")
    else:
        a, b = (min(y1, y2), max(y1, y2))
        out += ln(x1, a, x1, cy - half, "sd") + ln(x1, cy + half, x1, b, "sd")
    rot = 0 if horiz else 90
    if kind == "diode" and ((horiz and x2 < x1) or (not horiz and y2 < y1)):
        rot += 180  # a diode points from its first end to its second
    g = f'<g transform="translate({cx:.1f},{cy:.1f}) rotate({rot})">'
    if kind in ("res", "var", "therm", "ldr"):
        g += '<rect x="-20" y="-7" width="40" height="14" class="bx"/>'
        if kind == "var":
            g += '<line x1="-16" y1="12" x2="16" y2="-12" class="ar" marker-end="MARK"/>'
        if kind == "therm":
            g += '<polyline points="-22,12 -14,12 14,-12" class="sd"/>'
        if kind == "ldr":
            g += '<circle r="17" class="sd"/><line x1="-26" y1="-26" x2="-14" y2="-16" class="ar" marker-end="MARK"/><line x1="-16" y1="-30" x2="-4" y2="-20" class="ar" marker-end="MARK"/>'
    elif kind == "cell":
        g += '<line x1="-5" y1="-14" x2="-5" y2="14" class="sd"/><line x1="5" y1="-7" x2="5" y2="7" class="thick"/>'
    elif kind == "batt":
        g += '<line x1="-12" y1="-14" x2="-12" y2="14" class="sd"/><line x1="-4" y1="-7" x2="-4" y2="7" class="thick"/><line x1="4" y1="-14" x2="4" y2="14" class="sd"/><line x1="12" y1="-7" x2="12" y2="7" class="thick"/><line x1="-4" y1="0" x2="4" y2="0" class="dm dash"/>'
    elif kind == "lamp":
        g += '<circle r="11" class="bx"/><line x1="-7.8" y1="-7.8" x2="7.8" y2="7.8" class="sd"/><line x1="-7.8" y1="7.8" x2="7.8" y2="-7.8" class="sd"/>'
    elif kind in ("A", "V"):
        g += f'<circle r="11" class="bx"/><text x="0" y="4.5" class="lb" text-anchor="middle" transform="rotate({-rot})">{kind}</text>'
    elif kind == "diode":
        g += '<polygon points="-10,-9 -10,9 8,0" class="pv"/><line x1="9" y1="-9" x2="9" y2="9" class="sd"/>'
    elif kind == "switch":
        g += '<circle cx="-14" cy="0" r="2.5" class="pvd"/><circle cx="14" cy="0" r="2.5" class="pvd"/><line x1="-14" y1="0" x2="12" y2="-12" class="sd"/>'
    elif kind == "switchc":
        g += '<circle cx="-14" cy="0" r="2.5" class="pvd"/><circle cx="14" cy="0" r="2.5" class="pvd"/><line x1="-14" y1="0" x2="14" y2="0" class="sd"/>'
    g += "</g>"
    out += g
    if label:
        if lpos:
            out += tx(lpos[0], lpos[1], label)
        elif horiz:
            out += tx(cx, cy - (24 if kind not in ("ldr",) else 30), label)
        else:
            out += tx(cx + (26 if kind not in ("ldr",) else 32), cy + 4, label, "start")
    return out

def circuit(parts, w=380, h=220, desc=""):
    """parts: ("wire", x1,y1,x2,y2) | (kind, x1,y1,x2,y2, label[, (lx,ly)]) | ("dot", x,y) | ("text", x,y,s) | ("arrow", x1,y1,x2,y2,label)"""
    b = ""
    for p in parts:
        k = p[0]
        if k == "wire":
            b += ln(*p[1:5], "sd")
        elif k == "dot":
            b += f'<circle cx="{p[1]}" cy="{p[2]}" r="3.2" class="pvd"/>'
        elif k == "text":
            b += tx(p[1], p[2], p[3], p[4] if len(p) > 4 else "middle")
        elif k == "arrow":
            b += arrow(*p[1:5]) + (tx(p[5][0], p[5][1], p[6]) if len(p) > 6 else "")
        else:
            b += _comp(k, *p[1:5], *(p[5:6] or [""]), *(p[6:7] or [None]))
    return svg(w, h, b, desc)

# ------------------------------------------------------------------ waves and optics
def wave_axes(L, T, pw, ph, xlabel, ylabel):
    return (ln(L, T, L, T + ph, "ax") + ln(L, T + ph / 2, L + pw, T + ph / 2, "ax")
            + tx(L + pw, T + ph / 2 + 16, xlabel, "end", "lbs") + tx(L - 6, T + 10, ylabel, "end", "lbs"))

def stationary(loops, label_len="", points=(), w=380, h=150, desc=""):
    """String fixed at both ends showing `loops` loops (envelope at two extremes). points: (x_fraction, label)."""
    L, R, mid, A = 30, w - 30, h / 2 - 6, 34
    pw = R - L
    b = rect(L - 8, mid - 30, 8, 60, "pv") + rect(R, mid - 30, 8, 60, "pv")
    for sgn in (1, -1):
        pts = " ".join(f"{L + pw * k / 200:.1f},{mid - sgn * A * math.sin(math.pi * loops * k / 200):.1f}" for k in range(201))
        b += f'<polyline points="{pts}" class="sd" fill="none"/>'
    b += ln(L, mid, R, mid, "dm dash")
    for xf, lab in points:
        x = L + pw * xf
        y = mid - A * math.sin(math.pi * loops * xf)
        b += f'<circle cx="{x:.1f}" cy="{y:.1f}" r="3.5" class="pvd"/>' + tx(x, y - 10 if y < mid else y + 18, lab)
    if label_len:
        b += dim(L, R, h - 16, label_len)
    return svg(w, h, b, desc)

def longitudinal(spacing_label, w=380, h=120, desc=""):
    """Rows of vertical lines bunched into compressions; dimension between two compression centres."""
    L, R, y1, y2 = 20, w - 20, 20, 76
    lam = (R - L) / 3.2
    b = ""
    x = L
    while x < R:
        b += ln(x, y1, x, y2, "sd")
        phase = 2 * math.pi * (x - L - lam * 0.25) / lam
        x += 9 - 5.5 * math.cos(phase)
    c1 = L + lam * 0.25; c2 = c1 + lam
    b += tx(c1, y1 - 6, "C", cls="lbs") + tx(c2, y1 - 6, "C", cls="lbs")
    b += dim(c1, c2, y2 + 22, spacing_label)
    return svg(w, h, b, desc)

def refraction(n_top, n_bot, i_deg, r_deg=None, tir=False, w=320, h=230, label_i="", label_r="", desc=""):
    cx, cy = w / 2, h / 2
    b = rect(0, cy, w, h - cy, "sl") + ln(0, cy, w, cy, "sd") + ln(cx, 14, cx, h - 14, "dm dash")
    b += tx(10, 22, n_top, "start", "lbs") + tx(10, cy + 22, n_bot, "start", "lbs")
    ia = radians(i_deg)
    sx, sy = cx - 95 * sin(ia), cy - 95 * cos(ia)
    b += arrow(sx, sy, cx - 2 * sin(ia), cy - 2 * cos(ia)) + arc(cx, cy, 30, 90, 90 + i_deg, label_i or f"{i_deg:g}°", 44)
    if r_deg is not None and not tir:
        ra = radians(r_deg)
        b += arrow(cx, cy, cx + 95 * sin(ra), cy + 95 * cos(ra))
    if tir:
        b += arrow(cx, cy, cx + 95 * sin(ia), cy - 95 * cos(ia))
    return svg(w, h, b, desc)

def glass_block(i_deg, w=320, h=220, desc=""):
    """Ray inside a block meeting the top surface at i_deg to the normal."""
    x0, x1, y0, y1 = 30, w - 30, 70, 190
    b = rect(x0, y0, x1 - x0, y1 - y0, "sl")
    px, py = w / 2, y0
    ia = radians(i_deg)
    sx, sy = px - 110 * sin(ia), py + 110 * cos(ia)
    b += arrow(sx, sy, px - 2 * sin(ia), py + 2 * cos(ia)) + ln(px, y0 - 50, px, y0 + 60, "dm dash")
    b += arc(px, py, 34, 270 - i_deg, 270, f"{i_deg:g}°", 48) + tx(x1 - 6, y1 - 10, "glass", "end", "lbs") + tx(x1 - 6, y0 - 10, "air", "end", "lbs")
    return svg(w, h, b, desc)


# ------------------------------------------------------------------ 3.2 particles and radiation
_NAMES = {"e-": ("e", "", "−", False, "electron"), "e+": ("e", "", "+", False, "positron"),
          "ve": ("ν", "e", "", False, "electron neutrino"), "vebar": ("ν", "e", "", True, "electron antineutrino"),
          "vm": ("ν", "μ", "", False, "muon neutrino"), "vmbar": ("ν", "μ", "", True, "muon antineutrino"),
          "mu-": ("μ", "", "−", False, "muon"), "mu+": ("μ", "", "+", False, "antimuon"),
          "p": ("p", "", "", False, "proton"), "n": ("n", "", "", False, "neutron"), "pbar": ("p", "", "", True, "antiproton"),
          "W+": ("W", "", "+", False, "W+ boson"), "W-": ("W", "", "−", False, "W− boson"), "gamma": ("γ", "", "", False, "virtual photon"),
          "u": ("u", "", "", False, "up quark"), "d": ("d", "", "", False, "down quark"), "s": ("s", "", "", False, "strange quark"),
          "pi+": ("π", "", "+", False, "π+ meson"), "pi-": ("π", "", "−", False, "π− meson"), "pi0": ("π", "", "0", False, "π0 meson")}

def plabel(x, y, key, anchor="start"):
    """Particle symbol with optional bar, subscript and superscript, e.g. 'vebar' -> electron antineutrino.
    Any other string is drawn as plain text (use it for letters such as 'X' that stand for an unknown particle)."""
    if key not in _NAMES:
        return tx(x, y, key, anchor)
    g, sub, sup, bar, _ = _NAMES[key]
    wdt = 8 + (6 if sub else 0) + (6 if sup else 0)
    x0 = x - wdt / 2 if anchor == "middle" else (x - wdt if anchor == "end" else x)
    t = f'<text x="{x0:.1f}" y="{y:.1f}" class="lb">{g}'
    if sub: t += f'<tspan dy="4" font-size="10">{sub}</tspan>' + (f'<tspan dy="-11" font-size="10">{sup}</tspan>' if sup else "")
    elif sup: t += f'<tspan dy="-6" font-size="10">{sup}</tspan>'
    t += "</text>"
    if bar: t += ln(x0 + 0.5, y - 12, x0 + 7.5, y - 12)
    return t

def pname(key):
    return _NAMES[key][4] if key in _NAMES else key

def _wavy(x1, y1, x2, y2, n=7, amp=4):
    L = math.hypot(x2 - x1, y2 - y1); ux, uy = (x2 - x1) / L, (y2 - y1) / L
    pts = []
    for k in range(n * 8 + 1):
        t = k / (n * 8); s = amp * math.sin(2 * math.pi * n * t)
        pts.append(f"{x1 + ux * L * t - uy * s:.1f},{y1 + uy * L * t + ux * s:.1f}")
    return f'<polyline points="{" ".join(pts)}" class="sd"/>'

def feynman(left, right, exchange, w=300, h=210, desc_extra=""):
    """AQA-style Feynman diagram, time upwards. left = (incoming, outgoing) on the left vertex.
    right = (incoming, outgoing) for a two-particle interaction, or (None, (out1, out2)) when the exchange
    particle decays into two particles at the right vertex (beta decay). exchange = a _NAMES key ('gamma' is
    drawn wavy, W bosons as a straight line), or a letter for an unknown particle. Particles are keys of _NAMES
    or letters such as 'X'. The text description lists every line, so the figure can be solved from it."""
    lx, rx = 80, w - 80
    vy_l, vy_r = h / 2 + (12 if right[0] is None else 0), h / 2 - (22 if right[0] is None else 0)
    b = ""
    b += arrow(lx - 40, h - 20, lx, vy_l + 4) + ln(lx, vy_l, lx, vy_l) + arrow(lx, vy_l, lx - 40, 24)
    b += plabel(lx - 46, h - 14, left[0], "end") + plabel(lx - 46, 30, left[1], "end")
    if right[0] is not None:
        b += arrow(rx + 40, h - 20, rx, vy_r + 4) + arrow(rx, vy_r, rx + 40, 24)
        b += plabel(rx + 46, h - 14, right[0]) + plabel(rx + 46, 30, right[1])
    else:
        o1, o2 = right[1]
        b += arrow(rx, vy_r, rx + 30, 22) + arrow(rx, vy_r, rx + 62, vy_r + 6)
        b += plabel(rx + 34, 22, o1) + plabel(rx + 68, vy_r + 10, o2)
    b += (_wavy(lx, vy_l, rx, vy_r) if exchange == "gamma" else ln(lx, vy_l, rx, vy_r))
    b += plabel((lx + rx) / 2, (vy_l + vy_r) / 2 - 10, exchange, "middle")
    b += f'<circle cx="{lx}" cy="{vy_l:.1f}" r="2.5" class="pvd"/><circle cx="{rx}" cy="{vy_r:.1f}" r="2.5" class="pvd"/>'
    b += arrow(14, h - 30, 14, h - 90) + tx(20, h - 60, "time", "start", "lbs")
    if right[0] is not None:
        d = (f"Feynman diagram, time upwards. Left: {pname(left[0])} comes in and {pname(left[1])} goes out at one vertex. "
             f"Right: {pname(right[0])} comes in and {pname(right[1])} goes out at the other vertex. "
             f"Exchange particle between the vertices: {pname(exchange)}.")
    else:
        d = (f"Feynman diagram, time upwards. {pname(left[0])} comes in and {pname(left[1])} goes out at the left vertex; "
             f"an exchange particle ({pname(exchange)}) goes from this vertex to a second vertex, where it produces "
             f"{pname(right[1][0])} and {pname(right[1][1])}.")
    return svg(w, h, b, (d + " " + desc_extra).strip())

def energy_levels(levels, arrows=(), w=340, h=230, unit="eV", fmt="{:.2f}", desc_extra="", to_scale=True, show_values=True):
    """levels: [(name, energy)], drawn to scale (lowest at the bottom). arrows: [(from_name, to_name, label)].
    Energies are written on the right (fmt), names on the left. Returns an SVG with a full text description."""
    E = [e for _, e in levels]; lo, hi = min(E), max(E)
    T, B = 18, 18
    if to_scale:
        Y = lambda e: T + (h - T - B) * (1 - (e - lo) / (hi - lo)) if hi > lo else h / 2
    else:   # equally spaced in order of energy, for diagrams where some levels are too close to draw arrows between
        rank = {v: i for i, v in enumerate(sorted(set(E)))}
        Y = lambda e: T + (h - T - B) * (1 - rank[e] / max(1, len(rank) - 1))
    x1, x2 = 70, w - 90
    b = ""
    # lines stay to scale; labels of close levels are pushed apart (at least 14 px) so they stay readable
    order = sorted(levels, key=lambda t: t[1])
    ly, prev = {}, None
    for name, e in order:
        y = Y(e) + 4
        if prev is not None and prev - y < 14: y = prev - 14
        ly[name] = prev = y
    for name, e in levels:
        b += ln(x1, Y(e), x2, Y(e), "sd")
        b += tx(x1 - 8, ly[name], name, "end")
        if show_values:
            b += tx(x2 + 8, ly[name], (fmt.format(e).replace("-", "−") + f" {unit}"), "start")
    pos = {n: e for n, e in levels}
    k = 0
    for a, c, lab in arrows:
        k += 1
        x = x1 + (x2 - x1) * k / (len(arrows) + 1)
        b += arrow(x, Y(pos[a]), x, Y(pos[c]))
        if lab: b += tx(x + 5, (Y(pos[a]) + Y(pos[c])) / 2 + 4, lab, "start")
    d = ("Energy level diagram" + (" drawn to scale" if to_scale else "") + ". Levels: "
         + "; ".join(f"{n}" + (f" at {fmt.format(e)} {unit}" if show_values else "") for n, e in levels)
         + (". Arrows: " + "; ".join(f"from {a} to {c}" + (f" labelled {lab}" if lab else "") for a, c, lab in arrows) if arrows else "") + ".")
    return svg(w, h, b, (d + " " + desc_extra).strip())
