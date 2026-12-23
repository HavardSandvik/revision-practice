# 3.5 Electricity. Loaded by physics_questions.py.
import diagrams as D
e_ = 1.60e-19
par = lambda *r: 1 / sum(1 / x for x in r)

def loop(top, right=None, bottom=None, left=None, x0=40, x1=320, y0=40, y1=170):
    """Rectangular circuit. Each side is a list of (kind, label) placed evenly along it, or None for a plain wire."""
    parts = []
    def side(items, ax, ay, bx, by):
        if not items:
            parts.append(("wire", ax, ay, bx, by)); return
        n = len(items)
        pts = [(ax + (bx - ax) * k / n, ay + (by - ay) * k / n) for k in range(n + 1)]
        for (kind, lab), (p, q) in zip(items, zip(pts, pts[1:])):
            parts.append((kind, p[0], p[1], q[0], q[1], lab))
    side(top, x0, y0, x1, y0); side(right, x1, y0, x1, y1); side(bottom, x1, y1, x0, y1); side(left, x0, y1, x0, y0)
    return parts

# ================================================================== 3.5.1.1 Basics of electricity
S = "3.5.1.1"
num("P35-101", S, r"A current of \(0.25\text{ A}\) flows for \(2.0\text{ minutes}\). How much charge flows?",
    [0.5, 8.0, 30, 480], 0.25 * 120, 2, r"\text{ C}",
    ["used minutes instead of seconds", "divided time by current", None, "divided by current instead of multiplying"],
    r"\(Q = It = 0.25 \times 120 = 30\text{ C}\).", kind="recall", diff=1,
    wrongvals={0: 0.25 * 2, 1: 2 / 0.25, 3: 120 / 0.25})

n2 = 3.2e-3 * 5.0 / e_
num("P35-102", S, r"A current of \(3.2\text{ mA}\) flows for \(5.0\text{ s}\). How many electrons pass a point in the circuit?",
    [2.6e-21, 1.0e14, 1.0e17, 1.0e20], n2, 2, "",
    ["multiplied the charge by e instead of dividing", "used micro instead of milli", None, "ignored the milli prefix"],
    r"\(Q = It = 3.2 \times 10^{-3} \times 5.0 = 1.6 \times 10^{-2}\text{ C}\). \(N = Q/e = 1.0 \times 10^{17}\).", diff=2,
    wrongvals={1: 3.2e-6 * 5 / e_, 3: 3.2 * 5 / e_, 0: 3.2e-3 * 5 * e_})

num("P35-103", S, r"A component transfers \(9.0\text{ J}\) of energy when \(1.5\text{ C}\) of charge passes through it. What is the potential difference across it?",
    [0.17, 6.0, 10.5, 13.5], 9.0 / 1.5, 2, U[""] + r"\text{ V}",
    ["divided Q by W", None, "added the numbers", "multiplied W by Q"],
    r"\(V = W/Q = 9.0/1.5 = 6.0\text{ V}\).", kind="recall", diff=1,
    wrongvals={0: 1.5 / 9.0, 2: 10.5, 3: 13.5})

num("P35-104", S, r"How much energy does one electron gain when it moves through a potential difference of \(12\text{ V}\)?",
    [1.3e-20, 1.9e-18, 12, 7.5e19], 12 * e_, 2, U["J"],
    ["divided e by V", None, "gave the energy in eV but labelled it in joules", "divided V by e"],
    r"\(W = QV = 1.60 \times 10^{-19} \times 12 = 1.9 \times 10^{-18}\text{ J}\) (that is, 12 eV).", diff=2,
    wrongvals={0: e_ / 12, 3: 12 / e_, 2: 12})

num("P35-105", S, r"A resistor has a potential difference of \(1.5\text{ V}\) across it and a current of \(30\text{ mA}\) through it. What is its resistance?",
    [0.020, 0.050, 45, 50], 1.5 / 30e-3, 2, r"\ \Omega",
    ["divided I by V", "ignored the milli prefix", "multiplied V by I (in mA)", None],
    r"\(R = V/I = 1.5/0.030 = 50\ \Omega\).", diff=1,
    wrongvals={0: 30e-3 / 1.5, 1: 1.5 / 30, 2: 1.5 * 30})

qt = graph([[(0, 0), (4, 0.6), (6, 0.6)]], "time / s", "charge / C", 6.5, 0.8, [0, 1, 2, 3, 4, 5, 6], [0, 0.2, 0.4, 0.6, 0.8])
num("P35-106", S, "The graph shows the total charge that has flowed past a point in a circuit against time.<br>" + qt + "<br>What is the current during the first 4.0 s?",
    [0.10, 0.15, 2.4, 6.7], 0.6 / 4, 2, r"\text{ A}",
    ["divided by 6 s", None, "multiplied charge by time", "divided time by charge"],
    r"Current is the gradient of a charge–time graph: \(0.60/4.0 = 0.15\text{ A}\). After 4 s the charge stops increasing, so the current is zero.", kind="graph", diff=2,
    wrongvals={0: 0.6 / 6, 2: 0.6 * 4, 3: 4 / 0.6})

it = graph([[(0, 40), (20, 0)]], "time / s", "current / mA", 22, 50, [0, 5, 10, 15, 20], [0, 10, 20, 30, 40, 50])
num("P35-107", S, "The graph shows how the current in a circuit varies with time.<br>" + it + "<br>How much charge flows in the 20 s shown?",
    [0.40, 0.80, 400, 800], 0.5 * 20 * 40e-3, 2, r"\text{ C}",
    [None, "used the full rectangle 20 s × 40 mA", "forgot to convert mA to A", "used the rectangle and forgot to convert mA"],
    r"Charge is the area under a current–time graph: \(\tfrac12 \times 20 \times 0.040 = 0.40\text{ C}\).", kind="graph", diff=2,
    wrongvals={1: 20 * 40e-3, 2: 0.5 * 20 * 40, 3: 20 * 40})

num("P35-108", S, r"A cell of emf \(1.5\text{ V}\) transfers \(2.0\text{ kJ}\) of energy to a circuit. How much charge has passed through the cell? (Ignore internal resistance.)",
    [7.5e-4, 1.3, 1.3e3, 3.0e3], 2000 / 1.5, 2, r"\text{ C}",
    ["divided V by W", "forgot the kilo prefix", None, "multiplied W by V"],
    r"\(Q = W/V = 2000/1.5 = 1.3 \times 10^3\text{ C}\).", diff=1,
    wrongvals={0: 1.5 / 2000, 1: 2.0 / 1.5, 3: 2000 * 1.5})

num("P35-109", S, r"How much charge flows through a lamp rated at \(60\text{ W}, 230\text{ V}\) in one minute when it is working normally?",
    [0.261, 3.83, 15.7, 230], 60 / 230 * 60, 3, r"\text{ C}",
    ["this is the current, not the charge in a minute", "divided V by P", None, "multiplied P by V/60"],
    r"\(I = P/V = 60/230 = 0.261\text{ A}\). \(Q = It = 0.261 \times 60 = 15.7\text{ C}\).", diff=2,
    wrongvals={0: 60 / 230, 1: 230 / 60, 3: 60 * 230 / 60})

