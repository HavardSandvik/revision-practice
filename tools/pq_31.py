# 3.1 Measurements and their errors. Loaded by physics_questions.py (shares num, txt, fmt, graph, U, PQ).
e_ = 1.60e-19

# ================================================================== 3.1.1 SI units and their prefixes
S = "3.1.1"
txt("P31-101", S, "Which row contains only SI base units?",
    ["A, kg, K, mol", "A, kg, N, s", "C, K, m, s", "J, kg, m, s"], "A",
    [None, "the newton is a derived unit", "the coulomb is derived (A s)", "the joule is derived"],
    "The base units used at A-level are kg, m, s, A, K and mol. N, C and J are all derived from them.", kind="recall", diff=1)

txt("P31-102", S, "What are the SI base units of potential difference?",
    [r"\(\text{kg m}^2\text{ s}^{-2}\text{ A}^{-1}\)", r"\(\text{kg m}^2\text{ s}^{-3}\text{ A}^{-1}\)", r"\(\text{kg m s}^{-2}\text{ A}^{-1}\)", r"\(\text{kg m}^2\text{ s}^{-1}\text{ A}^{-1}\)"], "B",
    ["divided joules by amperes instead of coulombs (A s)", None, "used newtons instead of joules", "lost two powers of seconds"],
    r"\(V = W/Q\). \(\text{J} = \text{kg m}^2\text{ s}^{-2}\) and \(\text{C} = \text{A s}\), so \(\text{V} = \text{kg m}^2\text{ s}^{-3}\text{ A}^{-1}\).", kind="recall", diff=2, ordered=False)

txt("P31-103", S, "What are the SI base units of resistivity?",
    [r"\(\text{kg m}^2\text{ s}^{-3}\text{ A}^{-2}\)", r"\(\text{kg m}^3\text{ s}^{-3}\text{ A}^{-2}\)", r"\(\text{kg m}^3\text{ s}^{-3}\text{ A}^{-1}\)", r"\(\text{kg m s}^{-3}\text{ A}^{-2}\)"], "B",
    ["these are the units of resistance (Ω), not resistivity (Ω m)", None, "divided volts by amperes only once", "divided by metres instead of multiplying"],
    r"\(\Omega = \text{V A}^{-1} = \text{kg m}^2\text{ s}^{-3}\text{ A}^{-2}\). Resistivity is in \(\Omega\text{ m}\): \(\text{kg m}^3\text{ s}^{-3}\text{ A}^{-2}\).", kind="recall", diff=3, ordered=False)

num("P31-104", S, r"An X-ray photon has an energy of \(3.2\text{ keV}\). What is this energy in joules?",
    [5.1e-19, 5.1e-16, 5.1e-13, 2.0e22], 3.2e3 * e_, 2, U["J"],
    ["left out the kilo", None, "used mega instead of kilo", "divided by e instead of multiplying"],
    r"\(1\text{ eV} = 1.60 \times 10^{-19}\text{ J}\), so \(3.2 \times 10^3 \times 1.60 \times 10^{-19} = 5.1 \times 10^{-16}\text{ J}\).", diff=1,
    wrongvals={0: 3.2 * e_, 2: 3.2e6 * e_, 3: 3.2e3 / e_})

num("P31-105", S, r"A \(2.5\text{ kW}\) heater is switched on for \(3.0\text{ hours}\). How much energy does it transfer, in joules?",
    [7.5, 2.7e4, 4.5e5, 2.7e7], 2.5e3 * 3 * 3600, 2, U["J"],
    ["this is the energy in kW h", "left out the kilo", "used minutes instead of seconds", None],
    r"\(E = Pt = 2500 \times 3.0 \times 3600 = 2.7 \times 10^7\text{ J}\) (that is \(7.5\text{ kW h}\)).", diff=1,
    wrongvals={0: 7.5, 1: 2.5 * 3 * 3600, 2: 2.5e3 * 3 * 60})

