r"""AQA A-level Physics multiple-choice bank.

Run:  python3 tools/physics_questions.py
Writes physics-spec.js and physics-questions.js after checking every question.

Rules enforced by the build:
- 4 options, AQA style (numeric options in ascending order, fixed order in the app).
- Numeric questions: options are generated from SI values, the correct value is
  recomputed here from the physics, and must match exactly one option (others
  must differ by more than 3%).
- Every wrong option carries a note of the mistake it represents.
- Every question is tagged with a sub-topic that exists in the AQA spec.
g = 9.81 N kg^-1 throughout, as on the AQA data sheet.
"""
import json, math, os, sys
from math import sin, cos, tan, radians, sqrt, pi

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import physics_spec

g = 9.81
PQ = []

# ------------------------------------------------------------------ formatting
def fmt(v, sig=2, unit=""):
    """LaTeX for a number to `sig` significant figures, in standard form when large/small."""
    if v == 0:
        s = "0"
    else:
        v = _rounded(v, sig)
        e = math.floor(math.log10(abs(v)))
        if -2 <= e <= 3:
            dec = max(sig - 1 - e, 0)
            s = f"{v:.{dec}f}"
        else:
            m = v / 10 ** e
            m = round(m, sig - 1)
            if abs(m) >= 10:
                m /= 10; e += 1
            s = f"{m:.{sig-1}f} \\times 10^{{{e}}}"
    return rf"\({s}{unit}\)"

def _rounded(v, sig):
    """Round to sig figs, halves away from zero (as students would), not banker's rounding."""
    from decimal import Decimal, ROUND_HALF_UP
    if v == 0: return 0
    e = math.floor(math.log10(abs(v)))
    q = Decimal(1).scaleb(e - sig + 1)
    return float(Decimal(repr(v)).quantize(q, rounding=ROUND_HALF_UP))

def num(id, sub, q, values, correct, sig, unit, why, solution, kind="calc", diff=2, wrongvals=None):
    """Numeric MCQ. `values` = the four option values in ascending order (SI).
    `correct` = value recomputed from the physics. `why` = mistake note per option (None for correct)."""
    assert values == sorted(values), f"{id}: options not ascending"
    rv = [_rounded(v, sig) for v in values]
    hits = [i for i, v in enumerate(rv) if abs(v - _rounded(correct, sig)) <= 0.005 * abs(correct)]
    assert len(hits) == 1, f"{id}: computed {correct} matches options {hits} of {rv}"
    a = hits[0]
    assert rv[a] == _rounded(correct, sig), f"{id}: shown answer {rv[a]} is not {correct} correctly rounded"
    for i, v in enumerate(rv):
        if i != a:
            assert abs(v - correct) > 0.03 * abs(correct), f"{id}: option {i} too close to answer"
    assert why[a] is None and all(why[i] for i in range(4) if i != a), f"{id}: why notes incomplete"
    # each listed wrong option must really be what its named mistake gives
    for i, v in (wrongvals or {}).items():
        assert i != a and _rounded(v, sig) == rv[i], f"{id}: distractor {i} is {rv[i]} but its mistake gives {_rounded(v, sig)}"
    PQ.append(dict(id=id, spec=[sub], q=q, options=[fmt(v, sig, unit) for v in values],
                   answer=a, why=why, solution=solution, kind=kind, diff=diff, numeric=True))

def txt(id, sub, q, options, answer, why, solution, kind="concept", diff=2, ordered=False):
    a = "ABCD".index(answer)
    assert len(options) == 4 and len(set(options)) == 4, id
    assert why[a] is None and all(why[i] for i in range(4) if i != a), f"{id}: why notes incomplete"
    PQ.append(dict(id=id, spec=[sub], q=q, options=options, answer=a, why=why,
                   solution=solution, kind=kind, diff=diff, ordered=ordered))

# ------------------------------------------------------------------ shorter forms used from section 3.6 on
import re as _re
def units(u):
    """'m s-1' -> LaTeX for the unit, with a leading space: '\\text{ m}\\text{ s}^{-1}'."""
    if u == "c": return "c"  # speeds as a fraction of the speed of light: 0.80c
    out = ""
    for t in u.split():
        if t in ("%", "°"): out += r"\%" if t == "%" else r"^\circ"; continue
        m = _re.fullmatch(r"([^\d\-−]+)(-?\d+)?", t); assert m, u
        s, p = m[1], m[2]
        s = r"\ \mu\text{" + s[1:] + "}" if s[0] == "μ" else r"\ \Omega" if s == "Ω" else r"\text{ " + s[0] + r"}\Omega" if s.endswith("Ω") else r"\text{ " + s + "}"
        out += s + (f"^{{{p}}}" if p else "")
    return out

def tq(s):
    """Turn ~4.0e-7 m s-1~ into LaTeX for the quantity. Everything else is left alone."""
    def f(m):
        n = m[1].replace("−", "-") + (rf" \times 10^{{{m[2]}}}" if m[2] else "")
        return r"\(" + n + (units(m[3]) if m[3] else "") + r"\)"
    s = _re.sub(r"~([-−]?[\d.]+)(?:e(-?\d+))?(?: ([^~]+))?~", f, s)
    assert "~" not in s, s
    return s

def _std(v, sig, unit):
    e = math.floor(math.log10(abs(_rounded(v, sig))))
    return rf"\({_rounded(v, sig) / 10 ** e:.{sig-1}f} \times 10^{{{e}}}{unit}\)"

def calc(id, q, correct, sig, unit, wrong, solution, diff=2, kind="calc"):
    """Numeric MCQ in the current sub-topic S. `wrong` = three (value, mistake) pairs, each value computed from its
    mistake; options are sorted. If any option needs standard form, all are shown that way."""
    ov = sorted([(correct, None)] + list(wrong), key=lambda t: t[0])
    vals = [v for v, _ in ov]
    num(id, S, tq(q), vals, correct, sig, units(unit), [w for _, w in ov], tq(solution), kind=kind, diff=diff)
    assert len({_rounded(v, sig) for v in vals}) == 4, f"{id}: two options round to the same value: {vals}"
    small = [not (1e-2 <= abs(_rounded(v, sig)) < 1e4) for v in vals if v]
    if any(small) and 0 not in vals:
        std = [_std(v, sig, units(unit)) for v in vals]
        PQ[-1]["options"] = [o if r"10^{0}" in s or r"10^{1}" in s else s for o, s in zip(PQ[-1]["options"], std)]