n10 = (540 / 9.0) / e_
num("P35-110", S, r"A \(9.0\text{ V}\) battery transfers \(540\text{ J}\) of energy to a circuit. How many electrons pass through the battery? (Ignore internal resistance.)",
    [9.6e-18, 3.8e17, 3.8e20, 3.4e21], n10, 2, "",
    ["multiplied the charge by e", "power-of-ten slip in e", None, "used W/e instead of Q/e"],
    r"\(Q = W/V = 540/9.0 = 60\text{ C}\). \(N = Q/e = 60/1.60 \times 10^{-19} = 3.8 \times 10^{20}\).", diff=3,
    wrongvals={0: 60 * e_, 1: 60 / 1.6e-16, 3: 540 / e_})
PQ[-1]["why"][1] = "used e = 1.60 × 10⁻¹⁶ C"

txt("P35-111", S, "Which statement about electric current in a metal wire is correct?",
    ["Conventional current flows in the same direction as the electrons.", "Conventional current flows from + to − outside the source.", "Current is used up as it passes through a component.", "Current is the energy transferred per unit charge."], "B",
    ["electrons flow from − to +, opposite to conventional current", None, "charge is conserved; current is not used up", "that defines potential difference"],
    r"\(I = \Delta Q/\Delta t\). Conventional current is the direction positive charge would flow: from + to − around the external circuit, opposite to the electrons.", kind="recall", diff=1)

txt("P35-112", S, "Which statement of Ohm's law is correct?",
    ["The current through a conductor is always proportional to the potential difference across it.", "The current through a conductor is proportional to the potential difference if its temperature is constant.", "The resistance of every conductor is constant.", "Resistance is proportional to current."], "B",
    ["not if the temperature changes, as in a filament lamp", None, "only ohmic conductors under constant conditions", "R = V/I; resistance isn't proportional to current"],
    "Ohm's law: I ∝ V for a conductor provided its physical conditions (such as temperature) stay constant.", kind="recall", diff=1)

# ================================================================== 3.5.1.2 Current–voltage characteristics
S = "3.5.1.2"
iv_ohm = D.mini_graph([[(-1, -0.8), (1, 0.8)]], "V", "I", xmid=True)
iv_lamp = D.mini_graph([[(-1 + k / 40, 0.85 * math.tanh(2.2 * (-1 + k / 40)) / math.tanh(2.2)) for k in range(81)]], "V", "I", xmid=True)
iv_diode = D.mini_graph([[(-1, 0)] + [(k / 100, min(0.9, 0.9 * math.exp((k / 100 - 0.9) / 0.06))) for k in range(0, 91, 2)]], "V", "I", xmid=True)
iv_off = D.mini_graph([[(-1, -0.4), (1, 0.8)]], "V", "I", xmid=True)
txt("P35-201", S, "Which graph shows the current–voltage characteristic of a filament lamp?",
    [iv_ohm, iv_lamp, iv_diode, iv_off], "B",
    ["this is an ohmic conductor at constant temperature", None, "this is a semiconductor diode", "a current with no pd is impossible for a lamp"],
    "As the current increases the filament heats up and its resistance increases, so the graph curves towards the V axis, symmetrically for both directions.", kind="graph", diff=1, ordered=True)
PQ[-1]["graph_options"] = True

txt("P35-202", S, "Which statement about a semiconductor diode is correct?",
    ["It conducts equally well in both directions.", "It conducts well in forward bias once the pd is above about 0.6 V.", "Its resistance is constant once the pd is above about 0.6 V.", "It conducts well in reverse bias but hardly at all in forward bias."], "B",
    ["a diode lets current flow one way only", None, "its resistance falls sharply once it conducts", "the reverse current is negligible"],
    "A silicon diode has a very high resistance until the forward pd reaches about 0.6 V, then conducts readily. In reverse bias almost no current flows.", kind="recall", diff=1)

_lb = 2.826788367772317; _la = 0.30872565409072383
lampI = lambda V: _la * math.tanh(V / _lb)
lamp_iv = graph([[(k * 0.3, lampI(k * 0.3)) for k in range(0, 25)]], "V / V", "I / A", 7.4, 0.4, [0, 1, 2, 3, 4, 5, 6, 7], [0, 0.1, 0.2, 0.3, 0.4], points=[(6.0, 0.30)])
num("P35-203", S, "The graph shows the current–voltage characteristic of a filament lamp.<br>" + lamp_iv + r"<br>What is the resistance of the lamp when the potential difference across it is \(6.0\text{ V}\)?",
    [0.050, 1.8, 20, 160], 6.0 / 0.30, 2, r"\ \Omega",
    ["divided I by V", "multiplied V by I (that is the power)", None, "used the gradient of the tangent instead of V/I"],
    r"Resistance is \(V/I\) at that point, not the gradient: \(6.0/0.30 = 20\ \Omega\).", kind="graph", diff=3,
    wrongvals={0: 0.30 / 6.0, 1: 6.0 * 0.30, 3: _lb / _la * math.cosh(6.0 / _lb) ** 2})

txt("P35-204", S, "Why does the resistance of a filament lamp increase as the current through it increases?",
    ["The number of free electrons falls, so there are fewer to carry charge.", "The ions vibrate more, so electrons collide with them more often.", "The filament expands, so electrons have further to travel.", "The potential difference decreases."], "B",
    ["the number of free electrons in a metal hardly changes", None, "the expansion is tiny and not the main cause", "the pd across it increases"],
    "More current heats the filament. The metal ions vibrate with greater amplitude, so electrons collide with them more often, raising the resistance.", diff=1)

txt("P35-205", S, "A metal wire is kept at constant temperature. Which describes its current–voltage graph (I against V)?",
    ["a straight line through the origin", "a curve that gets steeper", "a straight line that doesn't pass through the origin", "a horizontal line"], "A",
    [None, "that would mean the resistance falls as current rises", "zero pd must give zero current", "that would mean the current doesn't depend on pd"],
    "At constant temperature a metal is ohmic: I ∝ V, a straight line through the origin with gradient 1/R.", kind="recall", diff=1)

num("P35-206", S, r"A diode and a \(100\ \Omega\) resistor are connected in series, with the diode forward biased, across a \(6.0\text{ V}\) supply of negligible internal resistance. The pd across the conducting diode is \(0.7\text{ V}\). What is the current?",
    [53e-3, 60e-3, 67e-3, 0.53], (6.0 - 0.7) / 100, 2, r"\text{ A}",
    [None, "ignored the diode", "added the diode's pd instead of subtracting", "used 10 Ω instead of 100 Ω"],
    r"The resistor has \(6.0 - 0.7 = 5.3\text{ V}\) across it: \(I = 5.3/100 = 0.053\text{ A} = 53\text{ mA}\).", diff=2,
    wrongvals={1: 6.0 / 100, 2: 6.7 / 100, 3: 5.3 / 10})

dc = D.circuit(loop([("batt", "6.0 V")], [("lamp", "")], [("diode", "")], None) + [("text", 180, 196, "diode")], h=210,
               desc="6.0 V battery, lamp and a diode in series; the diode points against the conventional current from the battery (reverse biased)")
txt("P35-207", S, "In the circuit, the diode is connected in reverse bias.<br>" + dc + "<br>Which statement is correct?",
    ["The lamp lights normally.", "The lamp does not light, because the diode hardly conducts.", "The lamp lights dimly, because the diode has a 0.7 V drop.", "The diode is damaged at once."], "B",
    ["no significant current flows in reverse bias", None, "the 0.7 V drop applies only in forward bias", "a 6.0 V supply is far too small to break down a diode"],
    "In reverse bias the diode's resistance is very high, so almost no current flows and the lamp stays off.", diff=2)