txt("P31-106", S, r"Which of the following is NOT equal to \(3.6 \times 10^{-4}\text{ m}^2\)?",
    [r"\(3.6\text{ cm}^2\)", r"\(360\text{ mm}^2\)", r"\(3.6 \times 10^{8}\ \mu\text{m}^2\)", r"\(3.6 \times 10^{-2}\text{ cm}^2\)"], "D",
    ["1 cm² = 10⁻⁴ m², so this is equal", "1 mm² = 10⁻⁶ m², so this is equal", "1 μm² = 10⁻¹² m², so this is equal", None],
    r"Square the prefix when converting areas: \(1\text{ cm}^2 = 10^{-4}\text{ m}^2\), \(1\text{ mm}^2 = 10^{-6}\text{ m}^2\), \(1\ \mu\text{m}^2 = 10^{-12}\text{ m}^2\). \(3.6 \times 10^{-2}\text{ cm}^2 = 3.6 \times 10^{-6}\text{ m}^2\).", diff=3, ordered=True)
assert abs(3.6 * 1e-4 - 3.6e-4) < 1e-18 and abs(360 * 1e-6 - 3.6e-4) < 1e-18 and abs(3.6e8 * 1e-12 - 3.6e-4) < 1e-18

num("P31-107", S, r"The density of aluminium is \(2.7\text{ g cm}^{-3}\). What is this in \(\text{kg m}^{-3}\)?",
    [2.7e-3, 2.7, 2.7e3, 2.7e6], 2.7e-3 / 1e-6, 2, U["rho"],
    ["divided by 1000 for grams but didn't convert the volume", "assumed no conversion is needed", None, "multiplied by 10⁶ without converting grams"],
    r"\(2.7\text{ g} = 2.7 \times 10^{-3}\text{ kg}\) and \(1\text{ cm}^3 = 10^{-6}\text{ m}^3\): \(2.7 \times 10^{-3} / 10^{-6} = 2.7 \times 10^{3}\text{ kg m}^{-3}\).", diff=1,
    wrongvals={0: 2.7e-3, 1: 2.7, 3: 2.7 * 1e6})

num("P31-108", S, r"The Young modulus of steel is \(200\text{ GPa}\). What is this in \(\text{N mm}^{-2}\)?",
    [2.0e2, 2.0e5, 2.0e8, 2.0e14], 200e9 / 1e6, 2, r"\text{ N mm}^{-2}",
    ["took 1 GPa to be 1 N mm⁻²", None, "divided by 10³ (mm) instead of 10⁶ (mm²)", "multiplied by 10³ instead of dividing by 10⁶"],
    r"\(1\text{ mm}^2 = 10^{-6}\text{ m}^2\), so \(1\text{ N mm}^{-2} = 10^6\text{ Pa}\). \(200 \times 10^9 / 10^6 = 2.0 \times 10^5\text{ N mm}^{-2}\).", diff=3,
    wrongvals={0: 200, 2: 200e9 / 1e3, 3: 200e9 * 1e3})

txt("P31-109", S, "Which pair of units are equivalent?",
    [r"\(\text{V A}\) and \(\text{J s}^{-1}\)", r"\(\Omega\) and \(\text{V A}\)", r"\(\text{C}\) and \(\text{A s}^{-1}\)", r"\(\text{W}\) and \(\text{J s}\)"], "A",
    [None, "Ω = V A⁻¹", "C = A s", "W = J s⁻¹"],
    r"Power \(P = IV\) has units \(\text{V A}\), and \(P = E/t\) has units \(\text{J s}^{-1}\). Both are the watt.", kind="recall", diff=1)