_slot = [0]
def word(id, q, key, wrong, solution, diff=2, kind="concept", pos=None):
    """Worded MCQ in the current sub-topic S. `wrong` = three (option, mistake) pairs. Without `pos` the key's letter
    is free to move; pos="B" fixes the key there and keeps the wrong options in the order given."""
    if pos is None:
        _slot[0] += 1; k = (_slot[0] * 3 + _slot[0] // 4) % 4
    else:
        k = "ABCD".index(pos)
    o = [tq(x) for x, _ in wrong]; w = [n for _, n in wrong]
    o.insert(k, tq(key)); w.insert(k, None)
    txt(id, S, tq(q), o, "ABCD"[k], w, tq(solution), kind=kind, diff=diff, ordered=pos is not None)

def curve(f, a, b, n=40):
    """Points of y = f(x) for graph()."""
    r = lambda v: float(f"{v:.4g}")
    return [(r(a + (b - a) * i / n), r(f(a + (b - a) * i / n))) for i in range(n + 1)]

# ------------------------------------------------------------------ simple SVG graphs
def graph(segments, xlabel, ylabel, xmax, ymax, xticks, yticks, w=360, h=230, dashed=(), labels=(), points=(), ymin=0, ebars=(), xmin=0):
    """segments: list of polylines [(x,y),...] in data units. Returns inline SVG."""
    L, B, R, T = 52, 40, 16, 14
    pw, ph = w - L - R, h - B - T
    X = lambda x: L + pw * (x - xmin) / (xmax - xmin)
    Y = lambda y: T + ph * (1 - (y - ymin) / (ymax - ymin))
    desc = "; ".join(" → ".join(f"({x:g}, {y:g})" for x, y in seg) for seg in segments)
    if labels:
        desc += ". Labels: " + ", ".join(f"'{t}' at ({x:g}, {y:g})" for x, y, t in labels)
    if points:
        desc += ". Marked points: " + ", ".join(f"({p[0]:g}, {p[1]:g})" + (f" '{p[2]}'" if len(p) > 2 else "") for p in points)
    out = [f'<svg class="fig" viewBox="0 0 {w} {h}" style="max-width:{w}px" role="img" aria-label="{ylabel} against {xlabel}">',
           f'<desc>Graph of {ylabel} (y) against {xlabel} (x), straight lines joining: {desc}</desc>',
           f'<line x1="{L}" y1="{Y(max(ymin, 0)):.1f}" x2="{L+pw}" y2="{Y(max(ymin, 0)):.1f}" class="ax"/>',
           f'<line x1="{L}" y1="{T}" x2="{L}" y2="{T+ph}" class="ax"/>']
    for t in xticks:
        out.append(f'<line x1="{X(t):.1f}" y1="{T+ph}" x2="{X(t):.1f}" y2="{T+ph+4}" class="ax"/>'
                   f'<text x="{X(t):.1f}" y="{T+ph+16}" class="tk" text-anchor="middle">{t:g}</text>')
        out.append(f'<line x1="{X(t):.1f}" y1="{T}" x2="{X(t):.1f}" y2="{T+ph}" class="gr"/>')
    for t in yticks:
        out.append(f'<line x1="{L-4}" y1="{Y(t):.1f}" x2="{L}" y2="{Y(t):.1f}" class="ax"/>'
                   f'<text x="{L-7}" y="{Y(t)+4:.1f}" class="tk" text-anchor="end">{t:g}</text>')
        out.append(f'<line x1="{L}" y1="{Y(t):.1f}" x2="{L+pw}" y2="{Y(t):.1f}" class="gr"/>')
    for k, seg in enumerate(segments):
        pts = " ".join(f"{X(x):.1f},{Y(y):.1f}" for x, y in seg)
        cls = "ln dash" if k in dashed else "ln"
        out.append(f'<polyline points="{pts}" class="{cls}"/>')
    for x, y, t in labels:
        out.append(f'<text x="{X(x):.1f}" y="{Y(y):.1f}" class="lb" text-anchor="middle">{t}</text>')
    for x, y, dy in ebars:
        out.append(f'<path d="M{X(x):.1f},{Y(y-dy):.1f} L{X(x):.1f},{Y(y+dy):.1f} M{X(x)-4:.1f},{Y(y-dy):.1f} L{X(x)+4:.1f},{Y(y-dy):.1f} M{X(x)-4:.1f},{Y(y+dy):.1f} L{X(x)+4:.1f},{Y(y+dy):.1f}" class="pt"/>')
    for x, y in points:
        out.append(f'<path d="M{X(x)-4:.1f},{Y(y)-4:.1f} L{X(x)+4:.1f},{Y(y)+4:.1f} M{X(x)-4:.1f},{Y(y)+4:.1f} L{X(x)+4:.1f},{Y(y)-4:.1f}" class="pt"/>')
    out.append(f'<text x="{L+pw/2:.1f}" y="{h-4}" class="lb" text-anchor="middle">{xlabel}</text>')
    out.append(f'<text x="12" y="{T+ph/2:.1f}" class="lb" text-anchor="middle" transform="rotate(-90 12 {T+ph/2:.1f})">{ylabel}</text>')
    out.append("</svg>")
    return "".join(out)

U = {  # units (LaTeX)
    "N": r"\text{ N}", "m": r"\text{ m}", "s": r"\text{ s}", "J": r"\text{ J}", "W": r"\text{ W}",
    "kW": r"\text{ kW}", "kJ": r"\text{ kJ}", "MJ": r"\text{ MJ}", "Nm": r"\text{ N m}",
    "ms": r"\text{ m s}^{-1}", "ms2": r"\text{ m s}^{-2}", "Ns": r"\text{ N s}", "kg": r"\text{ kg}",
    "Pa": r"\text{ Pa}", "rho": r"\text{ kg m}^{-3}", "Nm1": r"\text{ N m}^{-1}", "cm": r"\text{ cm}",
    "pc": r"\%", "": "",
}

# ================================================================== 3.4.1.1 Scalars and vectors
S = "3.4.1.1"
txt("P34-101", S, "Which pair contains only scalar quantities?",
    ["displacement and speed", "mass and weight", "speed and kinetic energy", "momentum and power"], "C",
    ["displacement is a vector", "weight is a force, so a vector", None, "momentum is a vector"],
    "Speed and kinetic energy have magnitude only. Displacement, weight (a force) and momentum all have direction.",
    kind="recall", diff=1)

R = math.hypot(5, 12); ang = math.degrees(math.atan2(12, 5))
assert abs(R - 13) < 1e-9 and abs(ang - 67.4) < 0.1
txt("P34-102", S, r"Two forces act at a point: \(5.0\text{ N}\) due east and \(12.0\text{ N}\) due north. Which option gives the magnitude of the resultant force and its angle measured from due east?",
    [r"\(7.0\text{ N}\) at \(23^\circ\)", r"\(13\text{ N}\) at \(23^\circ\)", r"\(13\text{ N}\) at \(67^\circ\)", r"\(17\text{ N}\) at \(67^\circ\)"], "C",
    ["subtracted the magnitudes and measured the angle from north", "correct magnitude, but angle measured from north", None, "added the magnitudes as if they were in line"],
    r"Magnitude \(= \sqrt{5.0^2 + 12.0^2} = 13\text{ N}\). Angle from east \(= \tan^{-1}(12/5) = 67^\circ\).")

num("P34-103", S, r"A box of weight \(50\text{ N}\) is held at rest on a smooth slope inclined at \(30^\circ\) to the horizontal by a rope parallel to the slope. What is the component of its weight acting down the slope?",
    [25, 43.3, 50, 57.7], 50 * sin(radians(30)), 2, U["N"],
    [None, "used cos 30° (that's the component perpendicular to the slope)", "took the whole weight", "divided by cos 30°"],
    r"Component along the slope \(= W\sin\theta = 50 \sin 30^\circ = 25\text{ N}\).", diff=1)

num("P34-104", S, r"A body is in equilibrium under three forces. Two of them are \(6.0\text{ N}\) and \(8.0\text{ N}\) and act at right angles to each other. What is the magnitude of the third force?",
    [2.0, 10, 14, 100], math.hypot(6, 8), 2, U["N"],
    ["subtracted the two forces", None, "added the two forces", "added the squares but forgot the square root"],
    r"The third force must balance the resultant of the other two: \(\sqrt{6.0^2 + 8.0^2} = 10\text{ N}\), acting in the opposite direction.")

txt("P34-105", S, r"A walker goes \(3.0\text{ km}\) due north and then \(4.0\text{ km}\) due east, taking \(1.5\text{ hours}\) in total. Which row gives the average speed and the magnitude of the average velocity?",
    [r"speed \(3.3\text{ km h}^{-1}\); velocity \(3.3\text{ km h}^{-1}\)", r"speed \(3.3\text{ km h}^{-1}\); velocity \(4.7\text{ km h}^{-1}\)",
     r"speed \(4.7\text{ km h}^{-1}\); velocity \(3.3\text{ km h}^{-1}\)", r"speed \(4.7\text{ km h}^{-1}\); velocity \(4.7\text{ km h}^{-1}\)"], "C",
    ["used displacement for both", "swapped distance and displacement", None, "used distance for both"],
    r"Speed uses distance: \(7.0/1.5 = 4.7\text{ km h}^{-1}\). Velocity uses displacement: \(\sqrt{3^2+4^2} = 5.0\text{ km}\), so \(5.0/1.5 = 3.3\text{ km h}^{-1}\).")
assert round(7/1.5, 1) == 4.7 and round(5/1.5, 1) == 3.3

T = 2.0 * g / (2 * sin(radians(10)))
num("P34-106", S, r"A lamp of mass \(2.0\text{ kg}\) hangs from the midpoint of a wire. Each half of the wire makes an angle of \(10^\circ\) with the horizontal. What is the tension in the wire?",
    [3.41, 10.0, 19.6, 56.5], T, 3, U["N"],
    ["multiplied the weight by sin 10° instead of dividing", "used cos 10° instead of sin 10°", "assumed the tension equals the lamp's weight", None],
    r"Vertically: \(2T\sin 10^\circ = mg = 19.6\text{ N}\), so \(T = \dfrac{19.6}{2 \times 0.174} = 56.5\text{ N}\). Shallow angles need large tensions.", diff=3)

num("P34-107", S, r"A force of \(20\text{ N}\) acts at \(35^\circ\) above the horizontal. What is its horizontal component?",
    [16.4, 20, 24.4, 34.9], 20 * cos(radians(35)), 3, U["N"],
    [None, "took the whole force", "divided by cos 35°", "divided by sin 35°"],
    r"Horizontal component \(= F\cos\theta = 20\cos 35^\circ = 16.4\text{ N}\).", diff=1)

num("P34-108", S, r"A boat points due north across a river \(60\text{ m}\) wide and moves at \(4.0\text{ m s}^{-1}\) relative to the water. The water flows due east at \(3.0\text{ m s}^{-1}\). How long does the boat take to cross?",
    [8.6, 12, 15, 20], 60 / 4.0, 2, U["s"],
    ["used the sum of the speeds", "used the resultant speed of 5.0 m s⁻¹", None, "used the speed of the current"],
    r"Only the velocity component across the river matters: \(60 / 4.0 = 15\text{ s}\). The current carries the boat \(45\text{ m}\) downstream but doesn't change the crossing time.", diff=2)

# ================================================================== 3.4.1.2 Moments
S = "3.4.1.2"
num("P34-201", S, r"Two forces of \(15\text{ N}\) form a couple. Their lines of action are \(0.40\text{ m}\) apart. What is the moment of the couple?",
    [3.0, 6.0, 12, 37.5], 15 * 0.40, 2, U["Nm"],
    ["used half the separation", None, "multiplied by 2 for the two forces", "divided instead of multiplied"],
    r"Moment of a couple \(=\) one force \(\times\) perpendicular distance between the lines of action \(= 15 \times 0.40 = 6.0\text{ N m}\).", kind="recall", diff=1)

num("P34-202", S, r"A uniform beam \(4.0\text{ m}\) long and of weight \(200\text{ N}\) rests on a pivot \(0.80\text{ m}\) from its left-hand end. What vertical force at the left-hand end holds it horizontal?",
    [133, 200, 300, 500], 200 * (2.0 - 0.80) / 0.80, 3, U["N"],
    ["swapped the two distances", "assumed the force equals the weight", None, "measured the weight's distance from the end (2.0 m) instead of from the pivot"],
    r"The weight acts at the centre, \(1.2\text{ m}\) from the pivot. Moments about the pivot: \(F \times 0.80 = 200 \times 1.2\), so \(F = 300\text{ N}\).")
assert round(200 * 0.80 / 1.2) == 133 and 200 * 2.0 / 0.80 == 500

F = 45 / (0.25 * sin(radians(30)))
num("P34-203", S, r"A nut needs a moment of \(45\text{ N m}\) to loosen it. A force is applied at the end of a spanner, \(0.25\text{ m}\) from the nut, at \(30^\circ\) to the spanner. What force is needed?",
    [90, 180, 208, 360], F, 2, U["N"],
    ["multiplied by sin 30° instead of dividing", "ignored the angle", "used cos 30°", None],
    r"Only the component perpendicular to the spanner turns the nut: \(F\sin 30^\circ \times 0.25 = 45\), so \(F = 360\text{ N}\).", diff=3)

M = 0.20 * (30 - 10) / (50 - 30)
num("P34-204", S, r"A uniform metre rule balances at its \(50\text{ cm}\) mark. A \(0.20\text{ kg}\) mass is placed at the \(10\text{ cm}\) mark, and the rule now balances at the \(30\text{ cm}\) mark. What is the mass of the rule?",
    [0.10, 0.20, 0.40, 0.60], M, 2, U["kg"],
    ["measured the mass's distance from the end of the rule (10 cm)", None, "measured the mass's distance from the 50 cm mark", "used the 30 cm and 10 cm marks as the distances"],
    r"About the \(30\text{ cm}\) pivot: the mass is \(20\text{ cm}\) one side, the rule's centre of mass is \(20\text{ cm}\) the other side. \(0.20 \times 20 = M \times 20\), so \(M = 0.20\text{ kg}\).")

txt("P34-205", S, "A rigid body is in equilibrium. Which of the following must be true?",
    ["The resultant force on it is zero, but the moments need not balance.",
     "The sum of the moments about its centre of mass is zero, but there may be a resultant force.",
     "The resultant force is zero and the sum of the moments about any point is zero.",
     "All the forces on it act through its centre of mass."], "C",
    ["a couple would then make it rotate", "an unbalanced force would accelerate it", None, "forces need not pass through the centre of mass, as long as their moments balance"],
    "Equilibrium needs both conditions: no resultant force (no linear acceleration) and no resultant moment about any point (no angular acceleration).", kind="recall", diff=1)

Rr = (1.0e5 * 10 + 4.0e4 * 5.0) / 20
num("P34-206", S, r"A uniform bridge \(20\text{ m}\) long and of weight \(1.0 \times 10^5\text{ N}\) rests on supports at each end. A lorry of weight \(4.0 \times 10^4\text{ N}\) stands \(5.0\text{ m}\) from the left-hand support. What is the force on the right-hand support?",
    [4.0e4, 6.0e4, 7.0e4, 8.0e4], Rr, 2, U["N"],
    ["ignored the bridge's own weight", None, "split the total weight equally", "this is the force on the left-hand support"],
    r"Moments about the left support: \(R \times 20 = (1.0 \times 10^5)(10) + (4.0 \times 10^4)(5.0)\), so \(R = 6.0 \times 10^4\text{ N}\). The left support takes the rest, \(8.0 \times 10^4\text{ N}\).", diff=3)

txt("P34-207", S, "A tall uniform block stands on a board, and one end of the board is slowly raised. Friction stops the block sliding. The block topples when",
    ["its weight becomes greater than the friction force.",
     "the vertical line through its centre of mass passes outside its base.",
     "the angle of the board exceeds 45°.",
     "the normal contact force becomes greater than its weight."], "B",
    ["sliding, not toppling, depends on friction", None, "the toppling angle depends on the block's shape, not a fixed 45°", "on a slope the normal force is less than the weight"],
    "Once the weight's line of action passes outside the base, it gives a moment about the lower edge that tips the block over.", kind="concept", diff=1)

num("P34-208", S, r"A wheelbarrow carries a load of \(600\text{ N}\) whose weight acts \(0.40\text{ m}\) horizontally from the wheel axle. The handles are \(1.2\text{ m}\) horizontally from the axle. What upward force at the handles just lifts the legs off the ground? (Ignore the weight of the wheelbarrow.)",
    [200, 400, 600, 1800], 600 * 0.40 / 1.2, 2, U["N"],
    [None, "subtracted the moment arms", "assumed the force equals the load", "multiplied instead of divided"],
    r"Moments about the axle: \(F \times 1.2 = 600 \times 0.40\), so \(F = 200\text{ N}\).", diff=1)

# ================================================================== 3.4.1.3 Motion along a straight line
S = "3.4.1.3"
num("P34-301", S, r"A car decelerates uniformly from \(25\text{ m s}^{-1}\) to rest in a distance of \(50\text{ m}\). What is the magnitude of its deceleration?",
    [0.50, 6.25, 12.5, 25], 25 ** 2 / (2 * 50), 3, U["ms2"],
    ["divided speed by distance", None, "left out the factor of 2 in v² = u² + 2as", "used u²/s with the wrong units"],
    r"\(v^2 = u^2 + 2as \Rightarrow 0 = 25^2 + 2a(50) \Rightarrow a = -6.25\text{ m s}^{-2}\).", diff=1)

num("P34-302", S, r"A stone is dropped from rest from a height of \(20\text{ m}\). Ignoring air resistance, how long does it take to reach the ground?",
    [2.02, 4.08, 4.47, 19.8], sqrt(2 * 20 / g), 3, U["s"],
    [None, "used t = 2s/g, forgetting the square root", "forgot to divide by g", "calculated the impact speed √(2gh) instead of the time"],
    r"\(s = \tfrac12 g t^2 \Rightarrow t = \sqrt{2 \times 20 / 9.81} = 2.02\text{ s}\).", diff=1)
assert abs(sqrt(20) - 4.47) < 0.01 and abs(2 * 20 / g - 4.08) < 0.01 and abs(sqrt(2 * g * 20) - 19.8) < 0.05

vt = graph([[(0, 0), (4, 12), (10, 12), (12, 0)]], "time / s", "velocity / m s⁻¹", 13, 15, [0, 2, 4, 6, 8, 10, 12], [0, 3, 6, 9, 12, 15])
dist = 0.5 * 4 * 12 + 6 * 12 + 0.5 * 2 * 12
num("P34-303", S, "The graph shows how the velocity of a cyclist varies with time.<br>" + vt + "<br>What distance does the cyclist travel in the 12 s shown?",
    [72, 108, 120, 144], dist, 3, U["m"],
    ["only counted the constant-speed section", None, "treated the decelerating section as a rectangle", "multiplied the maximum velocity by the total time"],
    r"Distance \(=\) area under the graph \(= \tfrac12(4)(12) + 6(12) + \tfrac12(2)(12) = 24 + 72 + 12 = 108\text{ m}\).", kind="graph", diff=2)

txt("P34-304", S, "The displacement–time graph for an object is a straight line with a negative gradient. Which statement is correct?",
    ["The object is decelerating.", "The object is accelerating in the negative direction.", "The object moves with constant velocity in the negative direction.", "The object is at rest."], "C",
    ["a constant gradient means constant velocity", "a straight s–t line means zero acceleration", None, "at rest would give a horizontal line"],
    "The gradient of a displacement–time graph is velocity. A straight line means a constant gradient, so constant velocity; a negative gradient means it is in the negative direction.", kind="graph", diff=1)

num("P34-305", S, r"A ball is thrown vertically upwards at \(15\text{ m s}^{-1}\). Ignoring air resistance, how long is it before it returns to the point of release?",
    [0.765, 1.53, 3.06, 6.12], 2 * 15 / g, 3, U["s"],
    ["used u/2g", "this is the time to reach the top only", None, "doubled twice: 4u/g"],
    r"Time to the top \(= u/g = 1.53\text{ s}\). The motion is symmetrical, so the total time is \(2u/g = 3.06\text{ s}\).", diff=2)

# Uniform acceleration: 30 m in first 2.0 s, 50 m in next 2.0 s
a = (50 - 30) / 2.0 ** 2
num("P34-306", S, r"A car moving with uniform acceleration travels \(30\text{ m}\) in one \(2.0\text{ s}\) interval and \(50\text{ m}\) in the next \(2.0\text{ s}\) interval. What is its acceleration?",
    [1.25, 2.5, 5.0, 10], a, 3, U["ms2"],
    ["used T = 4.0 s in Δs = aT²", "divided the change in average velocity (10 m s⁻¹) by 4.0 s instead of 2.0 s", None, "took the change in average velocity as the acceleration"],
    r"With \(s = ut + \tfrac12 at^2\): first interval \(2u + 2a = 30\); both intervals \(4u + 8a = 80\). Solving gives \(u = 10\text{ m s}^{-1}\), \(a = 5.0\text{ m s}^{-2}\). (Quick method: successive equal intervals differ by \(aT^2\), so \(20 = a \times 2.0^2\).)", diff=3)
u0 = 15 - a; assert abs(2 * u0 + 2 * a - 30) < 1e-9 and abs(4 * u0 + 8 * a - 80) < 1e-9

hg = graph([[(0, 0), (0.5, 2.4)]], "t² / s²", "h / m", 0.55, 2.8, [0, 0.1, 0.2, 0.3, 0.4, 0.5], [0, 0.4, 0.8, 1.2, 1.6, 2.0, 2.4, 2.8],
           points=[(0.1, 0.50), (0.2, 0.94), (0.3, 1.46), (0.4, 1.90), (0.5, 2.41)])
num("P34-307", S, r"In an experiment to measure \(g\), a ball is dropped from rest from different heights \(h\) and its fall time \(t\) is measured. The graph shows \(h\) against \(t^2\) with a line of best fit.<br>" + hg + "<br>What value of \\(g\\) do these results give?",
    [2.4, 4.8, 9.6, 19.2], 2 * (2.4 / 0.5), 2, U["ms2"],
    ["read h at the last point instead of finding the gradient", "took the gradient to equal g", None, "multiplied the gradient by 4 instead of 2"],
    r"\(h = \tfrac12 g t^2\), so a graph of \(h\) against \(t^2\) has gradient \(g/2\). Gradient \(= 2.4 / 0.50 = 4.8\text{ m s}^{-2}\), so \(g = 9.6\text{ m s}^{-2}\).", kind="practical", diff=2)

at = graph([[(0, 0), (6, 4)]], "time / s", "acceleration / m s⁻²", 7, 5, [0, 1, 2, 3, 4, 5, 6], [0, 1, 2, 3, 4, 5])
num("P34-308", S, r"An object moving in a straight line has velocity \(2.0\text{ m s}^{-1}\) at \(t = 0\). The graph shows how its acceleration then varies with time.<br>" + at + r"<br>What is its velocity at \(t = 6.0\text{ s}\)?",
    [12, 14, 24, 26], 2.0 + 0.5 * 6 * 4, 2, U["ms"],
    ["forgot the initial velocity", None, "used the full rectangle 6 × 4", "used the full rectangle and added the initial velocity"],
    r"The area under an acceleration–time graph is the change in velocity: \(\tfrac12 \times 6.0 \times 4.0 = 12\text{ m s}^{-1}\). Adding the initial \(2.0\text{ m s}^{-1}\) gives \(14\text{ m s}^{-1}\).", kind="graph", diff=2)

# ================================================================== 3.4.1.4 Projectile motion
S = "3.4.1.4"
t = sqrt(2 * 1.25 / g)
num("P34-401", S, r"A ball rolls off a horizontal table \(1.25\text{ m}\) high at \(3.0\text{ m s}^{-1}\). Ignoring air resistance, how far from the foot of the table does it land?",
    [0.76, 1.51, 3.0, 3.75], 3.0 * t, 3, U["m"],
    ["used half the fall time", None, "assumed a fall time of 1 s", "multiplied speed by height"],
    r"Fall time: \(1.25 = \tfrac12 (9.81) t^2 \Rightarrow t = 0.505\text{ s}\). Horizontal distance \(= 3.0 \times 0.505 = 1.51\text{ m}\).", diff=2)

uy = 20 * sin(radians(30)); H = uy ** 2 / (2 * g)
num("P34-402", S, r"A ball is kicked from level ground at \(20\text{ m s}^{-1}\) at \(30^\circ\) above the horizontal. Ignoring air resistance, what is its maximum height?",
    [5.10, 10.2, 15.3, 20.4], H, 3, U["m"],
    [None, "left out the factor of 2", "used cos 30° for the vertical component", "used the full speed u²/2g"],
    r"Vertical component \(= 20 \sin 30^\circ = 10\text{ m s}^{-1}\). \(H = \dfrac{10^2}{2 \times 9.81} = 5.10\text{ m}\).", diff=2)

Rng = 20 * cos(radians(30)) * 2 * uy / g
num("P34-403", S, r"A ball is kicked from level ground at \(20\text{ m s}^{-1}\) at \(30^\circ\) above the horizontal. Air resistance is negligible. What is the horizontal range?",
    [17.7, 20.4, 35.3, 40.8], Rng, 3, U["m"],
    ["used only the time to the top", "used the vertical component for the horizontal motion", None, "used the full speed 20 m s⁻¹ horizontally"],
    r"Time of flight \(= 2 \times 10 / 9.81 = 2.04\text{ s}\). Horizontal component \(= 20\cos 30^\circ = 17.3\text{ m s}^{-1}\). Range \(= 17.3 \times 2.04 = 35.3\text{ m}\).", diff=3)
assert abs(20 * 2 * uy / g - 40.8) < 0.05 and abs(Rng / 2 - 17.7) < 0.05

txt("P34-404", S, "A projectile moves with negligible air resistance. Which row describes it at the highest point of its path?",
    ["velocity zero; acceleration zero", "velocity horizontal; acceleration \\(g\\) downwards", "velocity zero; acceleration \\(g\\) downwards", "velocity horizontal; acceleration zero"], "B",
    ["the horizontal velocity never changes, and gravity still acts", None, "only the vertical component is zero", "gravity acts throughout the flight"],
    "At the top the vertical component of velocity is zero, but the horizontal component is unchanged, so the velocity is horizontal. Gravity still acts, so the acceleration is \\(g\\) downwards.", kind="concept", diff=1)

txt("P34-405", S, "A ball is projected at an angle above the horizontal, and air resistance is NOT negligible. Which statement about its motion is correct?",
    ["Its horizontal velocity stays constant.", "Its path is steeper on the way down than on the way up.", "It reaches the same maximum height as it would with no air resistance.", "It takes longer to rise than to fall."], "B",
    ["drag acts against the horizontal motion too", None, "drag also acts on the way up, so it doesn't rise as high", "drag helps gravity on the way up, so the rise is quicker"],
    "Drag keeps reducing the horizontal velocity, so later in the flight the ball moves less far horizontally for each metre it falls: the descent is steeper and the path is not symmetrical.", kind="concept", diff=3)

txt("P34-406", S, "A skydiver falls at terminal velocity and then opens her parachute. Which is correct immediately after the parachute opens?",
    ["She accelerates downwards because her weight is now greater than the drag.", "There is a resultant upward force, so she decelerates.", "Drag equals her weight, so her speed stays the same.", "She moves upwards because the drag is greater than her weight."], "B",
    ["drag increases when the parachute opens", None, "this is true only before opening, and again later at the new terminal velocity", "a resultant upward force reduces her downward speed; it doesn't reverse her motion"],
    "Opening the parachute greatly increases the drag at the same speed. Drag exceeds weight, so the resultant force is upwards and she slows down until drag falls back to equal her weight at a lower terminal velocity.", kind="concept", diff=2)

txt("P34-407", S, "From the top of a cliff, ball X is dropped from rest at the same moment as ball Y is thrown horizontally. Air resistance is negligible. Which is correct?",
    ["X lands first.", "They land at the same time.", "Y lands first.", "Which lands first depends on how fast Y is thrown."], "B",
    ["Y's horizontal speed doesn't slow its fall", None, "horizontal speed doesn't speed up the fall", "the vertical and horizontal motions are independent"],
    "Both start with zero vertical velocity and have the same vertical acceleration \\(g\\), so they fall the same height in the same time. Horizontal motion doesn't affect vertical motion.", kind="concept", diff=1)

t = sqrt(2 * 45 / g)
num("P34-408", S, r"A stone is thrown horizontally from a cliff \(45\text{ m}\) high and lands \(60\text{ m}\) from the foot of the cliff. Ignoring air resistance, what was its launch speed?",
    [9.9, 19.8, 29.7, 39.6], 60 / t, 3, U["ms"],
    ["used twice the fall time", None, "used two-thirds of the fall time", "used half the fall time"],
    r"Fall time: \(45 = \tfrac12 (9.81) t^2 \Rightarrow t = 3.03\text{ s}\). Launch speed \(= 60 / 3.03 = 19.8\text{ m s}^{-1}\).", diff=2)

# ================================================================== 3.4.1.5 Newton's laws of motion
S = "3.4.1.5"
txt("P34-501", S, "A car's tyres push backwards on the road. Which force forms a Newton's third law pair with this force?",
    ["the air resistance on the car", "the gravitational pull of the Earth on the car", "the push of the road forwards on the tyres", "the driving force of the engine on the wheels"], "C",
    ["air resistance acts on a different pair of bodies", "a different type of force, between different bodies", None, "this is internal to the car"],
    "A third-law pair acts on two different bodies, is the same type of force, and is equal and opposite: tyres push road backwards, so road pushes tyres forwards. That forward push is what drives the car.", kind="concept", diff=1)

num("P34-502", S, r"A person of mass \(60\text{ kg}\) stands on scales, calibrated in newtons, in a lift that is moving upwards and slowing down at \(1.5\text{ m s}^{-2}\). What do the scales read?",
    [90, 499, 589, 679], 60 * (g - 1.5), 3, U["N"],
    ["used ma only", None, "used mg, as if the lift were not accelerating", "added the acceleration to g, as if it were speeding up"],
    r"Moving up but slowing means the acceleration is downwards. \(mg - R = ma \Rightarrow R = 60(9.81 - 1.5) = 499\text{ N}\).", diff=3)

num("P34-503", S, r"Blocks of mass \(3.0\text{ kg}\) and \(2.0\text{ kg}\) sit side by side on a smooth horizontal surface. A horizontal force of \(15\text{ N}\) pushes the \(3.0\text{ kg}\) block, which pushes the \(2.0\text{ kg}\) block. What is the force between the blocks?",
    [6.0, 9.0, 10, 15], 2.0 * 15 / 5.0, 2, U["N"],
    [None, "this is the resultant force on the 3.0 kg block", "shared the force in the ratio 2 : 3 instead of 2 : 5", "assumed the whole force passes through"],
    r"Acceleration of both \(= 15/5.0 = 3.0\text{ m s}^{-2}\). The \(2.0\text{ kg}\) block needs \(2.0 \times 3.0 = 6.0\text{ N}\).", diff=2)

num("P34-504", S, r"Masses of \(3.0\text{ kg}\) and \(1.0\text{ kg}\) hang on either side of a light string over a frictionless pulley and are released. What is the magnitude of their acceleration?",
    [2.45, 4.91, 6.54, 9.81], (3.0 - 1.0) * g / 4.0, 3, U["ms2"],
    ["divided by 8 kg", None, "divided the resultant force by 3.0 kg only", "assumed free fall"],
    r"Resultant force \(= (3.0 - 1.0)g = 19.6\text{ N}\), acting on the total mass \(4.0\text{ kg}\): \(a = 19.6/4.0 = 4.91\text{ m s}^{-2}\).", diff=2)

num("P34-505", S, r"A block slides down a smooth (frictionless) slope inclined at \(20^\circ\) to the horizontal. What is its acceleration?",
    [3.36, 3.57, 9.22, 9.81], g * sin(radians(20)), 3, U["ms2"],
    [None, "used tan 20°", "used cos 20°", "used g, ignoring the slope"],
    r"Component of weight along the slope \(= mg\sin 20^\circ\), so \(a = 9.81 \sin 20^\circ = 3.36\text{ m s}^{-2}\). The mass cancels.", diff=1)
assert abs(g * tan(radians(20)) - 3.57) < 0.01

txt("P34-506", S, "A box slides across a floor at constant velocity while being pushed. Which statement is correct?",
    ["The push is greater than the friction, or the box would stop.", "No forces act on the box.", "The resultant force on the box is zero.", "The friction on the box is decreasing."], "C",
    ["a resultant force would make it accelerate", "weight, normal force, push and friction all act", None, "constant velocity means the forces stay balanced"],
    "Newton's first law: constant velocity means zero acceleration, so the resultant force is zero. The push exactly balances the friction.", kind="concept", diff=1)

Fd = 1200 * (27 / 9.0) + 600
num("P34-507", S, r"A car of mass \(1200\text{ kg}\) accelerates uniformly from rest to \(27\text{ m s}^{-1}\) in \(9.0\text{ s}\) against a constant resistive force of \(600\text{ N}\). What is the driving force?",
    [3000, 3600, 4200, 4800], Fd, 2, U["N"],
    ["subtracted the resistive force", "forgot the resistive force", None, "added the resistive force twice"],
    r"\(a = 27/9.0 = 3.0\text{ m s}^{-2}\). \(F - 600 = 1200 \times 3.0\), so \(F = 4200\text{ N}\).", diff=2)

num("P34-508", S, r"A ball falls through air. The drag on it is proportional to the square of its speed. What is its acceleration when its speed is half its terminal speed?",
    [2.45, 4.91, 7.36, 9.81], g * (1 - 0.25), 3, U["ms2"],
    ["swapped drag and resultant force", "assumed drag ∝ speed (so drag is half the weight)", None, "ignored drag"],
    r"At terminal speed drag \(= mg\). At half that speed drag is \(\left(\tfrac12\right)^2 mg = \tfrac14 mg\). Resultant \(= \tfrac34 mg\), so \(a = \tfrac34 g = 7.36\text{ m s}^{-2}\).", diff=3)

# ================================================================== 3.4.1.6 Momentum
S = "3.4.1.6"
Ft = graph([[(0, 0), (25, 400), (50, 0)]], "time / ms", "force / N", 55, 450, [0, 10, 20, 30, 40, 50], [0, 100, 200, 300, 400])
v = 0.5 * 0.050 * 400 / 0.50
num("P34-601", S, r"A ball of mass \(0.50\text{ kg}\), initially at rest, is struck. The graph shows how the force on it varies with time.<br>" + Ft + "<br>What is the speed of the ball immediately afterwards?",
    [5.0, 10, 20, 40], v, 2, U["ms"],
    ["multiplied the impulse by the mass instead of dividing", "this is the impulse in N s, not the speed", None, "used the full rectangle 400 N × 50 ms"],
    r"Impulse \(=\) area \(= \tfrac12 \times 0.050 \times 400 = 10\text{ N s} = \Delta p\). Speed \(= 10 / 0.50 = 20\text{ m s}^{-1}\).", kind="graph", diff=2)

txt("P34-602", S, r"An object of mass \(2.0\text{ kg}\) at rest explodes into two pieces. A \(0.50\text{ kg}\) piece moves off at \(12\text{ m s}^{-1}\). What is the velocity of the other piece?",
    [r"\(3.0\text{ m s}^{-1}\) in the opposite direction", r"\(4.0\text{ m s}^{-1}\) in the same direction", r"\(4.0\text{ m s}^{-1}\) in the opposite direction", r"\(12\text{ m s}^{-1}\) in the opposite direction"], "C",
    ["divided by the total mass 2.0 kg", "momentum must stay zero, so the pieces move apart", None, "assumed equal speeds"],
    r"Total momentum stays zero: \(0.50 \times 12 = 1.5 \times v\), so \(v = 4.0\text{ m s}^{-1}\), in the opposite direction.", diff=1)

v1 = (2.0 * 6.0 - 2.0 * 2.0) / 1.0
KEb = 0.5 * 2 * 36; KEa = 0.5 * 2 * 4 + 0.5 * 1 * v1 ** 2
assert v1 == 8.0 and abs(KEb - KEa) < 1e-9
txt("P34-603", S, r"A \(2.0\text{ kg}\) trolley moving at \(6.0\text{ m s}^{-1}\) collides with a stationary \(1.0\text{ kg}\) trolley. Afterwards the \(2.0\text{ kg}\) trolley moves at \(2.0\text{ m s}^{-1}\) in its original direction. Which row is correct?",
    [r"\(1.0\text{ kg}\) trolley moves at \(4.0\text{ m s}^{-1}\); inelastic collision", r"\(1.0\text{ kg}\) trolley moves at \(4.0\text{ m s}^{-1}\); elastic collision",
     r"\(1.0\text{ kg}\) trolley moves at \(8.0\text{ m s}^{-1}\); inelastic collision", r"\(1.0\text{ kg}\) trolley moves at \(8.0\text{ m s}^{-1}\); elastic collision"], "D",
    ["subtracted velocities instead of momenta", "subtracted velocities, and didn't check kinetic energy", "correct speed, but kinetic energy is conserved", None],
    r"Momentum: \(2.0 \times 6.0 = 2.0 \times 2.0 + 1.0 \times v\), so \(v = 8.0\text{ m s}^{-1}\). KE before \(= 36\text{ J}\); after \(= 4 + 32 = 36\text{ J}\). KE is conserved, so the collision is elastic.", diff=3)

num("P34-604", S, r"Water from a hose hits a wall at right angles at \(20\text{ m s}^{-1}\), at a rate of \(0.50\text{ kg s}^{-1}\), and stops without rebounding. What force does the water exert on the wall?",
    [2.5, 10, 20, 40], 0.50 * 20, 2, U["N"],
    ["used half the speed", None, "used the speed alone", "assumed the water rebounds"],
    r"Force \(=\) rate of change of momentum \(= (\Delta m/\Delta t) \times \Delta v = 0.50 \times 20 = 10\text{ N}\).", diff=2)

txt("P34-605", S, "Why do crumple zones in a car reduce injuries in a collision?",
    ["They reduce the passengers' change in momentum, so the force is smaller.", "They increase the collision time, so the force for the same change in momentum is smaller.", "They make the collision elastic, so no kinetic energy is lost.", "They reduce the kinetic energy of the car before impact, so the force is smaller."], "B",
    ["the car still goes from its speed to rest", None, "crumpling absorbs energy, so the collision is very inelastic", "nothing happens before the impact"],
    r"\(F = \Delta p / \Delta t\). The change in momentum is fixed by the speed and mass; crumpling increases \(\Delta t\), so the average force is smaller.", kind="concept", diff=1)

num("P34-606", S, r"A \(0.15\text{ kg}\) ball hits a wall at \(8.0\text{ m s}^{-1}\) and rebounds along the same line at \(6.0\text{ m s}^{-1}\). It is in contact with the wall for \(0.020\text{ s}\). What is the average force on the ball?",
    [15, 45, 60, 105], 0.15 * (8.0 + 6.0) / 0.020, 3, U["N"],
    ["used the difference in speeds, ignoring the reversal", "used the rebound speed only", "used the arrival speed only", None],
    r"Taking towards the wall as positive, \(\Delta p = 0.15(-6.0) - 0.15(8.0) = -2.1\text{ N s}\). \(F = 2.1 / 0.020 = 105\text{ N}\). A rebound adds to the change in momentum.", diff=2)
assert abs(0.15 * 6 / 0.02 - 45) < 1e-9

txt("P34-607", S, "Which is a correct unit for impulse?",
    [r"\(\text{kg m s}^{-2}\)", r"\(\text{kg m s}^{-1}\)", r"\(\text{N s}^{-1}\)", r"\(\text{J s}^{-1}\)"], "B",
    ["this is the unit of force", None, "this would be force divided by time", "this is the watt, a unit of power"],
    r"Impulse \(= F\Delta t\), unit \(\text{N s} = \text{kg m s}^{-2} \times \text{s} = \text{kg m s}^{-1}\), the same as momentum.", kind="recall", diff=1)

num("P34-608", S, r"A rifle of mass \(3.5\text{ kg}\) fires a \(10\text{ g}\) bullet at \(700\text{ m s}^{-1}\). What is the recoil speed of the rifle?",
    [2.0, 20, 37, 2000], 0.010 * 700 / 3.5, 2, U["ms"],
    [None, "used 100 g", "assumed the rifle gets the same kinetic energy as the bullet", "forgot to convert grams to kilograms"],
    r"Momentum is conserved from zero: \(3.5\,v = 0.010 \times 700 = 7.0\), so \(v = 2.0\text{ m s}^{-1}\).", diff=1)

# ================================================================== 3.4.1.7 Work, energy and power
S = "3.4.1.7"
num("P34-701", S, r"A sledge is pulled \(40\text{ m}\) along level ground by a rope at \(30^\circ\) above the horizontal. The tension in the rope is \(50\text{ N}\). How much work does the tension do?",
    [1000, 1732, 2000, 2309], 50 * 40 * cos(radians(30)), 3, U["J"],
    ["used sin 30°", None, "ignored the angle", "divided by cos 30°"],
    r"\(W = Fs\cos\theta = 50 \times 40 \times \cos 30^\circ = 1730\text{ J}\).", diff=1)

num("P34-702", S, r"A car travels at a constant \(25\text{ m s}^{-1}\) against a total resistive force of \(800\text{ N}\). What useful power does the engine deliver?",
    [32, 2000, 3200, 20000], 800 * 25, 2, U["W"],
    ["divided force by speed", "power-of-ten slip", "used a speed of 4 m s⁻¹", None],
    r"At constant speed the driving force equals the resistive force, \(800\text{ N}\). \(P = Fv = 800 \times 25 = 2.0 \times 10^4\text{ W}\).", diff=1)

Fx = graph([[(0, 0), (0.25, 60), (0.40, 60)]], "extension / m", "force / N", 0.45, 70, [0, 0.1, 0.2, 0.3, 0.4], [0, 20, 40, 60])
num("P34-703", S, "The graph shows how the force needed to stretch a sample of material varies with its extension.<br>" + Fx + r"<br>How much work is done in stretching it by \(0.40\text{ m}\)?",
    [7.5, 9.0, 12, 16.5], 0.5 * 0.25 * 60 + 0.15 * 60, 3, U["J"],
    ["only counted the sloping section", "only counted the flat section", "treated the whole graph as one triangle", None],
    r"Work done \(=\) area under the graph \(= \tfrac12(0.25)(60) + (0.15)(60) = 7.5 + 9.0 = 16.5\text{ J}\).", kind="graph", diff=2)

useful = 40 * g * 0.90
num("P34-704", S, r"An electric motor takes \(500\text{ W}\) from the supply while lifting a \(40\text{ kg}\) load vertically at a steady \(0.90\text{ m s}^{-1}\). What is its efficiency?",
    [0.071, 0.29, 0.71, 0.78], useful / 500, 2, "",
    ["power-of-ten slip (used 5000 W)", "this is the fraction wasted", None, "ignored the speed (used mg ÷ input power)"],
    r"Useful power \(= mgv = 40 \times 9.81 \times 0.90 = 353\text{ W}\). Efficiency \(= 353 / 500 = 0.71\) (71%).", kind="practical", diff=2)

txt("P34-705", S, "What are the SI base units of power?",
    [r"\(\text{kg m s}^{-2}\)", r"\(\text{kg m}^2\text{ s}^{-2}\)", r"\(\text{kg m}^2\text{ s}^{-3}\)", r"\(\text{kg m s}^{-3}\)"], "C",
    ["these are the base units of force", "these are the base units of energy", None, "missed a factor of metres from work = force × distance"],
    r"\(P = W/t\); \(W = Fs\) has units \(\text{kg m s}^{-2} \times \text{m} = \text{kg m}^2\text{ s}^{-2}\); dividing by seconds gives \(\text{kg m}^2\text{ s}^{-3}\).", kind="recall", diff=2)

num("P34-706", S, r"A crane lifts a \(500\text{ kg}\) load vertically through \(12\text{ m}\) at constant speed in \(30\text{ s}\). What is the useful output power of the crane?",
    [65.4, 200, 981, 1962], 500 * g * 12 / 30, 3, U["W"],
    ["divided by the time twice", "forgot g", "used half the height", None],
    r"\(P = mgh/t = 500 \times 9.81 \times 12 / 30 = 1960\text{ W}\).", diff=1)

txt("P34-707", S, "In which case does the named force do NO work on the object?",
    ["friction on a box sliding across a floor", "the normal contact force on a box sliding across a horizontal floor", "gravity on an apple falling from a tree", "the upward push of a lift floor on a passenger as the lift rises"], "B",
    ["friction acts against the motion, so does negative work", None, "gravity acts along the motion", "the push has a component along the motion"],
    r"Work \(= Fs\cos\theta\). The normal contact force is vertical while the box moves horizontally, so \(\theta = 90^\circ\), \(\cos 90^\circ = 0\) and it does no work.", kind="concept", diff=2)

num("P34-708", S, r"A car's engine can deliver a maximum useful power of \(60\text{ kW}\). On a level road its maximum speed is \(40\text{ m s}^{-1}\). What is the resistive force at this speed?",
    [150, 1500, 2400, 15000], 60e3 / 40, 2, U["N"],
    ["power-of-ten slip", None, "multiplied power (in kW) by speed", "power-of-ten slip the other way"],
    r"At maximum speed there is no acceleration, so the driving force equals the resistive force. \(F = P/v = 60\,000 / 40 = 1500\text{ N}\).", diff=2)

# ================================================================== 3.4.1.8 Conservation of energy
S = "3.4.1.8"
num("P34-801", S, r"A pendulum bob is released from rest \(0.20\text{ m}\) above its lowest point. Ignoring air resistance, what is its speed at the lowest point?",
    [1.98, 3.92, 4.00, 19.8], sqrt(2 * g * 0.20), 3, U["ms"],
    [None, "forgot to take the square root (2gh)", "used v = 20h", "used 0.20 m as 20 m"],
    r"\(\tfrac12 mv^2 = mgh\), so \(v = \sqrt{2gh} = \sqrt{2 \times 9.81 \times 0.20} = 1.98\text{ m s}^{-1}\).", diff=1)
assert abs(sqrt(2 * g * 20) - 19.8) < 0.05 and abs(2 * g * 0.2 - 3.92) < 0.01

KE = 0.5 * 500 * 5.0 ** 2 + 500 * g * 20 - 20e3
v = sqrt(2 * KE / 500)
num("P34-802", S, r"A roller-coaster car of mass \(500\text{ kg}\) passes over the top of a hill \(30\text{ m}\) high at \(5.0\text{ m s}^{-1}\). It then descends to a point \(10\text{ m}\) high. Friction and air resistance do \(20\text{ kJ}\) of work against it on the way. What is its speed at the lower point?",
    [17.7, 18.4, 20.4, 24.8], v, 3, U["ms"],
    ["ignored the initial kinetic energy", None, "ignored the 20 kJ lost to friction", "used the full 30 m drop and no friction"],
    r"Energy at the bottom \(= \tfrac12(500)(5.0)^2 + 500(9.81)(20) - 20\,000 = 6250 + 98\,100 - 20\,000 = 84\,350\text{ J}\). \(v = \sqrt{2 \times 84\,350 / 500} = 18.4\text{ m s}^{-1}\).", diff=3)
assert abs(sqrt(2 * (500 * g * 20 - 20e3) / 500) - 17.7) < 0.05
assert abs(sqrt(2 * (0.5 * 500 * 25 + 500 * g * 20) / 500) - 20.4) < 0.05
assert abs(sqrt(2 * (0.5 * 500 * 25 + 500 * g * 30) / 500) - 24.8) < 0.05

num("P34-803", S, r"A ball is dropped from \(2.0\text{ m}\) and bounces back up to \(1.5\text{ m}\). Air resistance is negligible. What percentage of the kinetic energy of the ball just before impact is dissipated during the bounce?",
    [25, 33, 50, 75], 100 * (2.0 - 1.5) / 2.0, 2, U["pc"],
    [None, "divided by the rebound height instead of the drop height", "doubled it", "this is the percentage kept"],
    r"Kinetic energy just before impact \(= mg(2.0)\); just after the bounce it is \(mg(1.5)\), since it rises to \(1.5\text{ m}\). The fraction dissipated is \(0.5/2.0 = 25\%\).", diff=1)

num("P34-804", S, r"A cyclist stops pedalling at the bottom of a hill while travelling at \(12\text{ m s}^{-1}\). Ignoring friction and air resistance, what is the greatest vertical height the bicycle could freewheel up?",
    [0.61, 1.22, 7.34, 14.7], 12 ** 2 / (2 * g), 3, U["m"],
    ["used v/2g", "used v/g", None, "left out the factor of 2"],
    r"\(mgh = \tfrac12 mv^2 \Rightarrow h = v^2/2g = 144 / 19.62 = 7.34\text{ m}\).", diff=1)

txt("P34-805", S, "A box slides down a rough slope at constant speed. Which statement is correct?",
    ["Its kinetic energy increases as it loses gravitational potential energy.", "The gravitational potential energy it loses equals the work done against friction.", "No work is done on the box, because its speed is constant.", "Its total energy is conserved, so friction does no work."], "B",
    ["constant speed means constant kinetic energy", None, "gravity and friction each do work; their total is zero", "friction transfers energy to the thermal store of the box and slope"],
    "Constant speed means the kinetic energy doesn't change, so all the gravitational potential energy lost goes into doing work against friction, heating the box and slope.", kind="concept", diff=2)

txt("P34-806", S, "What is a reasonable estimate of the kinetic energy of a sprinter running at top speed?",
    [r"\(10^1\text{ J}\)", r"\(10^3\text{ J}\)", r"\(10^5\text{ J}\)", r"\(10^7\text{ J}\)"], "B",
    ["far too small: a few kg at a few m s⁻¹", None, "would need a car at motorway speed", "would need a lorry or train"],
    r"Mass about \(70\text{ kg}\), top speed about \(10\text{ m s}^{-1}\): \(\tfrac12 \times 70 \times 10^2 \approx 3.5 \times 10^3\text{ J}\), nearest \(10^3\text{ J}\).", kind="estimate", diff=2)
assert 1e3 / 10 < 0.5 * 70 * 100 < 1e3 * 10

E = 70 * g * 3000 / 0.25
num("P34-807", S, r"A \(70\text{ kg}\) climber ascends a mountain, gaining \(3000\text{ m}\) in height. Her body converts food energy into gravitational potential energy with an efficiency of 25%. Roughly how much food energy does she use for the climb itself?",
    [0.52e6, 2.1e6, 8.2e6, 82e6], E, 2, U["J"],
    ["multiplied by 0.25 instead of dividing", "this is the gain in potential energy only", None, "power-of-ten slip"],
    r"\(\Delta E_p = mgh = 70 \times 9.81 \times 3000 = 2.06\text{ MJ}\). At 25% efficiency she needs \(2.06 / 0.25 = 8.2\text{ MJ}\).", diff=2)
assert abs(70 * g * 3000 * 0.25 / 1e6 - 0.52) < 0.01

lost = 0.80 * g * 0.50 - 0.5 * 0.80 * 2.8 ** 2
num("P34-808", S, r"A \(0.80\text{ kg}\) trolley is released from rest at the top of a ramp \(0.50\text{ m}\) high and reaches the bottom at \(2.8\text{ m s}^{-1}\). How much energy was transferred by friction and air resistance?",
    [0.79, 3.14, 3.92, 7.06], lost, 2, U["J"],
    [None, "this is the kinetic energy at the bottom", "this is the potential energy lost", "added the two energies"],
    r"Loss of \(E_p = 0.80 \times 9.81 \times 0.50 = 3.92\text{ J}\). Gain of \(E_k = \tfrac12 \times 0.80 \times 2.8^2 = 3.14\text{ J}\). Difference \(= 0.79\text{ J}\).", kind="practical", diff=2)

# ================================================================== 3.4.2.1 Bulk properties of solids
S = "3.4.2.1"
V = pi * 0.020 ** 2 * 0.064; rho = 0.68 / V
num("P34-901", S, r"A brass cylinder has mass \(0.68\text{ kg}\), radius \(2.0\text{ cm}\) and height \(6.4\text{ cm}\). What is the density of brass?",
    [0.85, 8.5, 2.1e3, 8.5e3], rho, 2, U["rho"],
    ["left the radius in cm", "gave the value in g cm⁻³ but with the unit kg m⁻³", "used the diameter (4.0 cm) as the radius", None],
    r"\(V = \pi r^2 h = \pi (0.020)^2(0.064) = 8.0 \times 10^{-5}\text{ m}^3\). \(\rho = m/V = 0.68 / 8.0 \times 10^{-5} = 8.5 \times 10^3\text{ kg m}^{-3}\).", diff=2)
assert abs(0.68 / (pi * 0.04 ** 2 * 0.064) / 2.1e3 - 1) < 0.02 
assert abs(0.68 / (pi * 2.0 ** 2 * 0.064) - 0.85) < 0.01

num("P34-902", S, r"A spring extends by \(4.0\text{ cm}\) when a \(6.0\text{ N}\) load hangs from it. Two of these springs are joined end to end (in series) and the same \(6.0\text{ N}\) load is hung from them. What is the total extension?",
    [2.0, 4.0, 8.0, 16], 2 * 4.0, 2, U["cm"],
    ["this is the extension for two springs side by side (in parallel)", "assumed the pair behaves like one spring", None, "doubled twice"],
    r"Each spring carries the full \(6.0\text{ N}\), so each extends \(4.0\text{ cm}\): \(8.0\text{ cm}\) in total. The combined stiffness is halved.", diff=2)

num("P34-903", S, r"A spring of stiffness \(200\text{ N m}^{-1}\) is stretched by \(0.15\text{ m}\) within its limit of proportionality. How much elastic strain energy does it store?",
    [2.25, 4.5, 15, 30], 0.5 * 200 * 0.15 ** 2, 3, U["J"],
    [None, "left out the ½", "used ½kx without squaring", "used kx (that's the force)"],
    r"\(E = \tfrac12 F\Delta L = \tfrac12 k \Delta L^2 = \tfrac12 \times 200 \times 0.15^2 = 2.25\text{ J}\).", diff=1)

loop = graph([[(x / 40, 6 * (x / 40) ** 0.6 + 2 * (x / 40) ** 3) for x in range(0, 41)], [(x / 40, 8 * (x / 40) ** 2.4) for x in range(40, -1, -1)]], "extension", "force", 1.15, 9, [], [],
             labels=[(0.36, 6.0, "loading ↗"), (0.86, 1.7, "↙ unloading")])
txt("P34-904", S, "A rubber band is stretched and then gradually unloaded. The graph shows force against extension for loading and unloading.<br>" + loop + "<br>What does the area between the two curves represent?",
    ["the elastic strain energy stored when fully stretched", "the work done on the band during loading", "the energy dissipated as internal energy (heat) in one loading–unloading cycle", "the energy returned by the band when it is unloaded"], "C",
    ["that's the area under the loading curve up to that point", "that's the whole area under the loading curve", None, "that's the area under the unloading curve"],
    r"Area under loading \(=\) work done on the band; area under unloading \(=\) work done by the band. The difference is the energy that heats the band (hysteresis).", kind="graph", diff=3)

txt("P34-905", S, "A wire is loaded beyond its elastic limit and the load is then removed. Which statement is correct?",
    ["It returns to its original length, because it still obeys Hooke's law.", "It has a permanent extension.", "It breaks as soon as the elastic limit is passed.", "It now has a smaller stiffness, but it returns to its original length."], "B",
    ["beyond the elastic limit deformation is plastic", None, "it deforms plastically before breaking", "plastic deformation is permanent; it doesn't spring back"],
    "Beyond the elastic limit, the deformation is partly plastic, so the wire doesn't return to its original length: it has a permanent extension.", kind="recall", diff=1)

txt("P34-906", S, "Which material normally shows a large plastic deformation before it fractures?",
    ["glass", "cast iron", "copper", "a ceramic tile"], "C",
    ["glass is brittle", "cast iron is brittle", None, "ceramics are brittle"],
    "Copper is ductile: it can be drawn into wires and deforms plastically a lot before breaking. Glass, cast iron and ceramics are brittle and fracture with little plastic deformation.", kind="recall", diff=1)

v = sqrt(2 * 0.5 * 400 * 0.050 ** 2 / 0.020)
num("P34-907", S, r"A spring of stiffness \(400\text{ N m}^{-1}\) is compressed by \(5.0\text{ cm}\) and used to launch a \(20\text{ g}\) ball horizontally along a smooth surface. What is the launch speed? (Assume all the elastic strain energy is transferred to kinetic energy of the ball.)",
    [7.1, 10, 50, 707], v, 2, U["ms"],
    [None, "left out the ½ in the spring energy", "forgot the square root", "left the compression in cm"],
    r"\(E = \tfrac12 k x^2 = \tfrac12 (400)(0.050)^2 = 0.50\text{ J}\). \(\tfrac12 (0.020) v^2 = 0.50 \Rightarrow v = 7.1\text{ m s}^{-1}\).", diff=2)
assert abs(sqrt(2 * 400 * 0.05 ** 2 / 0.02) - 10) < 0.01

fe = graph([[(0, 0), (2.0, 8.0)]], "extension / cm", "force / N", 2.5, 10, [0, 0.5, 1.0, 1.5, 2.0], [0, 2, 4, 6, 8, 10])
num("P34-908", S, "The graph shows how the force on a spring varies with its extension, up to its limit of proportionality.<br>" + fe + "<br>How much elastic strain energy is stored at an extension of 2.0 cm?",
    [0.08, 0.16, 8.0, 16], 0.5 * 8.0 * 0.020, 2, U["J"],
    [None, "used the full rectangle", "forgot to convert cm to m", "forgot the ½ and the unit conversion"],
    r"Energy \(=\) area under the graph \(= \tfrac12 \times 8.0 \times 0.020 = 0.080\text{ J}\). Remember \(2.0\text{ cm} = 0.020\text{ m}\).", kind="graph", diff=1)

# ================================================================== 3.4.2.2 The Young modulus
S = "3.4.2.2"
A = pi * (0.25e-3) ** 2
E = (50 / A) / (2.4e-3 / 2.0)
num("P34-1001", S, r"A wire \(2.0\text{ m}\) long with a diameter of \(0.50\text{ mm}\) extends by \(2.4\text{ mm}\) under a load of \(50\text{ N}\). What is the Young modulus of the material?",
    [5.3e10, 2.1e11, 8.5e11, 2.1e14], E, 2, U["Pa"],
    ["used the diameter as the radius", None, "used a quarter of the diameter as the radius", "converted the extension wrongly (mm as μm)"],
    r"\(A = \pi (0.25 \times 10^{-3})^2 = 1.96 \times 10^{-7}\text{ m}^2\). Stress \(= 50 / A = 2.55 \times 10^8\text{ Pa}\). Strain \(= 2.4 \times 10^{-3} / 2.0 = 1.2 \times 10^{-3}\). \(E = 2.1 \times 10^{11}\text{ Pa}\).", diff=2)
assert abs((50 / (pi * 0.5e-3 ** 2)) / 1.2e-3 / 5.3e10 - 1) < 0.02

ratio = (2 * 1) / (2 ** 2)
num("P34-1002", S, r"Wires P and Q are made of the same metal and carry the same tension. Q is twice as long as P and has twice the diameter. What is \(\dfrac{\text{extension of Q}}{\text{extension of P}}\)?",
    [0.25, 0.5, 1, 2], ratio, 2, "",
    ["missed the effect of doubling the length", None, "assumed the effects cancel (doubling diameter only doubles area)", "ignored the change of diameter"],
    r"\(\Delta L = \dfrac{FL}{AE}\). Doubling \(L\) doubles \(\Delta L\); doubling the diameter multiplies \(A\) by 4. So \(\Delta L\) changes by \(2/4 = \tfrac12\).", diff=2)

ss = graph([[(0, 0), (1.5, 300)]], "strain / 10⁻³", "stress / MPa", 2.0, 350, [0, 0.5, 1.0, 1.5, 2.0], [0, 100, 200, 300])
num("P34-1003", S, "The graph shows the stress–strain graph for a metal in the region where it obeys Hooke's law.<br>" + ss + "<br>What is the Young modulus of the metal?",
    [2.0e5, 4.5e5, 2.0e8, 2.0e11], 300e6 / 1.5e-3, 2, U["Pa"],
    ["ignored the mega (10⁶) on the stress axis", "multiplied stress by strain", "ignored the ×10⁻³ on the strain axis", None],
    r"Young modulus \(=\) gradient \(= \dfrac{300 \times 10^6}{1.5 \times 10^{-3}} = 2.0 \times 10^{11}\text{ Pa}\). Watch the prefixes on both axes.", kind="graph", diff=2)

txt("P34-1004", S, "In the required practical to measure the Young modulus of a metal, why is a long, thin wire used?",
    ["To keep the stress below the limit of proportionality, so the wire does not break.", "To make the extension large enough to measure with a small percentage uncertainty.", "To make sure the wire obeys Hooke's law for the whole range of loads used.", "To reduce the Young modulus, so the wire stretches more for each load."], "B",
    ["thin wire increases the stress", None, "Hooke's law depends on staying below the limit of proportionality", "the Young modulus is a property of the material"],
    r"\(\Delta L = FL/AE\): a long length and small area give a bigger extension for the same load, so the measurement uncertainty is a smaller percentage of it.", kind="practical", diff=2)

num("P34-1005", S, r"A wire obeys Hooke's law and extends by \(1.6\text{ mm}\) under a load of \(80\text{ N}\). How much elastic strain energy is stored?",
    [0.064, 0.128, 64, 128], 0.5 * 80 * 1.6e-3, 2, U["J"],
    [None, "left out the ½", "didn't convert mm to m", "forgot both the ½ and the conversion"],
    r"\(E = \tfrac12 F\Delta L = \tfrac12 \times 80 \times 1.6 \times 10^{-3} = 0.064\text{ J}\).", diff=1)

txt("P34-1006", S, "What are the SI base units of the Young modulus?",
    [r"\(\text{kg m s}^{-2}\)", r"\(\text{kg m}^{-1}\text{ s}^{-2}\)", r"\(\text{kg m}^2\text{ s}^{-2}\)", r"\(\text{kg m}^{-2}\text{ s}^{-2}\)"], "B",
    ["these are the units of force", None, "these are the units of energy", "divided force by m³"],
    r"Strain has no unit, so the Young modulus has the units of stress: \(\text{N m}^{-2} = \text{kg m s}^{-2} \times \text{m}^{-2} = \text{kg m}^{-1}\text{ s}^{-2}\).", kind="recall", diff=2)

num("P34-1007", S, r"A steel wire is \(1.5\text{ m}\) long with cross-sectional area \(1.0 \times 10^{-7}\text{ m}^2\). The Young modulus of steel is \(2.0 \times 10^{11}\text{ Pa}\). What load is needed to extend it by \(1.5\text{ mm}\)?",
    [2.0, 20, 200, 2000], 2.0e11 * 1.0e-7 * 1.5e-3 / 1.5, 2, U["N"],
    ["slipped a power of ten in the area", None, "slipped a power of ten in the extension", "used the length as 1.5 cm instead of 1.5 m"],
    r"\(F = \dfrac{EA\Delta L}{L} = \dfrac{(2.0 \times 10^{11})(1.0 \times 10^{-7})(1.5 \times 10^{-3})}{1.5} = 20\text{ N}\).", diff=2)

txt("P34-1008", S, r"A wire of original length \(3.0\text{ m}\) extends by \(1.2\text{ mm}\). Which row gives its strain?",
    [r"\(4.0 \times 10^{-4}\), no unit", r"\(4.0 \times 10^{-4}\text{ m}\)", r"\(0.40\), no unit", r"\(2.5 \times 10^3\), no unit"], "A",
    [None, "strain is a ratio of lengths, so it has no unit", "divided mm by m without converting", "divided the length by the extension"],
    r"Strain \(= \Delta L / L = 1.2 \times 10^{-3} / 3.0 = 4.0 \times 10^{-4}\). It is a ratio of two lengths, so it has no unit.", kind="recall", diff=1)
assert abs(1.2e-3 / 3.0 - 4.0e-4) < 1e-12


# ================================================================== Harder questions (multi-step, ratio, graphs)
# Added after review: the first 80 leaned to one-step substitution. These target AQA's harder end
# and spec points the first batch missed.
S = "3.4.1.1"
num("P34-111", S, r"A puck sliding due east on ice at \(3.0\text{ m s}^{-1}\) is struck and then moves due north at \(4.0\text{ m s}^{-1}\). What is the magnitude of its change in velocity?",
    [1.0, 5.0, 7.0, 12], math.hypot(3, 4), 2, U["ms"],
    ["subtracted the speeds", None, "added the speeds", "multiplied the speeds"],
    r"\(\Delta\vec v = \vec v_{\text{final}} - \vec v_{\text{initial}}\): north \(4.0\) plus west \(3.0\), which are perpendicular. Magnitude \(= \sqrt{3.0^2 + 4.0^2} = 5.0\text{ m s}^{-1}\).", diff=2)

T2 = 20 * math.sqrt(3) / 2
num("P34-112", S, r"A \(20\text{ N}\) weight hangs from two strings. One string makes \(30^\circ\) with the horizontal and the other makes \(60^\circ\) with the horizontal. What is the tension in the string at \(60^\circ\) to the horizontal?",
    [10.0, 17.3, 20.0, 34.6], T2, 3, U["N"],
    ["this is the tension in the other string", None, "assumed this string takes the whole weight", "doubled the answer"],
    r"Horizontally: \(T_1\cos 30^\circ = T_2\cos 60^\circ\). Vertically: \(T_1\sin 30^\circ + T_2\sin 60^\circ = 20\). Solving gives \(T_1 = 10\text{ N}\) and \(T_2 = 17.3\text{ N}\). (The strings are at right angles, so \(T_2 = 20\cos 30^\circ\).)", diff=3)
T1 = T2 * cos(radians(60)) / cos(radians(30)); assert abs(T1 * sin(radians(30)) + T2 * sin(radians(60)) - 20) < 1e-9 and abs(T1 - 10) < 1e-9

num("P34-113", S, r"A box is held on a smooth slope. The angle of the slope is increased from \(30^\circ\) to \(60^\circ\). By what factor does the component of the box's weight down the slope increase?",
    [0.577, 1.73, 2.00, 3.00], sin(radians(60)) / sin(radians(30)), 3, "",
    ["used cos instead of sin", None, "assumed the component is proportional to the angle", "squared the ratio"],
    r"Component \(= W\sin\theta\). Ratio \(= \sin 60^\circ / \sin 30^\circ = 0.866/0.500 = 1.73\). It is not proportional to the angle.", diff=2)

R2 = math.hypot(200, 50); ang = math.degrees(math.atan2(50, 200)); assert abs(R2 - 206) < 0.5 and abs(ang - 14) < 0.1
txt("P34-114", S, r"An aircraft points due north and flies at \(200\text{ m s}^{-1}\) relative to the air. A wind blows from the west at \(50\text{ m s}^{-1}\). Which gives the aircraft's velocity relative to the ground?",
    [r"\(206\text{ m s}^{-1}\) at \(14^\circ\) east of north", r"\(206\text{ m s}^{-1}\) at \(76^\circ\) east of north", r"\(250\text{ m s}^{-1}\) at \(14^\circ\) east of north", r"\(150\text{ m s}^{-1}\) at \(14^\circ\) west of north"], "A",
    [None, "measured the angle from east instead of north", "added the speeds as if they were in line", "subtracted the speeds, and a wind from the west blows towards the east"],
    r"A wind from the west blows towards the east. Resultant \(= \sqrt{200^2 + 50^2} = 206\text{ m s}^{-1}\), at \(\tan^{-1}(50/200) = 14^\circ\) east of north.", diff=2)

S = "3.4.1.2"
T = (120 * 1.0 + 80 * 2.0) / (2.0 * sin(radians(30)))
num("P34-211", S, r"A uniform beam \(2.0\text{ m}\) long and of weight \(120\text{ N}\) is hinged at a wall and held horizontal by a cable attached to its far end. The cable makes \(30^\circ\) with the beam. A load of \(80\text{ N}\) hangs from the far end. What is the tension in the cable?",
    [70, 140, 200, 280], T, 2, U["N"],
    ["multiplied by sin 30° instead of dividing", "ignored the angle of the cable", "added the weights", None],
    r"Moments about the hinge: \(T\sin 30^\circ \times 2.0 = 120 \times 1.0 + 80 \times 2.0 = 280\text{ N m}\). So \(T = 280\text{ N}\). The hinge force doesn't appear because its moment about the hinge is zero.", diff=3)

xcm = 50 * 1.2 / 80
num("P34-212", S, r"A non-uniform rod \(1.2\text{ m}\) long rests horizontally on two supports, one at each end. The supports push up with \(30\text{ N}\) at the left-hand end and \(50\text{ N}\) at the right-hand end. How far from the left-hand end is the rod's centre of mass?",
    [0.45, 0.60, 0.75, 1.92], xcm, 2, U["m"],
    ["measured from the wrong end", "assumed the rod is uniform", None, "inverted the ratio"],
    r"Weight \(= 30 + 50 = 80\text{ N}\). Moments about the left end: \(80x = 50 \times 1.2\), so \(x = 0.75\text{ m}\). The centre of mass is nearer the support that pushes harder.", diff=2)

x = 200 * 1.0 / 500
num("P34-213", S, r"A uniform plank \(4.0\text{ m}\) long and of weight \(200\text{ N}\) rests on two supports, each \(1.0\text{ m}\) from an end. A person of weight \(500\text{ N}\) walks out along the overhanging part. What is the largest distance \(x\) beyond the support that the person can reach before the plank starts to tip?",
    [0.40, 0.80, 1.0, 2.5], x, 2, U["m"],
    [None, "took the plank's weight to act 2.0 m from the support", "assumed the plank never tips before the end", "inverted the ratio of the weights"],
    r"At the point of tipping the other support carries no force, so take moments about the near support. The plank's weight acts \(1.0\text{ m}\) on the other side: \(500x = 200 \times 1.0\), so \(x = 0.40\text{ m}\).", diff=3)

txt("P34-214", S, "Why is a bus loaded with heavy luggage low down, under the floor, less likely to topple on a slope than one with the luggage on the roof?",
    ["Its centre of mass is lower, so its weight is smaller.", "Its centre of mass is lower, so it must tilt further before the vertical through the centre of mass passes outside the base between the wheels.", "Its centre of mass is lower, so friction from the road is greater.", "Its base area is larger."], "B",
    ["moving the luggage does not change the weight", None, "friction affects sliding, not toppling", "the base does not change"],
    "Toppling starts when the line of action of the weight passes outside the base. A lower centre of mass means a larger tilt is needed before that happens.", kind="concept", diff=2)

S = "3.4.1.3"
st = graph([[(t / 4, (t / 4) ** 2) for t in range(0, 17)], [(1, 0), (3, 8)]], "time / s", "displacement / m", 4.4, 18, [0, 1, 2, 3, 4], [0, 4, 8, 12, 16], dashed=(1,))
num("P34-311", S, "The graph shows displacement against time for a trolley. The dashed line is the tangent to the curve at \\(t = 2.0\\text{ s}\\).<br>" + st + "<br>What is the instantaneous velocity at \\(t = 2.0\\text{ s}\\)?",
    [1.0, 2.0, 4.0, 16], (8 - 0) / (3 - 1), 2, U["ms"],
    ["divided time by displacement", "this is the average velocity from 0 to 2.0 s", None, "read the displacement at 4.0 s"],
    r"Instantaneous velocity \(=\) gradient of the tangent \(= \dfrac{8 - 0}{3 - 1} = 4.0\text{ m s}^{-1}\). The average velocity over the first 2.0 s is only \(4/2 = 2.0\text{ m s}^{-1}\).", kind="graph", diff=2)

txt("P34-312", S, "A ball is dropped and bounces several times, each bounce lower than the last. Taking upwards as positive, which describes its velocity–time graph?",
    ["Curves that get steeper as the ball falls, with smooth turning points at each bounce.", "Straight lines of the same negative gradient, with a sudden jump from a negative to a smaller positive velocity at each bounce.", "Straight lines of the same positive gradient, with a sudden jump from positive to negative at each bounce.", "Straight lines whose gradient gets less steep after each bounce."], "B",
    ["acceleration is constant (g) between bounces, so the lines are straight", None, "with upwards positive, gravity gives a negative gradient", "the gradient is always −g between bounces"],
    r"Between bounces the only force is gravity, so the acceleration is \(-g\) throughout: straight lines of equal negative gradient. At each bounce the velocity reverses quickly from negative to positive, with a smaller magnitude as energy is lost.", kind="graph", diff=2)

num("P34-313", S, r"Car A passes a stationary car B at a constant \(20\text{ m s}^{-1}\). At that moment B starts from rest with constant acceleration \(2.0\text{ m s}^{-2}\) in the same direction. How long does B take to catch up with A?",
    [10, 14, 20, 40], 2 * 20 / 2.0, 2, U["s"],
    ["this is when their speeds are equal", "used √200 from s = at²", None, "doubled the catch-up time"],
    r"Same displacement: \(20t = \tfrac12 (2.0) t^2 \Rightarrow t = 20\text{ s}\). At \(t = 10\text{ s}\) their speeds are equal, but A is still ahead.", diff=3)

stop = 20 * 0.70 + 20 ** 2 / (2 * 5.0)
num("P34-314", S, r"A driver travelling at \(20\text{ m s}^{-1}\) sees a hazard. Her reaction time is \(0.70\text{ s}\), and the car then decelerates uniformly at \(5.0\text{ m s}^{-2}\). What is the total stopping distance?",
    [14, 40, 54, 94], stop, 2, U["m"],
    ["only the thinking distance", "only the braking distance", None, "left out the factor of 2 in the braking distance"],
    r"Thinking distance \(= 20 \times 0.70 = 14\text{ m}\). Braking distance \(= v^2/2a = 400/10 = 40\text{ m}\). Total \(= 54\text{ m}\).", diff=2)

S = "3.4.1.4"
num("P34-411", S, "A ball is kicked from level ground. Air resistance is negligible. Its launch speed is increased by 50% at the same angle. By what factor does its horizontal range increase?",
    [1.22, 1.50, 2.25, 3.38], 1.5 ** 2, 3, "",
    ["used the square root", "assumed range is proportional to speed", None, "cubed the factor"],
    r"Both the time of flight and the horizontal speed are proportional to the launch speed, so range \(\propto u^2\): \(1.5^2 = 2.25\).", diff=2)

vy = sqrt(2 * g * 20); vimp = math.hypot(12, vy)
num("P34-412", S, r"A ball is thrown horizontally at \(12\text{ m s}^{-1}\) from a height of \(20\text{ m}\). Air resistance is negligible. What is its speed just before it hits the ground?",
    [12.0, 19.8, 23.2, 31.8], vimp, 3, U["ms"],
    ["ignored the vertical velocity", "this is the vertical component only", None, "added the components instead of combining them as vectors"],
    r"\(v_y = \sqrt{2gh} = \sqrt{2 \times 9.81 \times 20} = 19.8\text{ m s}^{-1}\). Speed \(= \sqrt{12^2 + 19.8^2} = 23.2\text{ m s}^{-1}\).", diff=2)

vy = sqrt(2 * g * 5.0); th = math.degrees(math.atan2(vy, 8.0)); assert round(th) == 51 and round(math.degrees(math.atan2(8, vy))) == 39
txt("P34-413", S, r"A stone is thrown horizontally at \(8.0\text{ m s}^{-1}\) from a height of \(5.0\text{ m}\). Air resistance is negligible. At what angle below the horizontal is it moving when it hits the ground?",
    [r"\(39^\circ\)", r"\(45^\circ\)", r"\(51^\circ\)", r"\(90^\circ\)"], "C",
    ["used tan⁻¹(horizontal ÷ vertical)", "assumed equal components", None, "assumed it lands vertically"],
    r"\(v_y = \sqrt{2 \times 9.81 \times 5.0} = 9.9\text{ m s}^{-1}\). \(\tan\theta = 9.9 / 8.0\), so \(\theta = 51^\circ\) below the horizontal.", diff=3)

num("P34-414", S, "At its top speed a car's driving force equals the drag, and the drag is proportional to the square of the speed. By what factor must the useful power increase to double the top speed?",
    [2, 4, 8, 16], 2 ** 3, 1, "",
    ["assumed power ∝ speed", "assumed power ∝ drag only", None, "used the fourth power"],
    r"\(P = Fv\), and at top speed \(F = \text{drag} \propto v^2\), so \(P \propto v^3\). Doubling \(v\) needs \(2^3 = 8\) times the power.", diff=3)

S = "3.4.1.5"
a = (40 - 5.0 * g * sin(radians(20)) - 6.0) / 5.0
num("P34-511", S, r"A \(5.0\text{ kg}\) box is pulled up a slope inclined at \(20^\circ\) to the horizontal by a force of \(40\text{ N}\) parallel to the slope. The friction force on it is \(6.0\text{ N}\). What is its acceleration?",
    [3.44, 4.64, 6.80, 8.00], a, 3, U["ms2"],
    [None, "forgot the friction", "forgot the component of the weight", "forgot both"],
    r"Along the slope: \(40 - mg\sin 20^\circ - 6.0 = ma\). \(mg\sin 20^\circ = 16.8\text{ N}\), so \(a = (40 - 16.8 - 6.0)/5.0 = 3.44\text{ m s}^{-2}\).", diff=3)

a = (3000 - 400 - 100) / 2500; Tn = 100 + 500 * a
num("P34-512", S, r"A \(2000\text{ kg}\) truck tows a \(500\text{ kg}\) trailer on a level road. The driving force is \(3000\text{ N}\). Resistive forces are \(400\text{ N}\) on the truck and \(100\text{ N}\) on the trailer. What is the tension in the tow bar?",
    [100, 500, 600, 2500], Tn, 2, U["N"],
    ["this is the resistive force on the trailer only", "forgot the resistive force on the trailer", None, "this is the resultant force on the whole system"],
    r"Whole system: \(a = (3000 - 500)/2500 = 1.0\text{ m s}^{-2}\). Trailer alone: \(T - 100 = 500 \times 1.0\), so \(T = 600\text{ N}\).", diff=3)

txt("P34-513", S, "A book rests on a table. Its weight and the normal contact force from the table are equal and opposite. Why are they NOT a Newton's third law pair?",
    ["They act in opposite directions.", "They act on the same object, and are different types of force.", "Weight acts at the centre of mass but the normal force acts at the surface.", "The normal force exists only because the book is at rest."], "B",
    ["third law pairs also act in opposite directions", None, "where a force acts is not what decides a third law pair", "the normal force would still act if the book and table were accelerating together"],
    "A third law pair acts on two different objects and is the same type of force. Weight (gravitational, Earth on book) pairs with the book's pull on the Earth; the normal force (table on book) pairs with the book pushing down on the table.", kind="concept", diff=2)

a = (540 - 50 * g) / 50; assert abs(a - 0.99) < 0.01
txt("P34-514", S, r"A \(50\text{ kg}\) person stands on scales, calibrated in newtons, in a lift. The scales read \(540\text{ N}\). Which is correct about the lift's acceleration?",
    [r"\(0.99\text{ m s}^{-2}\) upwards; the lift could be moving up or down", r"\(0.99\text{ m s}^{-2}\) upwards; the lift must be moving up", r"\(0.99\text{ m s}^{-2}\) downwards; the lift must be moving down", r"\(10.8\text{ m s}^{-2}\) upwards; the lift must be moving up"], "A",
    [None, "it could also be moving down and slowing", "the reading is above mg, so the acceleration is upwards", "divided the reading by the mass, forgetting the weight"],
    r"\(R - mg = ma\): \(540 - 490.5 = 50a\), so \(a = 0.99\text{ m s}^{-2}\) upwards. That happens when moving up and speeding up, or moving down and slowing down.", diff=2)

S = "3.4.1.6"
frac = 1 - (0.5 * 8 * 1 ** 2) / (0.5 * 2 * 4 ** 2)
num("P34-611", S, r"A \(2.0\text{ kg}\) trolley moving at \(4.0\text{ m s}^{-1}\) collides with a stationary \(6.0\text{ kg}\) trolley and they stick together. What fraction of the initial kinetic energy is transferred to other forms?",
    [0.25, 0.33, 0.67, 0.75], frac, 2, "",
    ["this is the fraction that remains", "used the ratio of the masses", "used 4/6", None],
    r"\(v = (2.0 \times 4.0)/8.0 = 1.0\text{ m s}^{-1}\). KE before \(= 16\text{ J}\), after \(= \tfrac12 (8.0)(1.0)^2 = 4.0\text{ J}\). Fraction lost \(= 12/16 = 0.75\).", diff=3)

a = (0.050 * 400 - 1.5 * g) / 1.5
num("P34-612", S, r"A rocket of mass \(1.5\text{ kg}\) is launched vertically. Its motor ejects gas downwards at \(0.050\text{ kg s}^{-1}\) with speed \(400\text{ m s}^{-1}\) relative to the rocket. Ignoring air resistance, what is its initial acceleration?",
    [3.5, 9.8, 13.3, 23.1], a, 2, U["ms2"],
    [None, "assumed free fall", "forgot the rocket's weight", "added g instead of subtracting it"],
    r"Thrust \(=\) rate of change of momentum of the gas \(= 0.050 \times 400 = 20\text{ N}\). Resultant \(= 20 - 1.5 \times 9.81 = 5.3\text{ N}\), so \(a = 5.3/1.5 = 3.5\text{ m s}^{-2}\).", diff=3)

J = 0.20 * (15 + 10); Fp = 2 * J / 0.030
num("P34-613", S, r"A \(0.20\text{ kg}\) ball hits a wall at \(15\text{ m s}^{-1}\) and rebounds along the same line at \(10\text{ m s}^{-1}\). The force on it rises steadily from zero to a peak and falls steadily back to zero, over a total contact time of \(0.030\text{ s}\). What is the peak force?",
    [66.7, 167, 200, 333], Fp, 3, U["N"],
    ["used the difference in speeds", "this is the average force, not the peak", "ignored the rebound", None],
    r"Impulse \(= \Delta p = 0.20 \times (15 + 10) = 5.0\text{ N s}\). For a triangular force–time graph the area is \(\tfrac12 F_{\max} \times 0.030\), so \(F_{\max} = 333\text{ N}\).", kind="graph", diff=3)
assert abs(0.2 * 5 * 2 / 0.03 - 66.7) < 0.05 and abs(0.2 * 15 * 2 / 0.03 - 200) < 0.05

p_ = sqrt(24 / (0.5 * (1 / 1.0 + 1 / 3.0)))
num("P34-614", S, r"An object at rest explodes into two pieces of mass \(1.0\text{ kg}\) and \(3.0\text{ kg}\). The explosion gives them a total kinetic energy of \(24\text{ J}\). What is the speed of the \(1.0\text{ kg}\) piece?",
    [2.0, 4.9, 6.0, 6.9], p_ / 1.0, 2, U["ms"],
    ["this is the speed of the 3.0 kg piece", "took the square root of 24", None, "gave all 24 J to the 1.0 kg piece"],
    r"Equal and opposite momenta: \(v_2 = v_1/3\). \(\tfrac12(1.0)v_1^2 + \tfrac12(3.0)(v_1/3)^2 = 24 \Rightarrow \tfrac23 v_1^2 = 24 \Rightarrow v_1 = 6.0\text{ m s}^{-1}\).", diff=3)

S = "3.4.1.7"
P = (500 + 1000 * g * sin(radians(5))) * 20
num("P34-711", S, r"A \(1000\text{ kg}\) car drives up a slope inclined at \(5.0^\circ\) to the horizontal at a constant \(20\text{ m s}^{-1}\). The resistive forces total \(500\text{ N}\). What useful power does the engine deliver?",
    [2.71e3, 10.0e3, 17.1e3, 27.1e3], P, 3, U["W"],
    ["power-of-ten slip", "ignored the slope", "ignored the resistive forces", None],
    r"Driving force \(= 500 + mg\sin 5^\circ = 500 + 855 = 1355\text{ N}\). \(P = Fv = 1355 \times 20 = 2.71 \times 10^4\text{ W}\).", diff=3)

num("P34-712", S, r"An electric motor that is 80% efficient drives a pump that is 60% efficient. The motor takes \(2.0\text{ kW}\) from the supply. What is the useful output power of the pump?",
    [400, 960, 1200, 1400], 2000 * 0.8 * 0.6, 2, U["W"],
    ["subtracted both percentages from 100%", None, "used the pump efficiency only", "averaged the efficiencies"],
    r"Efficiencies multiply: \(2000 \times 0.80 \times 0.60 = 960\text{ W}\).", diff=2)

txt("P34-713", S, r"A car has kinetic energy \(E\) at \(10\text{ m s}^{-1}\). How much work must the resultant force do to accelerate it to \(30\text{ m s}^{-1}\)?",
    [r"\(2E\)", r"\(3E\)", r"\(8E\)", r"\(9E\)"], "C",
    ["assumed energy ∝ speed, and subtracted", "assumed energy ∝ speed", None, "this is the final kinetic energy, not the increase"],
    r"KE \(\propto v^2\): at \(30\text{ m s}^{-1}\) it is \(9E\). The work done equals the increase, \(9E - E = 8E\).", diff=2)

Pp = (120 / 60) * g * 15 + 0.5 * (120 / 60) * 4.0 ** 2
num("P34-714", S, r"A pump lifts \(120\text{ kg}\) of water per minute from rest through a height of \(15\text{ m}\) and delivers it at \(4.0\text{ m s}^{-1}\). What is the useful output power of the pump?",
    [16, 294, 310, 18600], Pp, 2, U["W"],
    ["only counted the kinetic energy", "forgot the kinetic energy given to the water", None, "worked per minute instead of per second"],
    r"Per second: \(2.0\text{ kg}\). Potential energy \(= 2.0 \times 9.81 \times 15 = 294\text{ J}\); kinetic energy \(= \tfrac12 \times 2.0 \times 4.0^2 = 16\text{ J}\). Power \(= 310\text{ W}\).", diff=3)

S = "3.4.1.8"
h = 0.5 * 800 * 0.10 ** 2 / (0.050 * g)
num("P34-811", S, r"A spring of stiffness \(800\text{ N m}^{-1}\) is compressed by \(0.10\text{ m}\) and launches a \(50\text{ g}\) ball vertically upwards. Ignoring air resistance and the height gained while the spring extends, how high does the ball rise?",
    [4.08, 8.15, 16.3, 163], h, 3, U["m"],
    ["used the ½ twice", None, "left out the ½ in the spring energy", "used kx/mg (force, not energy)"],
    r"Elastic strain energy \(= \tfrac12 (800)(0.10)^2 = 4.0\text{ J} = mgh\). \(h = 4.0/(0.050 \times 9.81) = 8.15\text{ m}\).", diff=2)

txt("P34-812", S, "A pendulum bob is released from rest at a height \\(h\\) above its lowest point. It is then released from rest at a height \\(4h\\). Air resistance is negligible. By what factor is its speed at the lowest point multiplied?",
    [r"\(\sqrt{2}\)", r"\(2\)", r"\(4\)", r"\(16\)"], "B",
    ["took the square root twice", None, "assumed speed ∝ height", "squared instead of square-rooting"],
    r"\(v = \sqrt{2gh}\), so \(v \propto \sqrt{h}\): \(\sqrt{4} = 2\).", diff=2)

Ek = 2.0 * g * 3.0 * sin(radians(30)) - 4.0 * 3.0; v = sqrt(2 * Ek / 2.0)
num("P34-813", S, r"A \(2.0\text{ kg}\) block starts from rest and slides \(3.0\text{ m}\) down a slope inclined at \(30^\circ\) to the horizontal. A constant friction force of \(4.0\text{ N}\) acts on it. What is its speed after sliding \(3.0\text{ m}\)?",
    [4.17, 5.42, 6.85, 7.67], v, 3, U["ms"],
    [None, "ignored friction", "used 3.0 m as the vertical drop, with friction", "used 3.0 m as the vertical drop and ignored friction"],
    r"Vertical drop \(= 3.0\sin 30^\circ = 1.5\text{ m}\). \(E_k = mg(1.5) - 4.0 \times 3.0 = 29.4 - 12.0 = 17.4\text{ J}\), so \(v = \sqrt{2 \times 17.4 / 2.0} = 4.17\text{ m s}^{-1}\).", diff=3)
assert abs(sqrt(2 * (2 * g * 1.5) / 2) - 5.42) < 0.01 and abs(sqrt(2 * (2 * g * 3 - 12) / 2) - 6.85) < 0.01 and abs(sqrt(2 * g * 3) - 7.67) < 0.01

num("P34-814", S, r"A \(1500\text{ kg}\) car travelling at \(30\text{ m s}^{-1}\) brakes to rest. A regenerative braking system stores 40% of its kinetic energy in the battery. How much energy is stored?",
    [27e3, 270e3, 405e3, 675e3], 0.40 * 0.5 * 1500 * 30 ** 2, 3, U["J"],
    ["power-of-ten slip", None, "this is the energy dissipated (60%)", "this is all the kinetic energy"],
    r"\(E_k = \tfrac12 (1500)(30)^2 = 6.75 \times 10^5\text{ J}\). 40% of this is \(2.70 \times 10^5\text{ J}\).", diff=2)

S = "3.4.2.1"
ss2 = graph([[(0, 0), (1.5, 300)] + [(1.5 + 3.5 * k / 20, 300 + 100 * math.sin(math.pi / 2 * k / 20)) for k in range(1, 21)] + [(5 + 2 * k / 10, 400 - 50 * (k / 10) ** 2) for k in range(1, 11)]], "strain / 10⁻³", "stress / MPa", 7.5, 450, [0, 1, 2, 3, 4, 5, 6, 7], [0, 100, 200, 300, 400])
txt("P34-911", S, "The graph shows the stress–strain curve for a metal wire stretched until it breaks.<br>" + ss2 + "<br>Which row is correct?",
    ["limit of proportionality 300 MPa; ultimate tensile stress 400 MPa; breaking stress 350 MPa",
     "limit of proportionality 400 MPa; ultimate tensile stress 350 MPa; breaking stress 300 MPa",
     "limit of proportionality 300 MPa; ultimate tensile stress 350 MPa; breaking stress 400 MPa",
     "limit of proportionality 350 MPa; ultimate tensile stress 400 MPa; breaking stress 300 MPa"], "A",
    [None, "mixed up all three", "swapped the maximum stress and the stress at fracture", "the straight-line region ends at 300 MPa"],
    "The limit of proportionality is where the straight line ends (300 MPa). The ultimate tensile stress is the maximum stress the material can take (400 MPa). The breaking stress is the stress at which it fractures (350 MPa).", kind="graph", diff=2)

xy = graph([[(0, 0), (2.0, 300)], [(0, 0), (1.5, 180), (3, 230), (5, 255), (7, 265), (8, 260)]], "strain", "stress", 8.8, 340, [], [],
           labels=[(1.75, 318, "X"), (8.25, 284, "Y")], points=[(2.0, 300), (8.0, 260)])
txt("P34-912", S, "The graph shows stress–strain curves for materials X and Y, each up to the point where it fractures (×).<br>" + xy + "<br>Which is correct?",
    ["X is ductile and Y is brittle.", "X is brittle and Y is ductile.", "Both are brittle, as both fracture.", "X is stiffer than Y, because its graph is straight."], "B",
    ["swapped: plastic deformation before fracture means ductile", None, "ductile materials also fracture eventually", "stiffness depends on the gradient, not on whether the line is straight"],
    "X fractures with no plastic deformation: brittle. Y deforms plastically (the curved region) before breaking: ductile.", kind="concept", diff=1)

txt("P34-913", S, "Two identical springs are hung side by side (in parallel) and support a load together. Compared with one of these springs alone supporting the same load, the total elastic strain energy stored is",
    [r"\(\tfrac14\) as much", r"\(\tfrac12\) as much", r"the same", r"twice as much"], "B",
    ["only counted one of the two springs", None, "assumed energy depends only on the load", "assumed two springs store twice the energy"],
    r"Each spring takes half the load and so extends by half as much: each stores \(\tfrac12 (F/2)(x/2) = \tfrac18 Fx\). Together \(\tfrac14 Fx\), which is half of the single spring's \(\tfrac12 Fx\).", diff=3)

rho_mix = 3.0 / (2.0 / 19300 + 1.0 / 8900)
num("P34-914", S, r"An alloy is made from \(2.0\text{ kg}\) of gold (density \(19\,300\text{ kg m}^{-3}\)) and \(1.0\text{ kg}\) of copper (density \(8900\text{ kg m}^{-3}\)). Assuming the volumes add, what is the density of the alloy?",
    [12400, 13900, 15800, 28200], rho_mix, 3, U["rho"],
    ["weighted the densities the wrong way round", None, "took a mass-weighted average of the densities", "added the densities"],
    r"Volume \(= \dfrac{2.0}{19\,300} + \dfrac{1.0}{8900} = 1.04 \times 10^{-4} + 1.12 \times 10^{-4} = 2.16 \times 10^{-4}\text{ m}^3\). \(\rho = 3.0 / 2.16 \times 10^{-4} = 1.39 \times 10^4\text{ kg m}^{-3}\).", diff=3)
assert abs((19300 + 2 * 8900) / 3 - 12367) < 1 and abs((2 * 19300 + 8900) / 3 - 15833) < 1

# Energy stored between two extensions: the trap is ½k(Δx)² instead of ½k(x₂² − x₁²).
W915, x1_915, dx915 = 9.6, 0.030, 0.050
k915 = W915 / x1_915                      # 320 N m⁻¹
x2_915 = x1_915 + dx915                   # 0.080 m
dE915 = 0.5 * k915 * (x2_915 ** 2 - x1_915 ** 2)
assert abs(k915 - 320) < 1e-9 and abs(dE915 - 0.88) < 1e-9
num("P34-915", S, r"A load of weight \(9.6\text{ N}\) hangs at rest from a spring, which is extended by \(3.0\text{ cm}\). The load is then pulled down a further \(5.0\text{ cm}\). The spring stays within its limit of proportionality. By how much does the elastic strain energy stored in the spring increase?",
    [0.40, 0.88, 1.0, 1.8], dE915, 2, U["J"],
    ["used only the extra 5.0 cm extension, as if the spring started unstretched", None, "calculated the total energy stored at 8.0 cm, forgetting the energy already stored at 3.0 cm", r"left out the \(\tfrac12\)"],
    r"\(k = 9.6 / 0.030 = 320\text{ N m}^{-1}\). The extension goes from \(0.030\text{ m}\) to \(0.080\text{ m}\), so \(\Delta E = \tfrac12 k (0.080^2 - 0.030^2) = \tfrac12 (320)(0.0055) = 0.88\text{ J}\).", diff=2,
    wrongvals={0: 0.5 * k915 * dx915 ** 2, 2: 0.5 * k915 * x2_915 ** 2, 3: k915 * (x2_915 ** 2 - x1_915 ** 2)})

S = "3.4.2.2"
txt("P34-1011", S, "A wire is replaced by one of the same material and length but half the diameter. The same load is applied, and both wires obey Hooke's law. Which row is correct for the new wire?",
    ["stress ×4; strain ×4; Young modulus unchanged", "stress ×2; strain ×2; Young modulus unchanged", "stress ×4; strain ×4; Young modulus ×4", "stress ×4; strain unchanged; Young modulus ×4"], "A",
    [None, "halving the diameter quarters the area", "the Young modulus is a property of the material", "the strain changes with the stress"],
    r"Area \(\propto d^2\), so it falls to \(\tfrac14\) and the stress rises \(\times 4\). The Young modulus of the material is unchanged, so the strain also rises \(\times 4\).", diff=2)

txt("P34-1012", S, r"A steel wire and a brass wire with the same length and cross-sectional area are joined end to end and hung with a load at the bottom. The Young modulus of steel is twice that of brass. The total extension is \(3.0\text{ mm}\). What is the extension of the brass wire?",
    [r"\(1.0\text{ mm}\)", r"\(1.5\text{ mm}\)", r"\(2.0\text{ mm}\)", r"\(3.0\text{ mm}\)"], "C",
    ["this is the steel wire's extension", "assumed the extensions are equal", None, "assumed the brass takes all the extension"],
    r"Both carry the same tension, so \(\Delta L \propto 1/E\). Brass stretches twice as much as steel: \(2.0\text{ mm}\) and \(1.0\text{ mm}\).", diff=3)
assert 2.0 + 1.0 == 3.0

grad = 1.0e-3 / 40; E = 2.0 / (4.0e-7 * grad)
eg = graph([[(0, 0), (40, 1.0)]], "load / N", "extension / mm", 44, 1.2, [0, 10, 20, 30, 40], [0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2],
           points=[(10, 0.26), (20, 0.49), (30, 0.76), (40, 1.0)])
num("P34-1013", S, r"In the Young modulus practical, a wire \(2.0\text{ m}\) long with cross-sectional area \(4.0 \times 10^{-7}\text{ m}^2\) is loaded. The graph shows its extension against load.<br>" + eg + "<br>What is the Young modulus of the wire?",
    [1.0e11, 2.0e11, 4.0e11, 2.0e14], E, 2, U["Pa"],
    ["forgot to multiply by the length", None, "used L² instead of L", "left the extension in mm"],
    r"\(\Delta L = \dfrac{L}{EA}F\), so gradient \(= \dfrac{L}{EA}\). From the graph, gradient \(= \dfrac{1.0 \times 10^{-3}}{40} = 2.5 \times 10^{-5}\text{ m N}^{-1}\). \(E = \dfrac{2.0}{(4.0 \times 10^{-7})(2.5 \times 10^{-5})} = 2.0 \times 10^{11}\text{ Pa}\).", kind="practical", diff=3)
assert abs(4.0 / (4.0e-7 * grad) - 4.0e11) < 1e6

Fmax = 5.0e8 * pi * (0.20e-3) ** 2
num("P34-1014", S, r"The breaking stress of a metal is \(5.0 \times 10^8\text{ Pa}\). What is the largest load a wire of this metal with diameter \(0.40\text{ mm}\) can support?",
    [15.7, 62.8, 80.0, 251], Fmax, 3, U["N"],
    ["halved the diameter twice", None, "used d² without π/4", "used the diameter as the radius"],
    r"\(A = \pi (0.20 \times 10^{-3})^2 = 1.26 \times 10^{-7}\text{ m}^2\). \(F = \sigma A = 5.0 \times 10^8 \times 1.26 \times 10^{-7} = 62.8\text{ N}\).", diff=2)
assert abs(5e8 * (0.4e-3) ** 2 - 80) < 1e-9

# ------------------------------------------------------------------ other sections
_here = os.path.dirname(os.path.abspath(__file__))
# Every tools/pq_*.py file is run here, in name order, in this file's namespace (so it can use num, txt, graph, D, ...
# and anything defined by an earlier pq_ file). Add a new section as tools/pq_<section>.py, e.g. pq_32.py.
import glob as _glob
for _f in sorted(_glob.glob(os.path.join(_here, "pq_*.py"))):
    _before = {_k: _v for _k, _v in globals().items() if _k.startswith("_") and _k != "_before"}
    exec(open(_f).read())
    # working names (_x) stay inside their own file, so one file can't change another file's figures or numbers
    for _k in [_k for _k in globals() if _k.startswith("_") and _k not in _before and _k != "_before"]: del globals()[_k]
    globals().update(_before)

# ------------------------------------------------------------------ answer-letter balance
# Non-numeric options have no natural order, so move the key to spread A–D evenly.
REORDER = {"P34-207": "D", "P34-405": "D", "P34-406": "D", "P34-605": "D", "P34-707": "D", "P34-805": "D",
           "P34-1004": "D", "P34-101": "D", "P34-501": "D", "P34-906": "D", "P34-304": "D",
           "P34-407": "A", "P34-905": "A", "P34-1006": "A",
           "P34-214": "D", "P34-312": "D", "P34-513": "D", "P34-912": "A"}
for q in PQ:
    if q["id"] in REORDER:
        assert not q.get("numeric"), q["id"]
        t, a = "ABCD".index(REORDER[q["id"]]), q["answer"]
        for k in ("options", "why"):
            q[k][t], q[k][a] = q[k][a], q[k][t]
        q["answer"] = t


# ------------------------------------------------------------------ diagrams (as AQA would draw them)
import diagrams as D
FIGS = {  # id: (text before which the diagram goes, svg)
    "P34-103": (" What is", D.slope(30, "", rope=True, weight="weight = 50 N", desc="Box of weight 50 N held at rest on a smooth slope at 30° to the horizontal by a rope parallel to the slope, tied to a post at the top")),
    "P34-106": (" What is", D.lamp(10, "2.0 kg", desc="Lamp of mass 2.0 kg hanging from the midpoint of a wire; each half of the wire is at 10° to the horizontal")),
    "P34-112": (" What is", D.two_strings(30, 60, "20 N", desc="20 N weight hanging from two strings, at 30° and 60° to the horizontal")),
    "P34-202": (" What vertical", D.beam(4.0, "4.0 m", supports=[(0.8, "pivot")], loads=[(0, "F", "down")], weight=(2.0, "200 N"),
                dims=[(0, 0.8, "0.80 m", 0), (0, 4.0, "4.0 m", 1)], desc="Uniform 4.0 m beam of weight 200 N on a pivot 0.80 m from the left end; force F at the left end")),
    "P34-203": (" What force", D.spanner("0.25 m", "F", 30, desc="Spanner on a nut; force F applied 0.25 m from the nut at 30° to the spanner")),
    "P34-206": (" What is", D.beam(20, "20 m", supports=[(0, "s"), (20, "s")], loads=[(5, "4.0 × 10⁴ N", "down")], weight=(10, "1.0 × 10⁵ N"),
                dims=[(0, 5, "5.0 m", 0), (0, 20, "20 m", 1)], desc="Uniform bridge 20 m long, weight 1.0 × 10⁵ N, on supports at each end; lorry of weight 4.0 × 10⁴ N at 5.0 m from the left support")),
    "P34-208": (" What upward", D.wheelbarrow("600 N", "F", "0.40 m", "1.2 m", desc="Wheelbarrow: load 600 N acting 0.40 m horizontally from the wheel axle; upward force F at the handles 1.2 m from the axle")),
    "P34-211": (" What is", D.hinged_beam("2.0 m", "120 N", "80 N", 30, desc="Uniform beam 2.0 m long, weight 120 N, hinged to a wall, held horizontal by a cable from its far end at 30° to the beam; 80 N load at the far end")),
    "P34-212": (" How far", D.beam(1.2, "1.2 m", loads=[(0, "30 N", "up"), (1.2, "50 N", "up")], dims=[(0, 1.2, "1.2 m", 0)],
                desc="Non-uniform rod 1.2 m long; upward support forces 30 N at the left end and 50 N at the right end")),
    "P34-213": (" What is the largest", D.beam(4.0, "4.0 m", supports=[(1.0, "p"), (3.0, "p")], loads=[(3.75, "500 N", "down")], weight=(2.0, "200 N"),
                dims=[(0, 1.0, "1.0 m", 0), (3.0, 4.0, "1.0 m", 0), (3.0, 3.75, "x", 1)], desc="Uniform plank 4.0 m long, weight 200 N, on supports 1.0 m from each end; person of weight 500 N at distance x beyond the right support (not to scale)")),
    "P34-207": (" The block topples", D.topple(desc="Tall uniform block standing on a board that is tilted at angle θ")),
    "P34-503": (" What is", D.blocks("3.0 kg", "2.0 kg", "15 N", desc="Blocks of 3.0 kg and 2.0 kg side by side on a smooth surface; 15 N pushes the 3.0 kg block")),
    "P34-504": (" What is", D.pulley("3.0 kg", "1.0 kg", desc="3.0 kg and 1.0 kg masses on either side of a string over a frictionless pulley")),
    "P34-511": (" What is", D.slope(20, "5.0 kg", forces=[("up", "40 N"), ("down", "6.0 N")], desc="5.0 kg box on a slope at 20°; 40 N pulls it up the slope; friction 6.0 N acts down the slope")),
    "P34-512": (" What is", D.truck("2000 kg", "500 kg", "3000 N", "400 N", "100 N", desc="2000 kg truck towing a 500 kg trailer by a tow bar; driving force 3000 N forwards")),
    "P34-401": (" Ignoring", D.table("1.25 m", "3.0 m s⁻¹", desc="Ball leaving a horizontal table 1.25 m high at 3.0 m/s")),
    "P34-408": (" Ignoring", D.cliff("45 m", "u", "60 m", desc="Stone thrown horizontally at speed u from a cliff 45 m high, landing 60 m from the foot of the cliff")),
    "P34-413": (" At what", D.cliff("5.0 m", "8.0 m s⁻¹", None, theta=True, desc="Stone thrown horizontally at 8.0 m/s from 5.0 m; θ is the angle below the horizontal at impact")),
    "P34-701": (" How much", D.sledge("50 N", 30, desc="Sledge pulled by a rope at 30° above the horizontal with tension 50 N")),
    "P34-902": (" What is", D.springs_series("k", "6.0 N", desc="One spring with a 6.0 N load, and two identical springs joined end to end with the same 6.0 N load")),
    "P34-913": (" Compared", D.springs_parallel("W", desc="One spring holding load W, and two identical springs side by side holding the same load W")),
    "P34-1012": (" The Young", D.wires_joined("load", desc="Steel wire above a brass wire, joined end to end, with a load hanging at the bottom")),
}
def _fit(q, before, fig):
    i = q.rfind(before)
    assert i > 0, before
    return q[:i] + "<br>" + fig + "<br>" + q[i + 1:]
for q in PQ:
    if q["id"] in FIGS:
        b, fig = FIGS[q["id"]]
        q["q"] = _fit(q["q"], b, fig)

# P34-312: AQA would give four sketch graphs as the options.
B = [[(0, 0), (0.2, -0.8)], [(0.2, 0.6), (0.5, -0.6)], [(0.5, 0.4), (0.7, -0.4)], [(0.7, 0.25), (0.825, -0.25)]]
B_join = [[(0.2, -0.8), (0.2, 0.6)], [(0.5, -0.6), (0.5, 0.4)], [(0.7, -0.4), (0.7, 0.25)]]
optB = D.mini_graph(B + B_join)
optC = D.mini_graph([[(x, -y) for x, y in s] for s in B + B_join])
curve = []
for k, (x0, x1, a) in enumerate([(0, 0.3, 0.8), (0.3, 0.65, 0.6), (0.65, 0.9, 0.4)]):
    curve.append([(x0 + (x1 - x0) * t / 10, -a * math.sin(math.pi * t / 10) * (1 if k == 0 else 1)) for t in range(11)])
optA = D.mini_graph(curve)
Dg = [[(0, 0), (0.15, -0.9)], [(0.15, 0.7), (0.5, -0.7)], [(0.5, 0.5), (1.0, -0.5)], [(0.15, -0.9), (0.15, 0.7)], [(0.5, -0.7), (0.5, 0.5)]]
optD = D.mini_graph(Dg)
_svgs = {"Curves that get steeper as the ball falls, with smooth turning points at each bounce.": optA,
         "Straight lines of the same negative gradient, with a sudden jump from a negative to a smaller positive velocity at each bounce.": optB,
         "Straight lines of the same positive gradient, with a sudden jump from positive to negative at each bounce.": optC,
         "Straight lines whose gradient gets less steep after each bounce.": optD}
for q in PQ:
    if q["id"] == "P34-312":
        q["q"] = "A ball is dropped from rest and bounces several times, each bounce lower than the last. Air resistance is negligible. Taking upwards as positive, which graph shows how its velocity \\(v\\) varies with time \\(t\\)?"
        q["options"] = [_svgs[o] for o in q["options"]]
        q["graph_options"] = True

# Spread keys evenly over A–D within each section by moving the key of unordered worded questions.
def _autobalance(qs):
    from collections import Counter
    by_sec = {}
    for q in qs:
        by_sec.setdefault(q["id"].split("-")[0], []).append(q)
    for sec, items in by_sec.items():
        cnt = Counter(q["answer"] for q in items)
        movable = [q for q in items if not q.get("numeric") and not q.get("ordered") and not q.get("graph_options")]
        target = len(items) / 4
        for q in movable:
            over = cnt[q["answer"]] - target
            low = min(range(4), key=lambda k: cnt[k])
            if over > 0.5 and cnt[low] < target - 0.5:
                t, a = low, q["answer"]
                for k in ("options", "why"):
                    q[k][t], q[k][a] = q[k][a], q[k][t]
                cnt[a] -= 1; cnt[t] += 1; q["answer"] = t

# ------------------------------------------------------------------ output
def main():
    leaves = physics_spec.leaf_ids()
    YEAR = {s["id"]: sec["year"] for sec in physics_spec.as_data() for s in sec["subs"]}
    _autobalance([q for q in PQ if not q["id"].startswith("P34-")])
    # Difficulty 1–3 relative to AQA Paper 1/2 MCQs (2 = typical AQA), from the independent review.
    rated = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "physics_difficulty.json")))
    for q in PQ:
        q["diff"] = rated.get(q["id"], q["diff"])
    ids = [q["id"] for q in PQ]
    assert len(ids) == len(set(ids)), "duplicate id"
    # the app's green rating needs exam-level evidence: warn where a sub-topic has fewer than 4 exam-level questions
    from collections import Counter as _C
    _ex = _C(q["spec"][0] for q in PQ if q["diff"] >= 2); _all = _C(q["spec"][0] for q in PQ)
    _thin = sorted(s for s in _all if _ex[s] < 4)
    if _thin: print("WARNING: fewer than 4 exam-level (diff >= 2) questions in", ", ".join(f"{s} ({_ex[s]})" for s in _thin))
    for q in PQ:
        assert all(s in leaves for s in q["spec"]), q["id"]
        q.update(module="aphys", level="alevel", year=YEAR[q["spec"][0]], fixed=True)
        q["topic"] = next(t for sec in physics_spec.as_data() for s in sec["subs"] for t in [s["title"]] if s["id"] == q["spec"][0])
        # quick text hygiene: no leftover authoring notes
        for w in q["why"]:
            assert w is None or "..." not in w, f"{q['id']}: tidy why note: {w}"
    from collections import Counter
    root = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")
    with open(os.path.join(root, "physics-spec.js"), "w") as f:
        f.write("// Generated by tools/physics_questions.py from tools/physics_spec.py.\n")
        f.write("window.PHYS_SPEC = " + json.dumps(physics_spec.as_data(), ensure_ascii=False) + ";\n")
    with open(os.path.join(root, "physics-questions.js"), "w") as f:
        f.write("// Generated by tools/physics_questions.py. Edit there, not here.\n")
        f.write("window.PHYS_QUESTIONS = " + json.dumps(PQ, ensure_ascii=False, indent=1) + ";\n")
    print(len(PQ), "physics questions")
    print("by sub-topic:", dict(Counter(q["spec"][0] for q in PQ)))
    for sec in sorted({q["id"].split("-")[0] for q in PQ}):
        print(sec, "answer letters:", dict(sorted(Counter("ABCD"[q["answer"]] for q in PQ if q["id"].startswith(sec + "-")).items())), "difficulty:", dict(sorted(Counter(q["diff"] for q in PQ if q["id"].startswith(sec + "-")).items())))
    print("kinds:", dict(Counter(q["kind"] for q in PQ)), "difficulty:", dict(Counter(q["diff"] for q in PQ)))

if __name__ == "__main__":
    main()