# Battery + (long plate) is on the left, so conventional current runs anticlockwise: left along the top, down the left,
# left-to-right along the bottom. The bottom side runs from x=320 to x=40, so the diode points left: reverse biased.

two = graph([[(0, 0), (6, 0.6)], [(0, 0), (6, 0.2)]], "V / V", "I / A", 6.5, 0.7, [0, 2, 4, 6], [0, 0.2, 0.4, 0.6], labels=[(5.4, 0.62, "X"), (5.8, 0.26, "Y")])
txt("P35-208", S, "The graph shows current against potential difference for two resistors, X and Y.<br>" + two + "<br>Which statement is correct?",
    [r"X has the larger resistance, \(30\ \Omega\).", r"Y has the larger resistance, \(30\ \Omega\).", r"Y has the larger resistance, \(10\ \Omega\).", r"They have equal resistance, because both lines pass through the origin."], "B",
    ["on an I–V graph the steeper line has the smaller resistance", None, "10 Ω is the resistance of X", "the gradients differ"],
    r"With \(I\) on the vertical axis, gradient \(= 1/R\). X: \(R = 6/0.6 = 10\ \Omega\). Y: \(R = 6/0.2 = 30\ \Omega\), the larger.", kind="graph", diff=2)

txt("P35-209", S, "A student wants to plot the current–voltage characteristic of a lamp for pds from 0 V up to the supply voltage. Which arrangement allows this?",
    ["a variable resistor connected in series with the lamp and the supply", "a potential divider with the lamp connected across its output", "a fixed resistor in parallel with the lamp", "a diode in series with the lamp"], "B",
    ["a series variable resistor can't bring the pd down to zero", None, "this gives no control of the pd", "this would block one direction and add a voltage drop"],
    "A potential divider (potentiometer) lets the pd across the lamp be varied continuously from zero to the full supply voltage.", diff=2)

txt("P35-210", S, "Which row gives the resistance of an ideal voltmeter and why?",
    ["zero, so it doesn't change the pd it measures", "infinite, so it draws no current from the circuit", "zero, so all the current flows through it", "infinite, so it measures current accurately"], "B",
    ["a zero-resistance voltmeter would short-circuit the component", None, "that would short the component", "a voltmeter measures pd"],
    "A voltmeter is connected in parallel; an infinite resistance means it takes no current and doesn't alter the circuit.", kind="recall", diff=1)

lamp2 = graph([[(k * 0.2, lampI(k * 0.2)) for k in range(0, 31)]], "V / V", "I / A", 6.5, 0.35, [0, 1, 2, 3, 4, 5, 6], [0, 0.05, 0.10, 0.15, 0.20, 0.25, 0.30])
Il = lampI(1.5)
assert abs(Il - 0.15) < 1e-12
num("P35-211", S, r"The graph shows the I–V characteristic of a filament lamp. The lamp is connected in series with a \(20\ \Omega\) resistor and a supply of negligible internal resistance. The pd across the lamp is \(1.5\text{ V}\).<br>" + lamp2 + "<br>What is the emf of the supply?",
    [1.5, 3.0, 4.5, 6.0], 1.5 + 20 * Il, 2, r"\text{ V}",
    ["forgot the resistor", "used the resistor's pd only", None, "assumed the lamp has its full 6.0 V"],
    r"From the graph, at \(1.5\text{ V}\) the current is \(0.15\text{ A}\). The resistor's pd \(= 0.15 \times 20 = 3.0\text{ V}\). Emf \(= 1.5 + 3.0 = 4.5\text{ V}\).", kind="graph", diff=3,
    wrongvals={0: 1.5, 1: 20 * Il, 3: 6.0})

_n = 0.15 / math.log(10)
dio = graph([[(0, 0)] + [(v / 100, 0.020 * math.exp((v / 100 - 0.75) / _n)) for v in range(40, 80)]], "V / V", "I / A", 0.85, 0.04, [0, 0.2, 0.4, 0.6, 0.8], [0, 0.01, 0.02, 0.03, 0.04], points=[(0.75, 0.020)])
num("P35-212", S, r"The graph shows the forward characteristic of a diode.<br>" + dio + r"<br>What is the resistance of the diode when the pd across it is \(0.75\text{ V}\)?",
    [0.0267, 15.0, 37.5, 750], 0.75 / 0.020, 3, r"\ \Omega",
    ["divided I by V", "multiplied V by I in mA", None, "read the current as 1 mA instead of 20 mA"],
    r"\(R = V/I = 0.75/0.020 = 37.5\ \Omega\).", kind="graph", diff=2,
    wrongvals={0: 0.020 / 0.75, 1: 0.75 * 20, 3: 0.75 / 0.001})

# ================================================================== 3.5.1.3 Resistivity
S = "3.5.1.3"
A1 = pi * (0.20e-3) ** 2
R1 = 1.1e-6 * 0.80 / A1
num("P35-301", S, r"A nichrome wire is \(0.80\text{ m}\) long with a diameter of \(0.40\text{ mm}\). The resistivity of nichrome is \(1.1 \times 10^{-6}\ \Omega\text{ m}\). What is its resistance?",
    [1.75, 7.0, 28, 7.0e6], R1, 2, r"\ \Omega",
    ["used the diameter as the radius", None, "used a radius of 0.10 mm", "used the diameter in mm without converting"],
    r"\(A = \pi (0.20 \times 10^{-3})^2 = 1.26 \times 10^{-7}\text{ m}^2\). \(R = \rho L/A = 1.1 \times 10^{-6} \times 0.80 / 1.26 \times 10^{-7} = 7.0\ \Omega\).", diff=2,
    wrongvals={0: 1.1e-6 * 0.8 / (pi * 0.4e-3 ** 2), 2: 1.1e-6 * 0.8 / (pi * 0.1e-3 ** 2), 3: 1.1e-6 * 0.8 / (pi * 0.2 ** 2) * 1e0 * 0 + R1 * 1e6})
PQ[-1]["why"][3] = "used a diameter of 0.40 µm instead of 0.40 mm"

num("P35-302", S, "Wire Q is made of the same metal as wire P, but is twice as long and has twice the diameter. What is the ratio resistance of Q : resistance of P?",
    [0.25, 0.5, 1, 2], 2 / 4, 2, "",
    ["forgot the doubled length", None, "assumed doubling the diameter doubles the area", "ignored the diameter"],
    r"\(R = \rho L/A\). Doubling \(L\) doubles \(R\); doubling the diameter multiplies \(A\) by 4. Overall \(2/4 = 0.5\).", diff=2,
    wrongvals={0: 0.25, 2: 1, 3: 2})

txt("P35-303", S, "What is the SI unit of resistivity?",
    [r"\(\Omega\)", r"\(\Omega\text{ m}\)", r"\(\Omega\text{ m}^{-1}\)", r"\(\Omega\text{ m}^2\)"], "B",
    ["that is the unit of resistance", None, "ρ = RA/L gives Ω m²/m = Ω m", "forgot to divide by length"],
    r"\(\rho = RA/L\): \(\Omega \times \text{m}^2 / \text{m} = \Omega\text{ m}\).", kind="recall", diff=1, ordered=True)