txt("P31-110", S, r"The drag force \(F\) on a small sphere moving slowly through a liquid is given by \(F = k r v\), where \(r\) is the radius and \(v\) the speed. What are the SI base units of \(k\)?",
    [r"\(\text{kg m s}^{-2}\)", r"\(\text{kg m}^{-1}\text{ s}^{-1}\)", r"\(\text{kg s}^{-1}\)", r"\(\text{kg m}^{-1}\text{ s}^{-2}\)"], "B",
    ["these are the units of F itself", None, "divided by v only, forgetting r", "divided by r² instead of r v"],
    r"\(k = F/(rv)\): \(\dfrac{\text{kg m s}^{-2}}{\text{m} \times \text{m s}^{-1}} = \text{kg m}^{-1}\text{ s}^{-1}\).", diff=3, ordered=False)

num("P31-111", S, r"What is the value of \(\dfrac{(4.0\ \mu\text{m}) \times (5.0\text{ mm})}{2.0\text{ nm}}\)?",
    [1.0e-2, 10, 1.0e4, 1.0e7], 4.0e-6 * 5.0e-3 / 2.0e-9, 2, U["m"],
    ["treated nano as 10⁻⁶", None, "treated micro as 10⁻³", "ignored the micro prefix"],
    r"\(\dfrac{(4.0 \times 10^{-6})(5.0 \times 10^{-3})}{2.0 \times 10^{-9}} = \dfrac{2.0 \times 10^{-8}}{2.0 \times 10^{-9}} = 10\text{ m}\).", diff=2,
    wrongvals={0: 4.0e-6 * 5.0e-3 / 2.0e-6, 2: 4.0e-3 * 5.0e-3 / 2.0e-9, 3: 4.0 * 5.0e-3 / 2.0e-9})

txt("P31-112", S, r"An electron is accelerated from rest through a potential difference of \(2.0\text{ kV}\). Which row gives its kinetic energy?",
    [r"\(2.0\text{ eV}\); \(3.2 \times 10^{-19}\text{ J}\)", r"\(2.0\text{ keV}\); \(3.2 \times 10^{-16}\text{ J}\)", r"\(2.0\text{ keV}\); \(1.25 \times 10^{22}\text{ J}\)", r"\(2.0\text{ MeV}\); \(3.2 \times 10^{-13}\text{ J}\)"], "B",
    ["ignored the kilo", None, "divided by e instead of multiplying", "used mega instead of kilo"],
    r"Energy \(= eV\): \(2.0\text{ keV} = 2.0 \times 10^3 \times 1.60 \times 10^{-19} = 3.2 \times 10^{-16}\text{ J}\).", diff=2, ordered=False)
assert abs(2e3 * e_ - 3.2e-16) < 1e-30 and abs(2e3 / e_ - 1.25e22) < 1e19

# ================================================================== 3.1.2 Limitation of physical measurements
S = "3.1.2"
txt("P31-201", S, "When the jaws of a micrometer are closed, it reads 0.02 mm. What type of error is this, and how should it be dealt with?",
    ["a random error; repeat readings and average", "a systematic error; subtract 0.02 mm from every reading", "a systematic error; take more readings and average", "a random error; recalibrate the micrometer"], "B",
    ["a zero error shifts every reading the same way", None, "averaging doesn't remove a systematic error", "it is systematic, and simply correcting readings removes it"],
    "A zero error shifts every reading by the same amount, so it is systematic. Averaging doesn't help; correct each reading by subtracting the zero reading.", diff=1)

txt("P31-202", S, r"Four students each make five measurements of \(g\). The accepted value is \(9.81\text{ m s}^{-2}\). Whose results are precise but not accurate?",
    [r"9.80, 9.82, 9.81, 9.79, 9.83", r"9.62, 9.61, 9.63, 9.62, 9.61", r"9.40, 10.2, 9.95, 9.60, 10.1", r"9.30, 10.5, 9.10, 10.8, 9.70"], "B",
    ["precise and accurate", None, "the mean is close to 9.81 but the spread is large: fairly accurate but not precise", "imprecise and not accurate"],
    "Precise means the readings agree closely with each other; accurate means close to the true value. The second set has a tiny spread but its mean (9.62) is far from 9.81.", diff=1, ordered=False)

num("P31-203", S, r"A length is measured as \(25.0\text{ cm}\) with a metre rule marked in millimetres. The reading at each end has an uncertainty of \(\pm 0.5\text{ mm}\). What is the percentage uncertainty in the length?",
    [0.2, 0.4, 2.0, 4.0], 100 * 1.0 / 250, 1, U["pc"],
    ["used the uncertainty of one end only", None, "took the length as 25 mm and used one end only", "slipped a power of ten"],
    r"Two readings, each \(\pm 0.5\text{ mm}\), give \(\pm 1\text{ mm}\) in total. \(1 / 250 = 0.4\%\).", diff=2,
    wrongvals={0: 100 * 0.5 / 250, 2: 100 * 0.5 / 25, 3: 100 * 1 / 25})

num("P31-204", S, r"A rectangle measures \(20.0 \pm 0.1\text{ cm}\) by \(5.0 \pm 0.1\text{ cm}\). What is the percentage uncertainty in its area?",
    [0.8, 2.0, 2.5, 5.0], 100 * (0.1 / 20 + 0.1 / 5.0), 2, U["pc"],
    ["added the absolute uncertainties and divided by the sum of the lengths", "used only the larger percentage uncertainty", None, "doubled the correct value"],
    r"For a product, add percentage uncertainties: \(0.5\% + 2.0\% = 2.5\%\).", diff=2,
    wrongvals={0: 100 * 0.2 / 25, 1: 100 * 0.1 / 5.0, 3: 200 * (0.1 / 20 + 0.1 / 5.0)})

num("P31-205", S, r"The radius of a sphere is measured with an uncertainty of \(\pm 2\%\). What is the percentage uncertainty in its calculated volume, \(V = \tfrac43 \pi r^3\)?",
    [2, 4, 6, 8], 3 * 2, 1, U["pc"],
    ["forgot that r is cubed", "multiplied by 2 instead of 3", None, "multiplied by 4 (from the 4/3)"],
    r"For a power, multiply the percentage uncertainty by the power: \(3 \times 2\% = 6\%\). Constants such as \(\tfrac43\pi\) have no uncertainty.", diff=1,
    wrongvals={0: 2, 1: 4, 3: 8})

num("P31-206", S, r"\(g\) is found from a pendulum using \(g = \dfrac{4\pi^2 L}{T^2}\). The percentage uncertainty in \(L\) is 0.5% and in \(T\) is 1.0%. What is the percentage uncertainty in \(g\)?",
    [1.25, 1.5, 2.5, 3.0], 0.5 + 2 * 1.0, 3, U["pc"],
    ["halved L's uncertainty as if it were square-rooted", "forgot to double T's uncertainty", None, "doubled both uncertainties"],
    r"Add percentage uncertainties, multiplying by the power: \(0.5 + 2 \times 1.0 = 2.5\%\). Dividing by \(T^2\) still adds its uncertainty.", diff=2,
    wrongvals={0: 0.25 + 1.0, 1: 1.5, 3: 3.0})

num("P31-207", S, r"A thermometer reads \(20.0 \pm 0.5^\circ\text{C}\) before heating and \(35.0 \pm 0.5^\circ\text{C}\) after. What is the percentage uncertainty in the temperature rise?",
    [1.4, 3.3, 6.7, 13], 100 * 1.0 / 15.0, 2, U["pc"],
    ["divided 0.5 °C by the final reading, 35 °C", "used the uncertainty of one reading only", None, "counted each reading's uncertainty twice"],
    r"For a difference, add absolute uncertainties: \(15.0 \pm 1.0^\circ\text{C}\). \(1.0/15.0 = 6.7\%\). A small difference between two large readings has a large percentage uncertainty.", diff=3,
    wrongvals={0: 100 * 0.5 / 35, 1: 100 * 0.5 / 15, 3: 100 * 2.0 / 15})