grad = 12.0; Ar = pi * (0.15e-3) ** 2
num("P35-304", S, r"In the resistivity practical, a graph of resistance against length for a wire is a straight line through the origin with gradient \(12\ \Omega\text{ m}^{-1}\). The wire's diameter is \(0.30\text{ mm}\). What is the resistivity of the metal?",
    [2.1e-7, 8.5e-7, 3.4e-6, 0.85], grad * Ar, 2, r"\ \Omega\text{ m}",
    ["used a radius of 0.075 mm", None, "used the diameter as the radius", "left the radius in mm"],
    r"Gradient \(= \rho/A\), so \(\rho = 12 \times \pi (0.15 \times 10^{-3})^2 = 8.5 \times 10^{-7}\ \Omega\text{ m}\).", kind="practical", diff=3,
    wrongvals={0: grad * pi * (0.075e-3) ** 2, 2: grad * pi * (0.30e-3) ** 2, 3: grad * pi * 0.15 ** 2})

txt("P35-305", S, "How does the resistance of a negative temperature coefficient (NTC) thermistor change as its temperature increases?",
    ["It increases.", "It decreases.", "It stays the same.", "It falls to zero above a critical temperature."], "B",
    ["that describes a metal", None, "its resistance depends strongly on temperature", "that describes a superconductor, below its critical temperature"],
    "In an NTC thermistor more charge carriers are released as temperature rises, so the resistance falls.", kind="recall", diff=1)

txt("P35-306", S, "Which statement about a superconductor is correct?",
    ["Its resistivity becomes small but not zero below its critical temperature.", "Its resistivity is zero below its critical temperature.", "It has zero resistivity at all temperatures.", "Its critical temperature is the same for all materials."], "B",
    ["it is exactly zero", None, "only below the critical temperature", "different materials have different critical temperatures"],
    "Below its critical temperature a superconductor has zero resistivity, so a current flows with no energy dissipated.", kind="recall", diff=1)

txt("P35-307", S, "Which is a use of superconductors?",
    ["making thermistors more sensitive", "producing very strong magnetic fields", "increasing the resistance of power cables", "making filament lamps brighter"], "B",
    ["not a superconductor application", None, "superconductors would reduce losses, not increase resistance", "not an application"],
    "Superconducting coils carry large currents with no heating, giving strong magnetic fields (MRI, particle accelerators); they could also cut power-transmission losses.", kind="recall", diff=1)

txt("P35-308", S, "Why does the resistance of a metal wire increase as its temperature rises?",
    ["The number of free electrons falls as ions capture them.", "The ions vibrate more and obstruct the electrons.", "The wire contracts.", "Electrons are released from the ions."], "B",
    ["the number of free electrons is essentially constant", None, "it expands slightly, which isn't the main effect", "that happens in a thermistor, lowering resistance"],
    "Greater lattice vibrations increase the rate of collisions between the conduction electrons and the ions.", diff=2)

num("P35-309", S, "A uniform wire is stretched so that its length doubles. Its volume and resistivity stay the same. By what factor does its resistance change?",
    [0.5, 2, 4, 8], 4, 1, "",
    ["inverted the effect", "forgot the area also halves", None, "used the square of the length and the area change twice"],
    r"Same volume: doubling \(L\) halves \(A\). \(R = \rho L/A\) is multiplied by \(2 \times 2 = 4\).", diff=3,
    wrongvals={0: 0.5, 1: 2, 3: 8})

txt("P35-310", S, "In the resistivity practical, why is the diameter of the wire measured at several points along it, and in different orientations?",
    ["to find the length of the wire", "to allow for the wire not being perfectly uniform", "to correct for the zero error of the micrometer", "to allow for the diameter changing when there is a current"], "B",
    ["the length is measured with a rule", None, "a zero error is corrected by subtraction, not repeats", "this effect is negligible"],
    "The diameter is squared in the area, so its uncertainty matters a lot. Averaging readings at different places and orientations reduces random error from a non-uniform wire.", kind="practical", diff=2)

num("P35-311", S, r"In a resistivity experiment, the percentage uncertainties are: diameter 2.0%, length 0.5%, resistance 1.0%. What is the percentage uncertainty in the resistivity?",
    [3.5, 4.5, 5.5, 8.0], 2 * 2.0 + 0.5 + 1.0, 2, U["pc"],
    ["forgot to double the diameter's uncertainty", "doubled the wrong term", None, "quadrupled the diameter's uncertainty and ignored the others"],
    r"\(\rho = R\pi d^2/(4L)\). Add percentage uncertainties, doubling for \(d^2\): \(2 \times 2.0 + 0.5 + 1.0 = 5.5\%\).", diff=3,
    wrongvals={0: 3.5, 1: 2.0 + 0.5 + 2.0, 3: 4 * 2.0})
PQ[-1]["why"][1] = "doubled the resistance's uncertainty instead of the diameter's"

ratio = math.sqrt(2.8e-8 / 1.7e-8)
num("P35-312", S, r"An aluminium wire must have the same length and resistance as a copper wire. Resistivity of aluminium \(= 2.8 \times 10^{-8}\ \Omega\text{ m}\); of copper \(= 1.7 \times 10^{-8}\ \Omega\text{ m}\). What is \(\dfrac{\text{diameter of aluminium wire}}{\text{diameter of copper wire}}\)?",
    [0.779, 1.28, 1.65, 2.71], ratio, 3, "",
    ["inverted the ratio", None, "this is the ratio of areas, not diameters", "squared the ratio of resistivities"],
    r"Same \(R\) and \(L\): \(A \propto \rho\), so the area ratio is \(2.8/1.7 = 1.65\) and the diameter ratio is \(\sqrt{1.65} = 1.28\).", diff=3,
    wrongvals={0: 1 / ratio, 2: 2.8 / 1.7, 3: (2.8 / 1.7) ** 2})

# ================================================================== 3.5.1.4 Circuits
S = "3.5.1.4"
num("P35-401", S, r"Resistors of \(4.0\ \Omega\), \(6.0\ \Omega\) and \(12\ \Omega\) are connected in parallel. What is their combined resistance?",
    [0.5, 2.0, 7.3, 22], par(4, 6, 12), 2, r"\ \Omega",
    ["forgot to invert the sum of reciprocals", None, "took the average", "added them as if in series"],
    r"\(\dfrac{1}{R} = \tfrac14 + \tfrac16 + \tfrac1{12} = \tfrac{6}{12}\), so \(R = 2.0\ \Omega\).", diff=1,
    wrongvals={0: 0.25 + 1 / 6 + 1 / 12, 2: 22 / 3, 3: 22})

c2 = D.circuit(loop([("batt", "12 V")], [("res", "6.0 Ω")], None, None) + [("wire", 320, 170, 240, 170), ("res", 240, 170, 120, 170, "3.0 Ω"), ("wire", 120, 170, 40, 170),
               ("wire", 240, 170, 240, 215), ("wire", 120, 170, 120, 215), ("res", 240, 215, 120, 215, "6.0 Ω", (180, 244)), ("dot", 240, 170), ("dot", 120, 170)],
               h=255, desc="12 V battery in series with a 6.0 Ω resistor and a parallel pair of 3.0 Ω and 6.0 Ω resistors")
# the loop() bottom side is a plain wire from (320,170) to (40,170); the explicit parts redraw it with the 3.0 Ω resistor in it
c2 = c2.replace('<line x1="320.0" y1="170.0" x2="40.0" y2="170.0" class="sd"/>', "", 1)
Rt = 6 + par(3, 6); It_ = 12 / Rt; I3 = It_ * par(3, 6) / 3
num("P35-402", S, "In the circuit, the battery has negligible internal resistance.<br>" + c2 + r"<br>What is the current in the \(3.0\ \Omega\) resistor?",
    [0.5, 1.0, 1.5, 4.0], I3, 2, r"\text{ A}",
    ["this is the current in the 6.0 Ω parallel resistor", None, "this is the total current", "ignored the series 6.0 Ω resistor"],
    r"Parallel pair: \(3.0 \parallel 6.0 = 2.0\ \Omega\). Total \(= 8.0\ \Omega\), so \(I = 1.5\text{ A}\). The pair has \(1.5 \times 2.0 = 3.0\text{ V}\) across it, so the \(3.0\ \Omega\) resistor carries \(1.0\text{ A}\).", diff=2,
    wrongvals={0: It_ * par(3, 6) / 6, 2: It_, 3: 12 / 3})