txt("P31-208", S, r"A student times four swings of a pendulum: 2.34 s, 2.38 s, 2.31 s and 2.37 s. Which gives the mean time and its uncertainty, taking the uncertainty as half the range?",
    [r"\(2.35 \pm 0.01\text{ s}\)", r"\(2.35 \pm 0.02\text{ s}\)", r"\(2.35 \pm 0.04\text{ s}\)", r"\(2.35 \pm 0.07\text{ s}\)"], "C",
    ["this is the resolution of the stopwatch, not the spread", "used a quarter of the range", None, "used the full range"],
    r"Mean \(= 9.40/4 = 2.35\text{ s}\). Range \(= 2.38 - 2.31 = 0.07\text{ s}\); half of it is \(0.035 \approx 0.04\text{ s}\).", diff=2, ordered=True)
assert abs(sum([2.34, 2.38, 2.31, 2.37]) / 4 - 2.35) < 1e-9

eb = graph([[(0, 0.2), (5, 10.2)], [(0, -1.0), (5, 11.0)], [(0, 1.4), (5, 9.4)]], "x / cm", "y / N", 6.4, 12, [0, 1, 2, 3, 4, 5], [-2, 0, 2, 4, 6, 8, 10, 12],
           dashed=(1, 2), ebars=[(1, 2.2, 0.8), (2, 4.2, 0.8), (3, 6.2, 0.8), (4, 8.2, 0.8), (5, 10.2, 0.8)], labels=[(5.75, 11.2, "steepest"), (5.8, 9.0, "shallowest")], ymin=-2, w=380, h=270)
best = (10.2 - 0.2) / 5; steep = (11.0 + 1.0) / 5; shallow = (9.4 - 1.4) / 5
unc = max(steep - best, best - shallow) / best * 100
num("P31-209", S, "The graph shows results with error bars, the line of best fit (solid) and the steepest and shallowest lines that pass through all the error bars (dashed).<br>" + eb + "<br>What is the percentage uncertainty in the gradient?",
    [10, 20, 40, 120], unc, 2, U["pc"],
    ["halved the uncertainty", None, "used the difference between the steepest and shallowest gradients", "divided the steepest gradient by the best gradient"],
    r"Best gradient \(= (10.2 - 0.2)/5 = 2.0\text{ N cm}^{-1}\). Steepest \(= (11.0 - (-1.0))/5 = 2.4\); shallowest \(= (9.4 - 1.4)/5 = 1.6\). Uncertainty \(= 0.4\), which is \(0.4/2.0 = 20\%\).", kind="graph", diff=2,
    wrongvals={0: unc / 2, 2: (steep - shallow) / best * 100, 3: steep / best * 100})

txt("P31-210", S, "A graph of extension against load for a spring should pass through the origin, but the line of best fit has an intercept of +2 mm on the extension axis. What is the most likely explanation?",
    ["a random error in each of the extension readings", "a mistake in measuring the original length of the spring", "the spring has gone past its limit of proportionality", "each mass was 5% heavier than labelled"], "B",
    ["random errors scatter points about the line; they don't shift the whole line", None, "that would curve the graph, not shift it", "a proportional error in the load changes the gradient; it doesn't add a constant"],
    "A constant offset in every reading shifts the whole line, which is the signature of a systematic error such as a zero error in the starting length.", diff=2)

txt("P31-211", S, r"A wire's diameter is measured as \(1.25\text{ mm}\) with a micrometer. Its cross-sectional area is calculated using \(A = \pi d^2/4\). Which value is given to an appropriate number of significant figures?",
    [r"\(1.2272\text{ mm}^2\)", r"\(1.23\text{ mm}^2\)", r"\(1.2\text{ mm}^2\)", r"\(1\text{ mm}^2\)"], "B",
    ["too many significant figures for a 3 s.f. measurement", None, "drops a significant figure the data supports", "far too few significant figures"],
    r"\(\pi (1.25)^2 / 4 = 1.227\text{ mm}^2\). The data has 3 significant figures, so give \(1.23\text{ mm}^2\).", diff=1, ordered=True)
assert abs(pi * 1.25 ** 2 / 4 - 1.2272) < 1e-3

txt("P31-212", S, "A second group uses the same method but different equipment and gets the same result as the first group. Which term describes this?",
    ["accurate", "repeatable", "reproducible", "precise"], "C",
    ["accuracy is about closeness to the true value", "repeatable means the same person, method and equipment", None, "precision is about the spread of repeated readings"],
    "Reproducible: the same result is obtained by a different person, or with different equipment or technique. Repeatable: the same experimenter with the same method and equipment.", kind="recall", diff=2)

# ================================================================== 3.1.3 Estimation of physical quantities
S = "3.1.3"
def est(id, q, options_pow, ans_pow, unit, value, why, solution, diff=2):
    """Order-of-magnitude question; options are powers of ten. Checks the estimate's nearest power."""
    assert round(math.log10(value)) == ans_pow, f"{id}: estimate {value} rounds to 10^{round(math.log10(value))}"
    opts = [rf"\(10^{{{p}}}{unit}\)" for p in options_pow]
    why = [None if p == ans_pow else f"{'too small' if p < ans_pow else 'too large'} by a factor of about {10 ** abs(p - ans_pow):,}" for p in options_pow]
    txt(id, S, q, opts, "ABCD"[options_pow.index(ans_pow)], why, solution, kind="estimate", diff=diff, ordered=True)

est("P31-301", "What is the order of magnitude of the mass of air in a typical school classroom?", [2, 4, 6, 8], 2, r"\text{ kg}", 10 * 8 * 3 * 1.2,
    ["about a bucket of air", None, "would need a hall the size of a stadium", "far too large"],
    r"A classroom is roughly \(10 \times 8 \times 3 = 240\text{ m}^3\), and air has density about \(1.2\text{ kg m}^{-3}\): about \(300\text{ kg}\), so \(10^2\text{ kg}\).", diff=2)
est("P31-302", "What is the order of magnitude of the gravitational potential energy gained by an adult walking up one flight of stairs?", [-3, -1, 1, 3], 3, r"\text{ J}", 70 * 9.81 * 3,
    ["far too small", None, "would need a climb of about 150 m", "far too large"],
    r"\(mgh \approx 70 \times 9.8 \times 3 \approx 2 \times 10^3\text{ J}\), so \(10^3\text{ J}\).", diff=1)
est("P31-303", "What is the order of magnitude of the number of times a human heart beats in a lifetime?", [5, 7, 9, 11], 9, "", 70 * 60 * 24 * 365 * 80,
    ["would be about 3 years of beats", None, "too many by a factor of about 100", "far too many"],
    r"About \(70\text{ beats min}^{-1}\) for 80 years: \(70 \times 60 \times 24 \times 365 \times 80 \approx 3 \times 10^9\), so \(10^9\).", diff=2)
est("P31-304", r"Light travels at \(3.0 \times 10^8\text{ m s}^{-1}\). What is the order of magnitude of the time light takes to reach the Earth from the Sun?", [3, 5, 7, 9], 3, r"\text{ s}", 1.5e11 / 3e8,
    ["far too short", "about 10 s: too short", None, "more than a day: too long"],
    r"The Sun is about \(1.5 \times 10^{11}\text{ m}\) away: \(1.5 \times 10^{11} / 3.0 \times 10^8 = 500\text{ s}\), nearest \(10^3\text{ s}\) (about 8 minutes).", diff=2)