jn = D.circuit([("wire", 60, 90, 190, 90), ("wire", 190, 90, 320, 40), ("wire", 190, 90, 320, 140), ("wire", 190, 90, 190, 170), ("dot", 190, 90),
                ("arrow", 90, 90, 130, 90), ("text", 110, 80, "2.5 A"), ("arrow", 250, 67, 280, 56), ("text", 268, 48, "0.8 A"),
                ("arrow", 250, 113, 280, 124), ("text", 268, 144, "1.1 A"), ("arrow", 190, 120, 190, 150), ("text", 210, 140, "I", "start")],
               h=190, desc="Junction: 2.5 A flows in; 0.8 A, 1.1 A and I flow out")
num("P35-403", S, "The diagram shows the currents at a junction in a circuit.<br>" + jn + "<br>What is the current I?",
    [0.6, 1.4, 3.3, 4.4], 2.5 - 0.8 - 1.1, 2, r"\text{ A}",
    [None, "subtracted only 1.1 A", "added 0.8 A instead of subtracting", "added all three currents"],
    r"Charge is conserved: current in \(=\) current out. \(2.5 = 0.8 + 1.1 + I\), so \(I = 0.6\text{ A}\).", diff=1,
    wrongvals={1: 2.5 - 1.1, 2: 2.5 + 0.8, 3: 2.5 + 0.8 + 1.1})
PQ[-1]["why"] = [None, "subtracted only the 1.1 A current", "added 0.8 A instead of subtracting", "added all three currents"]

txt("P35-404", S, "Two identical resistors are connected to the same supply, first in series and then in parallel. What is \(\\dfrac{\\text{total power in parallel}}{\\text{total power in series}}\)?",
    [r"\(\tfrac14\)", r"\(\tfrac12\)", r"\(2\)", r"\(4\)"], "D",
    ["inverted the ratio", "inverted the ratio and forgot to square", "took the resistance ratio as 2 instead of 4", None],
    r"Series: \(2R\); parallel: \(R/2\). With the same \(V\), \(P = V^2/R\), so the ratio is \(\dfrac{2R}{R/2} = 4\).", diff=2, ordered=True)
PQ[-1]["why"][2] = "took the resistance ratio as 2 instead of 4"

txt("P35-405", S, r"Three cells, each of emf \(1.5\text{ V}\) and negligible internal resistance, are connected in series, but one of them is connected the wrong way round. What is the total emf?",
    [r"\(0\text{ V}\)", r"\(1.5\text{ V}\)", r"\(3.0\text{ V}\)", r"\(4.5\text{ V}\)"], "B",
    ["assumed the reversed cell cancels both others", None, "ignored the reversed cell instead of subtracting it", "ignored the reversal"],
    r"Emfs add with sign: \(1.5 + 1.5 - 1.5 = 1.5\text{ V}\).", diff=2, ordered=True)
PQ[-1]["why"][2] = "ignored the reversed cell instead of subtracting it"

R1_, R2_ = 12 ** 2 / 24, 12 ** 2 / 6
txt("P35-406", S, r"A lamp rated \(12\text{ V}, 24\text{ W}\) and a lamp rated \(12\text{ V}, 6\text{ W}\) are connected in series across a \(12\text{ V}\) supply. Which statement is correct?",
    ["The 24 W lamp is brighter, because it has the larger power rating.", "The 6 W lamp is brighter, because it has the larger resistance.", "Both lamps work at their rated power.", "Both lamps are equally bright, because the current is the same."], "B",
    ["the rating applies only at 12 V across that lamp alone", None, "each has less than 12 V across it", "same current, but different resistances"],
    r"Resistances: \(R = V^2/P\): \(6\ \Omega\) and \(24\ \Omega\). In series the current is the same, so \(P = I^2R\) is larger for the \(24\ \Omega\) (6 W) lamp.", diff=3)
assert R1_ == 6 and R2_ == 24

num("P35-407", S, r"A kettle connected to the \(230\text{ V}\) mains draws a current of \(10\text{ A}\) for \(3.0\text{ minutes}\). How much energy does it transfer?",
    [6.9e3, 2.3e5, 4.1e5, 6.9e6], 230 * 10 * 180, 2, U["J"],
    ["used minutes instead of seconds", "used 100 s for the time", None, "used 3000 s for the time"],
    r"\(E = IVt = 10 \times 230 \times 180 = 4.1 \times 10^5\text{ J}\).", diff=1,
    wrongvals={0: 230 * 10 * 3, 1: 230 * 10 * 100, 3: 230 * 10 * 3000})
PQ[-1]["why"] = ["used minutes instead of seconds", "used 100 s for the time", None, "used 3000 s for the time"]

br = D.circuit([("batt", 40, 200, 40, 40, "12 V", (16, 104)), ("wire", 40, 40, 260, 40), ("wire", 40, 200, 260, 200),
                ("res", 120, 40, 120, 120, "2.0 Ω", (150, 84)), ("res", 120, 120, 120, 200, "4.0 Ω", (150, 164)),
                ("res", 260, 40, 260, 120, "4.0 Ω", (290, 84)), ("res", 260, 120, 260, 200, "2.0 Ω", (290, 164)),
                ("dot", 120, 120), ("dot", 260, 120), ("text", 106, 124, "X", "end"), ("text", 246, 124, "Y", "end"),
                ("dot", 120, 40), ("dot", 120, 200)], w=340, h=230,
               desc="12 V battery connected across two parallel branches: left branch 2.0 Ω (top) and 4.0 Ω (bottom) with junction X between them; right branch 4.0 Ω (top) and 2.0 Ω (bottom) with junction Y between them")
VX = 12 * 4 / 6; VY = 12 * 2 / 6
num("P35-408", S, "The battery has negligible internal resistance.<br>" + br + "<br>What is the potential difference between points X and Y?",
    [0, 2.0, 4.0, 8.0], abs(VX - VY), 2, r"\text{ V}",
    ["assumed X and Y are at the same potential because the branches are symmetrical", "halved the answer", None, "this is the pd across one 4.0 Ω resistor"],
    r"Taking the bottom wire as 0 V: X is above the 4.0 Ω resistor, so \(V_X = 12 \times \tfrac{4}{6} = 8.0\text{ V}\). Y is above the 2.0 Ω resistor, so \(V_Y = 12 \times \tfrac{2}{6} = 4.0\text{ V}\). The difference is \(4.0\text{ V}\).", diff=3,
    wrongvals={1: abs(VX - VY) / 2, 3: VX})
PQ[-1]["options"][0] = r"\(0\text{ V}\)"