est("P31-305", "What is the order of magnitude of the pressure exerted on the floor by an adult standing on both feet?", [0, 2, 4, 6], 4, r"\text{ Pa}", 700 / 0.03,
    ["far too small", None, "would need the weight on a pin-sized area", "far too large"],
    r"Weight about \(700\text{ N}\) over two feet of total area about \(0.03\text{ m}^2\): about \(2 \times 10^4\text{ Pa}\), so \(10^4\text{ Pa}\).", diff=2)
est("P31-306", "The density of the human body is close to that of water. What is the order of magnitude of the volume of an adult?", [-1, 1, 3, 5], -1, r"\text{ m}^3", 70 / 1000,
    ["about a litre: far too small", None, "about a small room", "far too large"],
    r"\(V = m/\rho \approx 70 / 1000 = 0.07\text{ m}^3\), nearest \(10^{-1}\text{ m}^3\).", diff=2)
est("P31-307", r"A phone battery has an emf of \(3.7\text{ V}\) and a capacity of \(2000\text{ mA h}\). What is the order of magnitude of the energy it stores?", [0, 2, 4, 6], 4, r"\text{ J}", 3.7 * 2.0 * 3600,
    ["forgot to convert hours to seconds", None, "treated mA h as A h", "far too large"],
    r"Charge \(= 2.0\text{ A} \times 3600\text{ s} = 7200\text{ C}\). Energy \(= QV \approx 7200 \times 3.7 \approx 2.7 \times 10^4\text{ J}\), so \(10^4\text{ J}\).", diff=2)
est("P31-308", "A raindrop has a radius of about 1 mm. What is the order of magnitude of its mass?", [-11, -9, -7, -5], -5, r"\text{ kg}", 4 / 3 * pi * 1e-3 ** 3 * 1000,
    ["used the volume in m³ without multiplying by the density", None, "treated the radius as 1 cm and more", "far too large"],
    r"\(V = \tfrac43 \pi (10^{-3})^3 \approx 4 \times 10^{-9}\text{ m}^3\), mass \(\approx 4 \times 10^{-6}\text{ kg}\), nearest \(10^{-5}\text{ kg}\).", diff=3)
est("P31-309", r"Atoms are about \(10^{-10}\text{ m}\) across. What is the order of magnitude of the number of atoms in a line 1 cm long?", [2, 4, 6, 8], 8, "", 1e-2 / 1e-10,
    ["far too few", "used 1 mm... too few", None, "used 1 m instead of 1 cm"],
    r"\(10^{-2} / 10^{-10} = 10^8\).", diff=1)
est("P31-310", "An adult eats food containing about 10 MJ of energy per day. What is the order of magnitude of the average power this represents?", [2, 4, 6, 8], 2, r"\text{ W}", 10e6 / (24 * 3600),
    ["far too small", None, "forgot to convert the day into seconds properly", "far too large"],
    r"\(10^7\text{ J} / 8.6 \times 10^4\text{ s} \approx 120\text{ W}\), so \(10^2\text{ W}\).", diff=2)
est("P31-311", r"A kettle rated at \(3\text{ kW}\) runs on the \(230\text{ V}\) mains. What is the order of magnitude of the current?", [-3, -1, 1, 3], 1, r"\text{ A}", 3000 / 230,
    ["far too small", None, "forgot the kilo... too large", "far too large"],
    r"\(I = P/V = 3000/230 \approx 13\text{ A}\), so \(10^1\text{ A}\).", diff=1)
est("P31-312", "What is the order of magnitude of the momentum of an adult cycling at a steady speed?", [-3, -1, 1, 3], 3, r"\text{ kg m s}^{-1}", 85 * 7,
    ["far too small", None, "would need a car at motorway speed", "far too large"],
    r"Rider plus bicycle about \(85\text{ kg}\) at about \(7\text{ m s}^{-1}\): about \(600\text{ kg m s}^{-1}\), nearest \(10^3\).", diff=2)