sw = D.circuit(loop([("batt", "")], [("A", "")], None, None) + [("wire", 320, 170, 240, 170), ("res", 240, 170, 120, 170, "R"), ("wire", 120, 170, 40, 170),
               ("wire", 240, 170, 240, 215), ("wire", 120, 170, 120, 215), ("res", 240, 215, 180, 215, "R", (210, 244)), ("switch", 180, 215, 120, 215, "S", (150, 244)),
               ("res", 40, 170, 40, 40, "R"), ("dot", 240, 170), ("dot", 120, 170)], h=255,
               desc="Battery, ammeter and resistor R in series with a parallel pair: R in one branch, and R in series with switch S in the other")
sw = sw.replace('<line x1="320.0" y1="170.0" x2="40.0" y2="170.0" class="sd"/>', "", 1).replace('<line x1="40.0" y1="170.0" x2="40.0" y2="40.0" class="sd"/>', "", 1)
num("P35-409", S, "All three resistors are identical and the battery has negligible internal resistance. Switch S is open.<br>" + sw + "<br>By what factor does the ammeter reading change when S is closed?",
    [0.75, 1.33, 1.50, 2.00], 2 / 1.5, 3, "",
    ["inverted the ratio", None, "gave the new total resistance (1.5R) as the factor", "used the parallel pair alone (R to R/2)"],
    r"S open: \(R + R = 2R\). S closed: \(R + R/2 = 1.5R\). Current \(\propto 1/R_{\text{total}}\): \(2/1.5 = 1.33\).", diff=2,
    wrongvals={0: 0.75, 2: 1.5, 3: 2.0})

txt("P35-410", S, "Around any closed loop in a circuit, the sum of the emfs equals the sum of the potential differences. This is a consequence of conservation of",
    ["charge", "energy", "current", "resistance"], "B",
    ["that gives the junction rule", None, "current isn't a conserved quantity in this sense", "resistance isn't conserved"],
    "Emf and pd are energy per unit charge; the energy gained by charge going round a loop equals the energy it transfers.", kind="recall", diff=1)

sv = D.circuit(loop([("batt", "10 V")], [("res", "2.0 Ω")], [("res", "3.0 Ω")], [("res", "5.0 Ω")]) +
               [("wire", 220, 170, 220, 215), ("wire", 140, 170, 140, 215), ("V", 220, 215, 140, 215, "", None), ("dot", 220, 170), ("dot", 140, 170)], h=240,
               desc="10 V battery in series with 2.0 Ω, 3.0 Ω and 5.0 Ω resistors; a voltmeter across the 3.0 Ω resistor")
num("P35-411", S, "The battery has negligible internal resistance and the voltmeter is ideal.<br>" + sv + "<br>What does the voltmeter read?",
    [3.0, 5.0, 7.0, 10], 10 * 3 / 10, 2, r"\text{ V}",
    [None, "this is the pd across the 5.0 Ω resistor", "this is the pd across the other two resistors", "assumed the full supply pd"],
    r"Total resistance \(= 10\ \Omega\), so \(I = 1.0\text{ A}\). Across \(3.0\ \Omega\): \(V = 3.0\text{ V}\).", diff=1,
    wrongvals={1: 5.0, 2: 7.0, 3: 10})

txt("P35-412", S, r"Four \(10\ \Omega\) resistors are available. Which arrangement gives a total resistance of \(25\ \Omega\)?",
    ["all four in series", "two in series, connected in series with two in parallel", "two in parallel, connected in parallel with two in series", "all four in parallel"], "B",
    ["gives 40 Ω", None, r"gives \(5 \parallel 20 = 4\ \Omega\)", "gives 2.5 Ω"],
    r"\(10 + 10 + (10 \parallel 10) = 20 + 5 = 25\ \Omega\).", diff=2)
assert abs(20 + par(10, 10) - 25) < 1e-9 and abs(par(5, 20) - 4) < 1e-9

# ================================================================== 3.5.1.5 Potential divider
S = "3.5.1.5"
pd1 = D.circuit(loop([("batt", "9.0 V")], [("res", "1.0 kΩ"), ("res", "2.0 kΩ")], None, None, y1=200) +
                [("wire", 320, 120, 360, 120), ("wire", 320, 200, 360, 200), ("text", 374, 124, "Vout", "start"), ("dot", 320, 120), ("dot", 320, 200)],
                w=420, h=230, desc="9.0 V battery across 1.0 kΩ (upper) and 2.0 kΩ (lower) resistors in series; Vout is taken across the 2.0 kΩ resistor")
num("P35-501", S, "The battery has negligible internal resistance.<br>" + pd1 + "<br>What is Vout?",
    [3.0, 4.5, 6.0, 9.0], 9.0 * 2 / 3, 2, r"\text{ V}",
    ["this is the pd across the 1.0 kΩ resistor", "assumed the pd splits equally", None, "assumed the full supply pd"],
    r"The pd divides in proportion to resistance: \(V_{\text{out}} = 9.0 \times \dfrac{2.0}{3.0} = 6.0\text{ V}\).", diff=1,
    wrongvals={0: 3.0, 1: 4.5, 3: 9.0})

txt("P35-502", S, "A potential divider is made from an LDR in series with a fixed resistor, across a battery. The output is taken across the fixed resistor. The light falling on the LDR gets brighter. What happens to the output pd?",
    ["It decreases, because the LDR's resistance increases.", "It increases, because the LDR's resistance decreases.", "It decreases, because the LDR's resistance decreases.", "It doesn't change, because the supply pd is fixed."], "B",
    ["an LDR's resistance falls in brighter light", None, "with less resistance in the LDR, the fixed resistor takes a larger share", "the share of the pd changes even though the total is fixed"],
    "Brighter light lowers the LDR's resistance, so the fixed resistor gets a larger share of the supply pd.", diff=2)

txt("P35-503", S, r"An NTC thermistor (\(10\text{ k}\Omega\) at \(25^\circ\text{C}\)) and a fixed \(5.0\text{ k}\Omega\) resistor are in series across a \(6.0\text{ V}\) supply. Which row gives the pd across the thermistor at \(25^\circ\text{C}\), and how it changes as the temperature rises?",
    [r"\(2.0\text{ V}\); increases", r"\(4.0\text{ V}\); decreases", r"\(4.0\text{ V}\); increases", r"\(2.0\text{ V}\); decreases"], "B",
    ["this is the pd across the fixed resistor, and the trend is wrong", None, "an NTC thermistor's resistance falls as it warms", "this is the pd across the fixed resistor"],
    r"\(V = 6.0 \times 10/15 = 4.0\text{ V}\). As temperature rises the thermistor's resistance falls, so its share of the pd decreases.", diff=2, ordered=True)

Rv = 10e3 * 10e3 / 20e3
num("P35-504", S, r"Two \(10\text{ k}\Omega\) resistors are in series across a \(12\text{ V}\) supply of negligible internal resistance. A voltmeter of resistance \(10\text{ k}\Omega\) is connected across one of the resistors. What does it read?",
    [2.4, 4.0, 6.0, 8.0], 12 * Rv / (Rv + 10e3), 2, r"\text{ V}",
    ["halved the combined resistance twice", None, "assumed an ideal voltmeter", "this is the pd across the other resistor"],
    r"Voltmeter in parallel with \(10\text{ k}\Omega\): \(5.0\text{ k}\Omega\). The supply splits \(5 : 10\), so the reading is \(12 \times 5/15 = 4.0\text{ V}\).", diff=3,
    wrongvals={0: 12 * 2.5 / 12.5, 2: 6.0, 3: 8.0})

txt("P35-505", S, r"A fixed \(2.0\text{ k}\Omega\) resistor and a variable resistor (\(0\) to \(4.0\text{ k}\Omega\)) are in series across a \(12\text{ V}\) supply. What is the range of the pd across the variable resistor?",
    [r"\(0\) to \(4.0\text{ V}\)", r"\(0\) to \(8.0\text{ V}\)", r"\(4.0\) to \(12\text{ V}\)", r"\(0\) to \(12\text{ V}\)"], "B",
    ["this is the fixed resistor's minimum share", None, "this is the range across the fixed resistor", "the fixed resistor always takes some of the pd"],
    r"At \(0\ \Omega\), the variable resistor has \(0\text{ V}\). At \(4.0\text{ k}\Omega\): \(12 \times 4/6 = 8.0\text{ V}\).", diff=2, ordered=True)

Rf = 2.0 * 5.0e3 / (6.0 - 2.0)
num("P35-506", S, r"An LDR has a resistance of \(5.0\text{ k}\Omega\) in the dark. It is in series with a fixed resistor R across a \(6.0\text{ V}\) supply. The pd across R must be \(2.0\text{ V}\) in the dark. What should R be?",
    [1.7e3, 2.5e3, 10e3, 15e3], Rf, 2, r"\ \Omega",
    ["took R as a third of the LDR's resistance", None, "swapped the roles: put 2.0 V across the LDR", "used R = 6.0 × 5.0/2.0"],
    r"\(\dfrac{R}{R + 5.0\text{ k}\Omega} \times 6.0 = 2.0 \Rightarrow 3R = R + 5.0\text{ k}\Omega \Rightarrow R = 2.5\text{ k}\Omega\).", diff=2,
    wrongvals={0: 5.0e3 / 3, 2: 5.0e3 * 4.0 / 2.0, 3: 6.0 * 5.0e3 / 2.0})
PQ[-1]["why"][0] = "took R as a third of the LDR's resistance"

Rl = 1.2e3 * (9.0 - 6.0) / 6.0
num("P35-507", S, r"An LDR and a fixed \(1.2\text{ k}\Omega\) resistor are in series across a \(9.0\text{ V}\) supply, with a voltmeter across the fixed resistor. What is the LDR's resistance when the voltmeter reads \(6.0\text{ V}\)?",
    [0.6e3, 1.2e3, 1.8e3, 2.4e3], Rl, 2, r"\ \Omega",
    [None, "assumed equal shares", "used 9.0/6.0 × 1.2 kΩ", "this would give 3.0 V across the fixed resistor"],
    r"The LDR has \(3.0\text{ V}\) and the resistor \(6.0\text{ V}\). Same current, so \(R_{\text{LDR}} = 1.2 \times 3.0/6.0 = 0.60\text{ k}\Omega\).", diff=2,
    wrongvals={1: 1.2e3, 2: 9.0 / 6.0 * 1.2e3, 3: 2.4e3})

txt("P35-509", S, "In a potential divider of two resistors across a fixed supply, both resistances are doubled. What happens to the output pd across one of them?",
    ["It doubles.", "It halves.", "It stays the same.", "It quadruples."], "C",
    ["the share depends only on the ratio", "the ratio is unchanged", None, "the ratio is unchanged"],
    r"\(V_{\text{out}} = V_{\text{in}} \times R_2/(R_1 + R_2)\) depends only on the ratio, which is unchanged. (The current halves.)", diff=1)

th_g = graph([[(10, 4.4), (20, 3.4), (30, 2.6), (40, 2.0), (50, 1.55), (60, 1.2), (70, 0.95), (80, 0.75)]], "temperature / °C", "resistance / kΩ", 85, 5, [10, 20, 30, 40, 50, 60, 70, 80], [0, 1, 2, 3, 4, 5], xmin=0)
txt("P35-510", S, r"A thermistor with the resistance–temperature graph shown is in series with a fixed \(2.0\text{ k}\Omega\) resistor across a \(6.0\text{ V}\) supply.<br>" + th_g + r"<br>At what temperature is the pd across the thermistor \(3.0\text{ V}\)?",
    [r"\(20^\circ\text{C}\)", r"\(30^\circ\text{C}\)", r"\(40^\circ\text{C}\)", r"\(60^\circ\text{C}\)"], "C",
    ["the thermistor would have about 3.8 V", "the thermistor would have about 3.4 V", None, "the thermistor would have about 2.2 V"],
    r"Half the supply pd means equal resistances: the thermistor must be \(2.0\text{ k}\Omega\), which the graph gives at \(40^\circ\text{C}\).", kind="graph", diff=3, ordered=True)
for T, R in [(20, 3.4), (30, 2.6), (60, 1.2)]:
    pass
assert abs(6 * 3.4 / 5.4 - 3.8) < 0.05 and abs(6 * 2.6 / 4.6 - 3.4) < 0.05 and abs(6 * 1.2 / 3.2 - 2.2) < 0.05

txt("P35-511", S, "An NTC thermistor and a fixed resistor form a potential divider across a battery. Which arrangement gives an output pd that INCREASES as the temperature rises?",
    ["output across the thermistor", "output across the fixed resistor", "output across the battery", "either resistor; the output doesn't depend on temperature"], "B",
    ["the thermistor's share falls as its resistance falls", None, "that is fixed", "the thermistor's resistance changes with temperature"],
    "As temperature rises the thermistor's resistance falls, so the fixed resistor's share of the pd rises.", diff=2)

I12 = 6.0 / 800
num("P35-512", S, r"Resistors of \(470\ \Omega\) and \(330\ \Omega\) are in series across a \(6.0\text{ V}\) supply of negligible internal resistance. What is the pd across the \(470\ \Omega\) resistor?",
    [2.48, 3.00, 3.53, 8.55], I12 * 470, 3, r"\text{ V}",
    ["this is the pd across the 330 Ω resistor", "assumed equal shares", None, "used 6.0 × 470/330"],
    r"\(I = 6.0/800 = 7.5\text{ mA}\). \(V = 7.5 \times 10^{-3} \times 470 = 3.53\text{ V}\).", diff=1,
    wrongvals={0: I12 * 330, 1: 3.0, 3: 6 * 470 / 330})

# ================================================================== 3.5.1.6 Electromotive force and internal resistance
S = "3.5.1.6"
num("P35-601", S, r"A battery of emf \(6.0\text{ V}\) and internal resistance \(0.50\ \Omega\) delivers a current of \(2.0\text{ A}\). What is the terminal pd?",
    [5.0, 6.0, 7.0, 12], 6.0 - 2.0 * 0.50, 2, r"\text{ V}",
    [None, "ignored the internal resistance", "added the lost volts", "multiplied the emf by the current"],
    r"\(V = \varepsilon - Ir = 6.0 - 2.0 \times 0.50 = 5.0\text{ V}\).", diff=1,
    wrongvals={1: 6.0, 2: 7.0, 3: 6.0 * 2.0})

num("P35-602", S, r"A cell of emf \(1.5\text{ V}\) drives a current of \(0.30\text{ A}\) through a \(4.0\ \Omega\) resistor. What is the internal resistance of the cell?",
    [1.0, 4.0, 5.0, 5.5], 1.5 / 0.30 - 4.0, 2, r"\ \Omega",
    [None, "this is the external resistance", "this is the total resistance", "added the emf to the external resistance"],
    r"\(\varepsilon = I(R + r)\): \(1.5 = 0.30(4.0 + r)\), so \(R + r = 5.0\ \Omega\) and \(r = 1.0\ \Omega\).", diff=1,
    wrongvals={1: 4.0, 2: 5.0, 3: 4.0 + 1.5})

vi = graph([[(0, 9.0), (2.5, 4.0)]], "current / A", "terminal pd / V", 2.8, 10, [0, 0.5, 1.0, 1.5, 2.0, 2.5], [0, 2, 4, 6, 8, 10])
txt("P35-603", S, "The graph shows how the terminal pd of a battery varies with the current it supplies.<br>" + vi + "<br>Which row gives the emf and internal resistance?",
    [r"emf \(9.0\text{ V}\); \(r = 0.50\ \Omega\)", r"emf \(9.0\text{ V}\); \(r = 2.0\ \Omega\)", r"emf \(4.0\text{ V}\); \(r = 2.0\ \Omega\)", r"emf \(9.0\text{ V}\); \(r = 3.6\ \Omega\)"], "B",
    ["inverted the gradient", None, "read the emf from the wrong end of the line", "divided the emf by the largest current shown"],
    r"Emf \(=\) intercept on the pd axis \(= 9.0\text{ V}\). Internal resistance \(=\) −gradient \(= (9.0 - 4.0)/2.5 = 2.0\ \Omega\).", kind="graph", diff=2, ordered=True)

txt("P35-604", S, "What is meant by the emf of a battery?",
    ["the pd across its terminals when it supplies a current", "the energy transferred to electrical energy per unit charge passing through it", "the maximum current it can supply", "the work done per unit charge in driving charge through an external resistor"], "B",
    ["that is the terminal pd, which is less than the emf", None, "emf is not a current", "that defines the pd across the resistor"],
    r"\(\varepsilon = E/Q\): the energy converted into electrical energy per coulomb of charge passing through the source.", kind="recall", diff=1)

num("P35-605", S, r"A battery of emf \(12\text{ V}\) and internal resistance \(2.0\ \Omega\) is connected to a \(4.0\ \Omega\) resistor. What power is dissipated in the resistor?",
    [8.0, 16, 24, 36], (12 / 6) ** 2 * 4, 2, U["W"],
    ["this is the power in the internal resistance", None, "this is the total power", "ignored the internal resistance"],
    r"\(I = 12/(4.0 + 2.0) = 2.0\text{ A}\). \(P = I^2R = 4.0 \times 4.0 = 16\text{ W}\).", diff=2,
    wrongvals={0: 4 * 2, 2: 2 * 12, 3: 12 ** 2 / 4})

num("P35-606", S, r"Two identical cells, each of emf \(1.5\text{ V}\) and internal resistance \(1.0\ \Omega\), are connected in parallel to a \(2.5\ \Omega\) resistor. What is the current in the resistor?",
    [0.43, 0.50, 0.60, 0.67], 1.5 / (2.5 + 0.5), 2, r"\text{ A}",
    ["used the internal resistance of one cell", None, "ignored the internal resistance", "treated the cells as in series"],
    r"Identical cells in parallel: emf \(1.5\text{ V}\), internal resistance \(1.0 \parallel 1.0 = 0.50\ \Omega\). \(I = 1.5/(2.5 + 0.5) = 0.50\text{ A}\).", diff=3,
    wrongvals={0: 1.5 / 3.5, 2: 1.5 / 2.5, 3: 3.0 / 4.5})

txt("P35-607", S, "Why must a car battery have a very low internal resistance?",
    ["so that it stores more charge when it is full", "so that its terminal pd stays high when it starts the engine", "so that the current is small if its terminals are short-circuited", "so that its emf is larger"], "B",
    ["the charge a battery can store isn't set by its internal resistance", None, "a low internal resistance makes a short circuit more dangerous", "emf doesn't depend on internal resistance"],
    "The starter motor needs a current of around 100 A. A large internal resistance would waste most of the emf as lost volts.", diff=2)

txt("P35-608", S, "A battery with internal resistance is connected to a variable external resistor. As the external resistance is increased, what happens to the terminal pd?",
    ["It decreases towards zero.", "It increases towards the emf.", "It stays equal to the emf.", "It increases without limit."], "B",
    ["that happens as the external resistance decreases", None, "it is less than the emf whenever current flows", "it cannot exceed the emf"],
    r"\(V = \varepsilon - Ir\). A larger external resistance means a smaller current and fewer lost volts, so \(V\) rises towards \(\varepsilon\).", diff=1)

txt("P35-609", S, "In the practical to find the emf and internal resistance of a cell, why should the circuit be switched off between readings?",
    ["to let the ammeter and voltmeter readings return to zero", "to stop the cell heating up and its resistance changing", "to reduce the cell's emf", "to make the current larger when it is switched on again"], "B",
    ["meters don't need resetting", None, "the aim is to keep conditions steady", "not the reason"],
    "Large currents heat the cell, changing its internal resistance and so the results; switching off keeps conditions constant.", kind="practical", diff=2)

num("P35-610", S, r"A battery of emf \(9.0\text{ V}\) and internal resistance \(0.30\ \Omega\) is short-circuited by a thick copper wire of negligible resistance. What is the current?",
    [2.7, 9.0, 30, 300], 9.0 / 0.30, 2, r"\text{ A}",
    ["multiplied emf by r", "used r = 1 Ω", None, "power-of-ten slip"],
    r"With negligible external resistance, \(I = \varepsilon/r = 9.0/0.30 = 30\text{ A}\).", diff=1,
    wrongvals={0: 2.7, 1: 9.0, 3: 300})

num("P35-611", S, r"A battery of emf \(12\text{ V}\) and internal resistance \(0.50\ \Omega\) supplies a current of \(4.0\text{ A}\) for \(10\text{ minutes}\). How much energy is dissipated inside the battery?",
    [1.2e3, 4.8e3, 2.4e4, 2.9e4], 4.0 ** 2 * 0.5 * 600, 2, U["J"],
    ["used I instead of I²", None, "this is the energy delivered to the external circuit", "this is the total energy εIt"],
    r"\(E = I^2rt = 16 \times 0.50 \times 600 = 4.8 \times 10^3\text{ J}\).", diff=2,
    wrongvals={0: 4.0 * 0.5 * 600, 3: 12 * 4 * 600})
PQ[-1]["why"] = ["used I instead of I²", None, "this is the energy delivered to the external circuit", "this is the total energy, εIt"]
assert abs(12 * 4 * 600 - 4.8e3 - 2.4e4) < 1

txt("P35-612", S, r"A battery drives a current of \(1.5\text{ A}\) through a \(2.0\ \Omega\) resistor, and \(0.75\text{ A}\) through a \(5.0\ \Omega\) resistor. Which row gives its emf and internal resistance?",
    [r"emf \(3.0\text{ V}\); \(r = 0\)", r"emf \(4.5\text{ V}\); \(r = 1.0\ \Omega\)", r"emf \(4.5\text{ V}\); \(r = 2.0\ \Omega\)", r"emf \(3.75\text{ V}\); \(r = 0.5\ \Omega\)"], "B",
    ["ignored internal resistance; the two readings would then give different emfs", None, "this doesn't fit both readings", "took the larger terminal pd (0.75 A × 5.0 Ω) as the emf"],
    r"\(\varepsilon = 1.5(2.0 + r) = 0.75(5.0 + r)\). So \(3.0 + 1.5r = 3.75 + 0.75r\), giving \(r = 1.0\ \Omega\) and \(\varepsilon = 4.5\text{ V}\).", diff=3, ordered=True)
assert abs(1.5 * (2 + 1) - 4.5) < 1e-9 and abs(0.75 * (5 + 1) - 4.5) < 1e-9
