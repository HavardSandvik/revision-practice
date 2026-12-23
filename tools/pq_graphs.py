# Graph and ratio questions for every section, added after the comparison with real AQA papers (Dec 2026) found too few
# of both, and ours easier. Runs after the section files, so ids continue from theirs. Working names start with "_".
import diagrams as D
_say = lambda svg, t: _re.sub(r"(; lines: [^<]*)?</desc>", lambda m: ". " + t + "</desc>", svg, count=1)  # describes the shape in words (replaces a sketch's few sample points)
_smooth = lambda pts, n=12: [(round(b[0] + (c[0] - b[0]) * k / n, 3), round(0.5 * (2 * b[1] + (c[1] - a[1]) * (u := k / n) + (2 * a[1] - 5 * b[1] + 4 * c[1] - d[1]) * u * u + (3 * b[1] - a[1] - 3 * c[1] + d[1]) * u ** 3), 4))
                             for a, b, c, d in zip([pts[0]] + pts[:-2], pts[:-1], pts[1:], pts[2:] + [pts[-1]]) for k in range(n)] + [pts[-1]]
_mini = lambda pts, y="v", x="t": D.mini_graph([pts] if isinstance(pts[0], tuple) else pts, x, y, zero_mid=False)

# ================================================================== 3.1
S = "3.1.1"
word("P31-117", r"The drag force \(F\) on a car is measured at several speeds \(v\). A graph of \(F\) against \(v^2\) is a straight line through the origin. What are the SI base units of the gradient?",
     r"\(\text{kg m}^{-1}\)", [(r"\(\text{kg s}^{-1}\)", "this is the unit of F/v, not F/v²"), (r"\(\text{kg m}^{-3}\)", "this is the unit of density; the gradient also includes an area"),
     (r"\(\text{kg m}^{3}\text{ s}^{-4}\)", "multiplied F by v² instead of dividing")],
     r"Gradient \(= \dfrac{F}{v^2}\), with units \(\dfrac{\text{kg m s}^{-2}}{\text{m}^2\text{ s}^{-2}} = \text{kg m}^{-1}\).")

S = "3.1.2"
_g = graph([[(0, 0.2), (1.0, 1.2)]], "length / m", "pd / V", 1.05, 1.4, [0, 0.2, 0.4, 0.6, 0.8, 1.0], [0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4], points=[(0.2, 0.4), (0.4, 0.6), (0.6, 0.8), (0.8, 1.0), (1.0, 1.2)])
word("P31-217", r"A student measures the pd across different lengths of a uniform wire carrying a constant current. The graph shows the results.<br>" + _g + r"<br>The pd should be directly proportional to the length. Which row describes the error in the pd readings and its effect on the gradient?",
     "systematic error; gradient unaffected", [("random error; gradient unaffected", "a random error would scatter the points about the line, not shift them all by the same amount"),
     ("random error; gradient too large", "the points aren't scattered, and a constant shift doesn't change the gradient"), ("systematic error; gradient too large", "every reading is 0.2 V too high, so the line shifts up without getting steeper")],
     r"Every pd is ~0.2 V~ too high, for example because the voltmeter has a zero error. This is a systematic error. It moves the whole line up and leaves the gradient the same.", kind="practical")
word("P31-218", r"The density of a cylindrical wire is found from its mass, length and diameter. The percentage uncertainty in the mass is \(u\), in the length \(u\), and in the diameter \(2u\). What is the percentage uncertainty in the density?",
     r"\(6u\)", [(r"\(2u\)", "left out the uncertainty in the diameter"), (r"\(4u\)", "added the uncertainty in the diameter only once, but the volume depends on d²"), (r"\(8u\)", "doubled all three uncertainties; only the diameter is squared")],
     r"\(\rho = \dfrac{4m}{\pi d^2 l}\), so the percentage uncertainty is \(u + u + 2 \times 2u = 6u\).", pos="C")

# ================================================================== 3.2
S = "3.2.1.1"
_N = [("P", 4, 5), ("Q", 6, 8), ("R", 8, 8), ("S", 10, 12)]
_g = graph([], "proton number Z", "neutron number N", 12, 14, [0, 2, 4, 6, 8, 10, 12], [0, 2, 4, 6, 8, 10, 12, 14], points=[(z, n) for _, z, n in _N], labels=[(z + 0.35, n + 0.35, s) for s, z, n in _N]).replace(", straight lines joining: ", "")
assert max(_N, key=lambda t: t[1] / (t[1] + t[2]))[0] == "R"
word("P32-117", "The graph shows the proton number and neutron number of four nuclei, P, Q, R and S.<br>" + _g + "<br>Which nucleus has the greatest specific charge?",
     "R", [("P", "it has the smallest mass, but the specific charge depends on charge divided by mass"), ("Q", "it has the largest ratio of neutrons to protons, so the smallest specific charge"), ("S", "it has the greatest charge, but also the greatest mass")],
     r"Specific charge is proportional to \(\dfrac{Z}{Z+N}\). For P this is \(\frac49 = 0.44\), for Q \(\frac{6}{14} = 0.43\), for R \(\frac{8}{16} = 0.50\) and for S \(\frac{10}{22} = 0.45\).", pos="C", kind="graph")
calc("P32-118", r"An atom loses two electrons to form ion X. An atom of another isotope of the same element, with 10% more nucleons, loses three electrons to form ion Y. What is \(\dfrac{\text{specific charge of Y}}{\text{specific charge of X}}\)?",
     1.5 / 1.1, 3, "", [(1.1 / 1.5, "found X ÷ Y instead of Y ÷ X"), (1.5, "ignored the difference in mass"), (1.65, "multiplied by the mass ratio instead of dividing")],
     r"The charge ratio is \(\frac32\) and the mass ratio is \(1.1\), so the specific charge ratio is \(\dfrac{1.5}{1.1} = 1.36\).")

S = "3.2.1.2"
_c = [(92, 146, "P"), (90, 144, "Q"), (91, 143, "R"), (92, 142, "S")]
_g = graph([[(a, b) for a, b, _ in _c]], "proton number Z", "neutron number N", 94, 148, [88, 89, 90, 91, 92, 93, 94], [140, 142, 144, 146, 148], xmin=88, ymin=140, points=[(a, b) for a, b, _ in _c], labels=[(92.2, 146.3, "P"), (89.5, 144.3, "Q"), (90.6, 142.3, "R"), (92.2, 141.5, "S")])
word("P32-216", r"The graph shows a series of three decays: P to Q, Q to R, and R to S.<br>" + _g + "<br>Which row is correct?",
     "Q to R: β⁻ decay; P and S are isotopes of the same element", [("Q to R: α decay; P and S are isotopes of the same element", "in α decay the proton and neutron numbers both fall by 2; here the proton number rises by 1 and the neutron number falls by 1"),
     ("Q to R: β⁻ decay; P and S have the same nucleon number", "P has 238 nucleons and S has 234"), ("Q to R: α decay; P and S have the same nucleon number", "the proton number rises by 1 and the neutron number falls by 1 from Q to R, which is β⁻ decay; P has 238 nucleons and S has 234")],
     r"From Q to R the proton number rises by 1 and the neutron number falls by 1: a neutron changes into a proton in β⁻ decay. P and S both have 92 protons, so they are isotopes of the same element. Their nucleon numbers are 238 and 234.", kind="graph")

S = "3.2.1.3"
calc("P32-316", r"Laser X emits light of wavelength ~450 nm~ with power \(P\). Laser Y emits light of wavelength ~675 nm~ with power \(3P\). What is \(\dfrac{\text{number of photons emitted per second by Y}}{\text{number emitted per second by X}}\)?",
     4.5, 2, "", [(1.5, "ignored the difference in power"), (2.0, "divided by the wavelength ratio instead of multiplying"), (3.0, "ignored the difference in wavelength")],
     r"Number per second \(= \dfrac{P\lambda}{hc}\). The ratio is \(3 \times \dfrac{675}{450} = 4.5\).")
word("P32-317", r"An electron and a positron, both almost at rest, annihilate and produce two photons, each of wavelength \(\lambda\). In another annihilation the electron and the positron each have a kinetic energy equal to twice the rest energy of an electron. They meet head-on and produce two photons of equal energy. What is the wavelength of each of these photons?",
     r"\(\dfrac{\lambda}{3}\)", [(r"\(\dfrac{\lambda}{6}\)", "gave all of the energy to one photon; it's shared between two"), (r"\(\dfrac{\lambda}{2}\)", "used only the kinetic energy and left out the rest energy"), (r"\(3\lambda\)", "a photon with more energy has a shorter wavelength")],
     r"Each particle now has a total energy of \(E_0 + 2E_0 = 3E_0\), so each photon has energy \(3E_0\) instead of \(E_0\). \(E = \dfrac{hc}{\lambda}\), so the wavelength is \(\dfrac{\lambda}{3}\).", pos="B")

S = "3.2.1.4"
word("P32-416", r"A nucleus decays by β⁺ emission. Which row describes the changes to the total charge of the quarks in the nucleus and to the number of down quarks in the nucleus?",
     r"total charge falls by \(e\); number of down quarks rises by 1", [(r"total charge falls by \(e\); number of down quarks falls by 1", "an up quark changes into a down quark, so there is one more down quark"),
     (r"total charge rises by \(e\); number of down quarks falls by 1", "this describes β⁻ decay"), (r"total charge rises by \(e\); number of down quarks rises by 1", "changing \\(u\\) to \\(d\\) lowers the charge from +⅔e to −⅓e")],
     r"In β⁺ decay an up quark changes into a down quark. The quark charge changes from \(+\frac23e\) to \(-\frac13e\), a fall of \(e\), which the \(W^+\) carries away.")

S = "3.2.1.5"
_g = D.feynman(("mu+", "X"), (None, ("e+", "Y")), "W+")
word("P32-518", "The diagram represents the decay of an antimuon.<br>" + _g + "<br>Which row identifies particles X and Y?",
     "X: muon antineutrino; Y: electron neutrino", [("X: muon neutrino; Y: electron antineutrino", "these are the neutrinos produced when a muon, μ⁻, decays"), ("X: muon neutrino; Y: electron neutrino", "the antimuon has muon lepton number −1, so X must also have −1"),
     ("X: muon antineutrino; Y: electron antineutrino", "the positron has electron lepton number −1, so Y must have +1")],
     r"Muon lepton number is conserved: the antimuon has \(-1\), so X is a muon antineutrino. Electron lepton number starts at 0 and the positron has \(-1\), so Y has \(+1\) and is an electron neutrino.")

S = "3.2.1.6"
calc("P32-617", r"In the nucleus of an isotope, the ratio of the number of up quarks to the number of down quarks is \(0.80\). What is the ratio of the number of protons to the number of neutrons in the nucleus?",
     0.5, 2, "", [(0.8, "took the ratio of protons to neutrons to be the same as the ratio of quarks"), (1.25, "gave the ratio of down quarks to up quarks"), (2.0, "gave the ratio of neutrons to protons")],
     r"A proton is \(uud\) and a neutron is \(udd\), so \(\dfrac{2p + n}{p + 2n} = 0.80\). Then \(2p + n = 0.8p + 1.6n\), so \(1.2p = 0.6n\) and \(\dfrac pn = 0.50\).", diff=3)

S = "3.2.2.1"
_iv = lambda m, vs, k: curve(lambda v: m * (1 - math.exp(-(v + vs) / k)), -vs, 3, 60)
_a, _b = _iv(4.0, 1.0, 0.45), _iv(2.0, 2.0, 0.6)
_g = graph([_a, _b], "pd / V", "photocurrent / μA", 3, 5, [-2, -1, 0, 1, 2, 3], [0, 1, 2, 3, 4, 5], xmin=-2.2, labels=[(2.5, 4.2, "P"), (2.5, 2.2, "Q")])
word("P32-818", "Two beams of light, P and Q, fall in turn on the same metal surface. The graph shows how the photocurrent varies with the pd between the metal and a collector. A negative pd opposes the motion of the photoelectrons.<br>" + _g + "<br>Which row compares beam Q with beam P?",
     "Q has a higher frequency; Q releases fewer electrons per second", [("Q has a higher frequency; Q releases more electrons per second", "the greatest current with Q is smaller, so fewer electrons are released per second"),
     ("Q has a lower frequency; Q releases fewer electrons per second", "Q needs a larger stopping potential, so its photoelectrons have more kinetic energy"), ("Q has a lower frequency; Q releases more electrons per second", "Q has a larger stopping potential and a smaller greatest current")],
     r"The stopping potential is ~2.0 V~ for Q and ~1.0 V~ for P, so Q gives electrons with a greater maximum kinetic energy and has the higher frequency. The greatest current is ~2 μA~ for Q and ~4 μA~ for P, so Q releases fewer electrons per second.", kind="graph")
word("P32-819", r"The threshold frequency of a metal is \(f_0\). With light of frequency \(2f_0\) the maximum kinetic energy of the photoelectrons is \(E\). What is the maximum kinetic energy with light of frequency \(5f_0\)?",
     r"\(4E\)", [(r"\(2.5E\)", "took the kinetic energy to be proportional to the frequency"), (r"\(3E\)", "used the increase in frequency, 3f₀, instead of the amount above the threshold, 4f₀"), (r"\(5E\)", "left out the work function")],
     r"\(E_{k(max)} = hf - hf_0\). At \(2f_0\), \(E = hf_0\). At \(5f_0\), the energy is \(5hf_0 - hf_0 = 4hf_0 = 4E\).", pos="C")

S = "3.2.2.3"
word("P32-1017", r"An atom has a ground state and two excited states, which are \(3E\) and \(4E\) above the ground state. An atom in the higher excited state returns directly to the ground state and emits a photon of wavelength \(\lambda\). What is the longest wavelength that can be emitted in transitions between these three levels?",
     r"\(4\lambda\)", [(r"\(\dfrac{\lambda}{4}\)", "a smaller energy gap gives a longer wavelength, not a shorter one"), (r"\(\dfrac{4\lambda}{3}\)", "used the 3E transition, but the gap between the excited states is smaller"), (r"\(3\lambda\)", "compared E with 3E; the photon of wavelength λ has energy 4E")],
     r"The longest wavelength comes from the smallest gap, \(4E - 3E = E\). \(\lambda = \dfrac{hc}{4E}\), so the photon of energy \(E\) has wavelength \(4\lambda\).", pos="D")

S = "3.2.2.4"
_g = graph([[(0, 0), (10, 4)], [(0, 0), (10, 1)]], "(1 / speed) / 10⁻⁶ s m⁻¹", "λ / 10⁻¹² m", 10.5, 5, [0, 2, 4, 6, 8, 10], [0, 1, 2, 3, 4, 5], labels=[(8.6, 3.95, "X"), (8.6, 1.2, "Y")])
calc("P32-1117", r"The graph shows how the de Broglie wavelength \(\lambda\) of two types of particle, X and Y, varies with \(\dfrac{1}{\text{speed}}\).<br>" + _g + r"<br>A particle X and a particle Y have the same kinetic energy. What is \(\dfrac{\text{de Broglie wavelength of X}}{\text{de Broglie wavelength of Y}}\)?",
     2, 2, "", [(0.5, "found Y ÷ X"), (4, "compared them at the same speed, as on the graph, not at the same kinetic energy"), (16, "squared the mass ratio instead of taking its square root")],
     r"\(\lambda = \dfrac{h}{m} \times \dfrac1v\), so the gradient is \(\dfrac hm\). X's gradient is 4 times Y's, so \(m_Y = 4m_X\). At the same kinetic energy \(\lambda = \dfrac{h}{\sqrt{2mE_k}} \propto \dfrac{1}{\sqrt m}\), so the ratio is \(\sqrt4 = 2\).", diff=3, kind="graph")

# ================================================================== 3.3
S = "3.3.1.1"
_f = lambda x: 3 * math.sin(2 * pi * x / 0.8)
_g = graph([curve(_f, 0, 1.6, 64), curve(lambda x: _f(x - 0.2), 0, 1.6, 64)], "distance / m", "displacement / mm", 1.65, 4, [0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6], [-4, -2, 0, 2, 4], ymin=-4, dashed=(1,))
calc("P33-117", r"A wave travels to the left along a string. The solid line shows the string at one instant. The dashed line shows it ~4.0 ms~ later.<br>" + _g + "<br>What is the lowest possible speed of the wave?",
     0.6 / 4e-3, 2, "m s-1", [(0.2 / 4e-3, "took the wave to be moving to the right, by 0.20 m"), (0.8 / 4e-3, "took the wave to have moved one whole wavelength"), (1.4 / 4e-3, "added a whole wavelength, which gives a possible speed but not the lowest")],
     r"The wavelength is ~0.80 m~. Moving left, the pattern must shift by at least \(0.80 - 0.20 = 0.60\text{ m}\). Speed \(= \dfrac{0.60}{4.0 \times 10^{-3}} = 150\text{ m s}^{-1}\).", diff=3, kind="graph")

S = "3.3.1.2"
_g = graph([curve(lambda a: 2 * (1 + math.cos(math.radians(2 * (a - 150)))), 0, 360, 72)], "angle turned by Q / °", "intensity", 365, 5, [0, 30, 60, 90, 120, 150, 180, 210, 240, 270, 300, 330, 360], [], w=400)
calc("P33-216", "Unpolarised light passes through a polarising filter P and then a second one, Q. Q is turned steadily about the direction of the light. The graph shows how the intensity of the light leaving Q varies with the angle through which Q has been turned.<br>" + _g + "<br>What is the smallest angle, in either direction, through which Q must be turned from its starting position to make its transmission axis parallel to that of P?",
     30, 2, "°", [(60, "this is where the axes are at right angles and no light gets through"), (90, "this is the angle between a maximum and a minimum, not the angle from the starting position"), (150, "this is right if Q is turned the same way as on the graph, but turning it the other way takes less")],
     r"The intensity is greatest when the axes are parallel, at \(150^\circ\) and \(330^\circ\). A turn of \(330^\circ\) is the same as a turn of \(30^\circ\) in the opposite direction.", kind="graph")

S = "3.3.1.3"
_g = graph([curve(lambda x: 5 * math.sin(2 * pi * x / 1.2), 0, 1.2, 60)], "distance along string / m", "displacement / mm", 1.25, 6, [0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2], [-6, -3, 0, 3, 6], ymin=-6)
calc("P33-317", r"A stationary wave is set up on a string fixed at both ends. The graph shows the string at an instant when its displacement is greatest.<br>" + _g + r"<br>The string is next completely flat ~2.5 ms~ later. What is the speed of the waves on the string?",
     1.2 / 10e-3, 2, "m s-1", [(0.6 / 10e-3, "used the length of one loop as the wavelength"), (1.2 / 5e-3, "took 2.5 ms as half a period; it's a quarter"), (1.2 / 2.5e-3, "took 2.5 ms as a whole period")],
     r"Going from greatest displacement to flat takes a quarter of a period, so \(T = 10\text{ ms}\). The two loops make one wavelength, ~1.2 m~. \(c = \dfrac{\lambda}{T} = \dfrac{1.2}{0.010} = 120\text{ m s}^{-1}\).", kind="graph")
calc("P33-318", r"Strings X and Y are made of the same steel and have the same tension. Y has twice the diameter of X and three quarters of its length. What is \(\dfrac{\text{first-harmonic frequency of Y}}{\text{first-harmonic frequency of X}}\)?",
     1 / 1.5, 2, "", [(0.375, "multiplied by the length ratio instead of dividing"), (1 / (0.75 * 2 ** 0.5), "took the mass per unit length to be proportional to the diameter, not its square"), (1.5, "found X ÷ Y")],
     r"\(f = \dfrac{1}{2l}\sqrt{\dfrac T\mu}\). Doubling the diameter makes \(\mu\) 4 times greater, which halves \(f\). The length \(0.75l\) divides \(f\) by \(0.75\). The ratio is \(\dfrac{0.5}{0.75} = 0.67\).", diff=3)

S = "3.3.2.1"
_g = graph([[(0, 0), (2.0, 2.4)], [(0, 0), (2.0, 3.6)]], "slit-to-screen distance / m", "fringe spacing / mm", 2.1, 4, [0, 0.5, 1.0, 1.5, 2.0], [0, 0.6, 1.2, 1.8, 2.4, 3.0, 3.6], labels=[(1.7, 1.7, "X"), (1.6, 3.2, "Y")])
calc("P33-417", r"The graph shows how fringe spacing varies with slit-to-screen distance in two double-slit experiments, X and Y. Experiment X uses light of wavelength ~600 nm~ and slits ~0.50 mm~ apart. Experiment Y uses light of wavelength ~450 nm~.<br>" + _g + "<br>What is the slit separation in experiment Y?",
     0.25, 2, "mm", [(0.5 * 2.4 / 3.6, "ignored the difference in wavelength"), (0.375, "ignored the difference in gradient"), (0.5 * 0.75 * 1.5, "multiplied by the gradient ratio instead of dividing")],
     r"\(w = \dfrac{\lambda D}{s}\), so the gradient is \(\dfrac\lambda s\). For Y the gradient is \(\dfrac{3.6 \times 10^{-3}}{2.0} = 1.8 \times 10^{-3}\), so \(s = \dfrac{450 \times 10^{-9}}{1.8 \times 10^{-3}} = 2.5 \times 10^{-4}\text{ m} = 0.25\text{ mm}\).", kind="graph")
_g = graph([curve(lambda x: 4 * math.cos(pi * x / 3) ** 2, -9, 9, 144), [(4.5, 0), (4.5, 4.3)]], "distance from centre of pattern / mm", "intensity", 9.3, 5, [-9, -6, -3, 0, 3, 6, 9], [], xmin=-9, points=[(4.5, 0)], dashed=(1,), labels=[(4.5, 4.5, "P")])
calc("P33-418", r"The graph shows how the intensity varies across part of a double-slit interference pattern. The light has a wavelength of ~600 nm~.<br>" + _g + "<br>The light is replaced by light of a different wavelength, and nothing else is changed. There is now a maximum at P. What could the new wavelength be?",
     450, 2, "nm", [(360, "used the condition for a minimum: 900 nm is 2½ of these wavelengths"), (400, "took the path difference at P as 1200 nm; that is at the second bright fringe"), (750, "took the path difference at P as 2½ wavelengths, 1500 nm, by miscounting the minima")],
     r"P is the second minimum from the centre, so the path difference there is \(1.5 \times 600 = 900\text{ nm}\). For a maximum this must be a whole number of wavelengths: \(900 = 2 \times 450\).", diff=3, kind="graph")

S = "3.3.2.2"
_g = graph([[(0, 0), (3, 0.72)]], "order of maximum n", "sin θ", 3.2, 0.8, [0, 1, 2, 3], [0, 0.12, 0.24, 0.36, 0.48, 0.60, 0.72], points=[(1, 0.24), (2, 0.48), (3, 0.72)])
assert int(1 / 0.24) == 4
word("P33-517", r"Light of a single wavelength falls at right angles on a diffraction grating. The graph shows \(\sin\theta\) for the first three orders, where \(\theta\) is the angle of the maximum from the central direction.<br>" + _g + "<br>How many maxima does the grating produce altogether?",
     "9", [("4", "found the highest order, but there are maxima on both sides as well as the central one"), ("7", "counted only the orders plotted; the fourth order also exists because sin θ = 0.96"), ("8", "left out the central maximum")],
     r"\(\sin\theta = 0.24n\) and can't be more than 1, so the highest order is 4 (\(\sin\theta = 0.96\)). There are 4 maxima on each side and one at the centre: 9 altogether.", pos="D", kind="graph")

S = "3.3.2.3"
_g = graph([[(0, 0), (0.5, 0.8)]], "sin r", "sin i", 0.6, 1.0, [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6], [0, 0.2, 0.4, 0.6, 0.8, 1.0])
_c = lambda s: math.degrees(math.asin(s))
calc("P33-617", r"Light passes from air into a glass block. The graph shows how \(\sin i\) varies with \(\sin r\), where \(i\) is the angle of incidence and \(r\) is the angle of refraction.<br>" + _g + "<br>What is the critical angle for light in this glass meeting air?",
     _c(1 / 1.6), 2, "°", [(_c(0.5), "took the inverse sine of 0.5, the reading for sin r"), (90 - _c(1 / 1.6), "gave the angle from the surface instead of the normal"), (_c(0.8), "took the inverse sine of 0.8, the reading for sin i")],
     r"The gradient is the refractive index: \(n = \dfrac{0.80}{0.50} = 1.6\). \(\sin c = \dfrac{1}{1.6}\), so \(c = 39^\circ\).", kind="graph")
word("P33-618", r"Light of one frequency has a wavelength of ~480 nm~ in transparent material P and ~360 nm~ in transparent material Q. Which row gives the critical angle for the boundary between P and Q, and the material the light must be in for total internal reflection to happen?",
     r"\(49^\circ\); in Q", [(r"\(41^\circ\); in P", "Q slows the light more, so it has the larger refractive index; 41° is the angle from the surface"), (r"\(41^\circ\); in Q", "41° is the angle from the surface, not from the normal"),
     (r"\(49^\circ\); in P", "the light must start in the material with the larger refractive index, which is Q because the wavelength there is shorter")],
     r"The frequency is fixed, so \(n \propto \dfrac1\lambda\) and Q has the larger refractive index. Light must be in Q. \(\sin c = \dfrac{n_P}{n_Q} = \dfrac{360}{480} = 0.75\), so \(c = 49^\circ\).", diff=3, pos="D")
assert round(_c(0.75)) == 49

# ================================================================== 3.4
S = "3.4.1.1"
_g = graph([[(0, 0), (2.0, 5.0)]], "tan θ", "F / N", 2.1, 6, [0, 0.4, 0.8, 1.2, 1.6, 2.0], [0, 1, 2, 3, 4, 5, 6])
_k = math.radians(40)
calc("P34-115", r"A small ball hangs on a string. A horizontal force \(F\) pulls the ball aside and holds it at rest with the string at an angle \(\theta\) to the vertical. The graph shows how \(F\) varies with \(\tan\theta\).<br>" + _g + r"<br>What is the tension in the string when \(\theta = 40^\circ\)?",
     2.5 / math.cos(_k), 3, "N", [(2.5 * math.cos(_k), "resolved the weight along the string, but the horizontal force also acts"), (2.5 * math.tan(_k), "found the horizontal force F, not the tension"), (2.5 / math.sin(_k), "used sin θ where cos θ is needed")],
     r"Horizontally \(F = T\sin\theta\) and vertically \(W = T\cos\theta\), so \(F = W\tan\theta\) and the gradient is the weight: \(W = 2.5\text{ N}\). \(T = \dfrac{2.5}{\cos40^\circ} = 3.26\text{ N}\).", diff=3, kind="graph")

S = "3.4.1.2"
_g = graph([[(0, 40), (5, 200)]], "x / m", "R / N", 5.2, 240, [0, 1, 2, 3, 4, 5], [0, 40, 80, 120, 160, 200, 240])
calc("P34-215", r"A uniform beam ~5.0 m~ long rests on a support at each end. A heavy load stands on the beam at a distance \(x\) from the left-hand end. The graph shows how the upward force \(R\) from the right-hand support varies with \(x\).<br>" + _g + "<br>What is the weight of the load?",
     160, 2, "N", [(32, "gave the gradient, which is the weight of the load divided by the length of the beam"), (120, "subtracted the whole weight of the beam, 80 N, from 200 N; the right-hand support carries only half of it"), (200, "didn't allow for the weight of the beam")],
     r"Moments about the left-hand end: \(5.0R = 2.5W_{beam} + W_{load}x\). At \(x = 0\), \(R = 40\text{ N}\), which is half the weight of the beam. At \(x = 5.0\text{ m}\), \(R = 40 + W_{load} = 200\text{ N}\), so \(W_{load} = 160\text{ N}\).", diff=3, kind="graph")

S = "3.4.1.3"
_z = lambda pts, y="v", x="t": D.mini_graph([pts], x, y)
_at = [(0, 0.5), (0.4, 0.5), (0.4, 0), (0.7, 0), (0.7, -0.8), (0.95, -0.8)]
word("P34-315", "An object is at rest at time t = 0. The graph shows how its acceleration a then varies with time t.<br>" + _z(_at, "a") + "<br>Which graph shows how its velocity v varies with time?",
     _z([(0, 0), (0.4, 0.7), (0.7, 0.7), (0.95, 0)]), [(_z(_at), "a constant acceleration makes the velocity change; this has the shape of the acceleration graph"),
     (_z([(0, 0), (0.4, 0.7), (0.7, 0.7), (0.95, 0.7 - 0.7 / 0.4 * 0.25)]), "the acceleration is larger in the last stage, so the last part of the line must be steeper than the first"),
     (_z([(0.02 * k, round(0.7 * (k / 20) ** 2, 3)) for k in range(21)] + [(0.7 + 0.0125 * k, round(0.7 * (1 - (k / 20) ** 2), 3)) for k in range(21)]), "a constant acceleration gives a straight velocity–time line, not a curve")],
     "The velocity rises at a steady rate while a is constant and positive, stays constant while a is zero, then falls at a steeper steady rate while a is negative.", kind="graph")

_g = graph([[(0, 12), (12, 12)], [(0, 0), (6, 18), (12, 18)]], "time / s", "velocity / m s⁻¹", 12.4, 21, [0, 2, 4, 6, 8, 10, 12], [0, 3, 6, 9, 12, 15, 18, 21], labels=[(1.2, 12.7, "X"), (8, 18.7, "Y")])
assert 12 * 9 == 0.5 * 6 * 18 + 18 * 3
calc("P34-316", r"Car X passes car Y at time \(t = 0\), as Y starts to move from rest. The graph shows the velocities of the two cars, which travel along the same straight road.<br>" + _g + "<br>At what time does Y catch up with X?",
     9, 2, "s", [(4, "this is when the cars have the same speed; X is furthest ahead then"), (6, "this is when Y stops accelerating"), (8, "Y accelerates at 3.0 m s⁻² for only 6 s; this assumes that it goes on accelerating")],
     r"The cars are level when the areas under the lines are equal. After 6 s, Y has travelled \(\frac12 \times 6 \times 18 = 54\text{ m}\). So \(12t = 54 + 18(t - 6)\), which gives \(t = 9.0\text{ s}\).", diff=3, kind="graph")
assert abs(0.5 * 3 * 8 ** 2 - 12 * 8) < 1e-9

S = "3.4.1.4"
_g = graph([[(0, 12), (6, -12)]], "time / s", "vertical velocity / m s⁻¹", 6.3, 16, [0, 1, 2, 3, 4, 5, 6], [-16, -12, -8, -4, 0, 4, 8, 12, 16], ymin=-16)
calc("P34-415", r"A stone is thrown on a planet with no atmosphere. Its horizontal velocity is ~5.0 m s-1~. The graph shows how its vertical velocity varies with time until it lands at the same level.<br>" + _g + "<br>What is the greatest height reached by the stone?",
     18, 2, "m", [(12 ** 2 / 2 / 9.81, "used the gravitational field strength at the Earth's surface"), (30, "found the horizontal distance travelled"), (36, "multiplied the initial vertical velocity by the time, without the ½")],
     r"The stone rises until its vertical velocity is zero, at ~3.0 s~. The height is the area under the line: \(\frac12 \times 3.0 \times 12 = 18\text{ m}\).", kind="graph")

S = "3.4.1.5"
_g = graph([[(2, 0), (10, 4)]], "applied force / N", "acceleration / m s⁻²", 10.5, 5, [0, 2, 4, 6, 8, 10], [0, 1, 2, 3, 4, 5])
calc("P34-515", r"A trolley is pulled along a level track. The graph shows how its acceleration varies with the horizontal force applied to it. The frictional force is constant.<br>" + _g + r"<br>The frictional force is then doubled. What is the acceleration when the applied force is ~10 N~?",
     3, 2, "m s-2", [(2, "halved the acceleration; doubling the friction doesn't halve the resultant force"), (2.4, "found the mass as 10 ÷ 4 and so ignored friction there"), (3.2, "found the mass as 10 ÷ 4, ignoring friction, and then used the original friction")],
     r"The trolley starts to move at ~2.0 N~, so the friction is ~2.0 N~. The mass is \(\dfrac{10 - 2.0}{4.0} = 2.0\text{ kg}\). With friction of ~4.0 N~, \(a = \dfrac{10 - 4.0}{2.0} = 3.0\text{ m s}^{-2}\).", diff=3, kind="graph")
calc("P34-516", r"A person stands on scales in a lift. The lift accelerates upwards at \(\frac14g\), and later accelerates downwards at \(\frac14g\). What is \(\dfrac{\text{reading while accelerating upwards}}{\text{reading while accelerating downwards}}\)?",
     1.25 / 0.75, 3, "", [(0.6, "found the ratio the other way up"), (1.0, "took the scales to read the weight in both cases"), (1.25, "compared the first reading with the person's weight")],
     r"Upwards: \(R - mg = \frac14mg\), so \(R = 1.25mg\). Downwards: \(mg - R = \frac14mg\), so \(R = 0.75mg\). The ratio is \(\dfrac{1.25}{0.75} = 1.67\).")

S = "3.4.1.6"
_g = graph([[(0, 12), (20, 12), (60, -8), (80, -8)]], "time / ms", "momentum / kg m s⁻¹", 82, 16, [0, 20, 40, 60, 80], [-12, -8, -4, 0, 4, 8, 12, 16], ymin=-12)
calc("P34-615", "The graph shows how the momentum of a ball varies with time as it bounces off a wall.<br>" + _g + "<br>What is the magnitude of the force on the ball while it is in contact with the wall?",
     500, 2, "N", [(100, "subtracted the sizes of the momenta; the direction reverses, so they add"), (20 / 60e-3, "used 60 ms, but the ball doesn't touch the wall until 20 ms"), (1000, "used 20 ms as the time of contact")],
     r"Force is the rate of change of momentum, the gradient of the graph. \(F = \dfrac{12 - (-8)}{(60 - 20) \times 10^{-3}} = 500\text{ N}\).", kind="graph")

S = "3.4.1.7"
_g = graph([[(0, 12), (4, 12), (8, 0)]], "distance / m", "applied force / N", 8.4, 15, [0, 2, 4, 6, 8], [0, 3, 6, 9, 12, 15])
calc("P34-715", r"A box is pushed from rest along a level floor. The graph shows how the applied force varies with distance. A constant frictional force of ~4.0 N~ acts on the box while it moves.<br>" + _g + r"<br>What is the kinetic energy of the box after it has moved ~8.0 m~?",
     40, 2, "J", [(16, "left out the work done as the applied force falls to zero"), (64, "used a force of 12 N for the whole 8.0 m"), (72, "ignored the work done against friction")],
     r"Work done by the applied force is the area under the graph: \(12 \times 4.0 + \frac12 \times 12 \times 4.0 = 72\text{ J}\). Work done against friction is \(4.0 \times 8.0 = 32\text{ J}\). Kinetic energy \(= 72 - 32 = 40\text{ J}\).", diff=3, kind="graph")
calc("P34-716", r"A motor lifts a load at a steady speed. In a second test it lifts twice the load through three times the height in 1.5 times the time, and its input power is 5 times as great. By what factor does its efficiency change?",
     0.8, 3, "", [(1.8, "multiplied by the time factor instead of dividing"), (1.2, "found the ratio of energies and ignored the longer time"), (1.25, "divided the input power ratio by the output power ratio")],
     r"Useful output power \(= \dfrac{mgh}{t}\), which changes by \(\dfrac{2 \times 3}{1.5} = 4\). Efficiency changes by \(\dfrac45 = 0.80\).")

S = "3.4.1.8"
_g = graph([curve(lambda s: 20 * s - 0.6 * s * s, 0, 12, 48)], "distance fallen / m", "kinetic energy / J", 12.4, 175, [0, 2, 4, 6, 8, 10, 12], [0, 20, 40, 60, 80, 100, 120, 140, 160])
calc("P34-815", r"An object of weight ~20 N~ is dropped from rest. The graph shows how its kinetic energy varies with the distance it has fallen through air.<br>" + _g + r"<br>What is the average drag force on the object during the first ~10 m~?",
     6, 2, "N", [(3, "halved the answer, as if the drag had to be averaged again"), (14, "this is the average resultant force"), (34, "added the resultant force to the weight instead of subtracting it")],
     r"The object loses \(20 \times 10 = 200\text{ J}\) of potential energy and gains ~140 J~ of kinetic energy. The other ~60 J~ is work done against drag, so the average drag is \(\dfrac{60}{10} = 6.0\text{ N}\).", kind="graph")
calc("P34-816", r"A block slides from rest down a rough slope. By the time it reaches the bottom, 36% of the potential energy it has lost has been transferred to internal energy. What is \(\dfrac{\text{speed of the block at the bottom}}{\text{speed it would have at the bottom without friction}}\)?",
     0.8, 2, "", [(0.36, "used the fraction of energy transferred to internal energy"), (0.6, "took the square root of 0.36 instead of 0.64"), (0.64, "found the ratio of kinetic energies, but kinetic energy depends on speed squared")],
     r"The block keeps \(100 - 36 = 64\%\) of the energy as kinetic energy. \(E_k \propto v^2\), so the speed ratio is \(\sqrt{0.64} = 0.80\).")

S = "3.4.2.1"
_g = graph([[(0, 0), (5, 8)], [(0, 0), (20, 8)]], "extension / cm", "force / N", 21, 10, [0, 5, 10, 15, 20], [0, 2, 4, 6, 8, 10], labels=[(3.0, 7.0, "P"), (15, 6.8, "Q")])
calc("P34-916", r"The graph shows how the force on two springs, P and Q, varies with their extension.<br>" + _g + r"<br>P and Q are joined end to end and stretched. What is \(\dfrac{\text{elastic strain energy stored in P}}{\text{elastic strain energy stored in Q}}\)?",
     0.25, 2, "", [(0.0625, "used energy ∝ extension² and ignored the different stiffnesses"), (1, "took springs with the same force to store the same energy"), (4, "compared the springs at the same extension; joined end to end they have the same force")],
     r"Joined end to end, both springs have the same force \(F\). Energy \(= \frac12F\Delta L\), and at the same force P stretches a quarter as far as Q, so the ratio is \(0.25\).", kind="graph", diff=3)

S = "3.4.2.2"
_g = graph([[(0, 0), (2, 60)], [(0, 0), (2, 30)]], "extension / mm", "tension / N", 2.2, 70, [0, 0.5, 1.0, 1.5, 2.0], [0, 10, 20, 30, 40, 50, 60, 70], labels=[(1.5, 51, "P"), (1.6, 17, "Q")])
calc("P34-1015", r"Wires P and Q are made of the same metal. P is 8 times as long as Q. The graph shows how the tension in each wire varies with its extension.<br>" + _g + r"<br>What is \(\dfrac{\text{diameter of P}}{\text{diameter of Q}}\)?",
     4, 2, "", [(0.5, "divided by the length ratio instead of multiplying"), (2 ** 0.5, "ignored the difference in length"), (16, "found the ratio of the cross-sectional areas")],
     r"\(\dfrac{F}{\Delta L} = \dfrac{EA}{L}\), so \(A \propto \text{gradient} \times L\). P has twice the gradient and 8 times the length, so its area is 16 times that of Q and its diameter is \(\sqrt{16} = 4\) times that of Q.", diff=3, kind="graph")

# ================================================================== 3.5
S = "3.5.1.1"
_g = graph([[(0, 0), (3, 18)], [(0, 0), (3, 6)]], "charge / C", "energy transferred / J", 3.2, 21, [0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0], [0, 3, 6, 9, 12, 15, 18, 21], labels=[(2.3, 15.5, "X"), (2.3, 5.8, "Y")])
calc("P35-117", r"Components X and Y are connected in series, and the current in them is ~0.25 A~. The graph shows how the energy transferred by each component varies with the charge that has passed through it.<br>" + _g + "<br>What is the resistance of X?",
     24, 2, "Ω", [(1.5, "multiplied the pd by the current instead of dividing"), (8, "found the resistance of Y"), (72, "divided 18 J by 0.25 A; the pd is energy ÷ charge")],
     r"The gradient is energy per unit charge, the pd: \(V = \dfrac{18}{3.0} = 6.0\text{ V}\). \(R = \dfrac VI = \dfrac{6.0}{0.25} = 24\ \Omega\).", kind="graph")
calc("P35-118", r"The pd across a component is reduced to 40% of its original value, and the current in it falls to 50% of its original value. By what factor does the resistance of the component change?",
     0.8, 2, "", [(0.2, "multiplied the two fractions, which gives the change in power"), (0.4, "took the resistance to be proportional to the pd"), (1.25, "divided the current ratio by the pd ratio")],
     r"\(R = \dfrac VI\), so the resistance changes by a factor of \(\dfrac{0.40}{0.50} = 0.80\).")
_g = graph([[(0, 0.6), (40, 0.2)]], "time / s", "current / A", 42, 0.8, [0, 10, 20, 30, 40], [0, 0.2, 0.4, 0.6, 0.8])
calc("P35-119", r"The pd across a component is kept at ~12 V~. The graph shows how the current in the component varies with time.<br>" + _g + r"<br>How much energy is transferred by the component in ~40 s~?",
     192, 3, "J", [(16, "found the charge, not the energy"), (96, "used the final current for the whole time"), (288, "used the initial current for the whole time")],
     r"The charge is the area under the graph: \(\frac12(0.60 + 0.20) \times 40 = 16\text{ C}\). Energy \(= VQ = 12 \times 16 = 192\text{ J}\).", kind="graph")
word("P35-120", r"Two electron guns, X and Y, produce beams of equal power. The pd in gun X is 4 times the pd in gun Y. What is \(\dfrac{\text{number of electrons leaving X per second}}{\text{number of electrons leaving Y per second}}\)?",
     r"\(\dfrac14\)", [(r"\(\dfrac12\)", "took the number per second to be inversely proportional to the speed of the electrons, which is twice as great in X"), (r"\(1\)", "equal power doesn't mean equal current, because each electron from X has more energy"), (r"\(4\)", "more energy per electron means fewer electrons for the same power")],
     r"\(P = IV\), so with equal powers the current from X is \(\frac14\) of that from Y. Current is charge per second, so X also emits \(\frac14\) as many electrons per second.", pos="A")

S = "3.5.1.4"
_g = graph([[(0, 0), (1.2, 6.0)]], "length / m", "resistance / Ω", 1.3, 7, [0, 0.3, 0.6, 0.9, 1.2], [0, 1.5, 3.0, 4.5, 6.0])
calc("P35-417", r"The graph shows how the resistance of a uniform wire varies with its length.<br>" + _g + r"<br>A ~1.2 m~ length of this wire is cut into two pieces, ~0.30 m~ and ~0.90 m~ long. The pieces are connected in parallel. What is the resistance of the combination?",
     1.5 * 4.5 / 6, 2, "Ω", [(1 / 1.5 + 1 / 4.5, "found 1/1.5 + 1/4.5 but didn't take the reciprocal"), (3, "took the mean of the two resistances"), (6, "added the resistances, as for pieces in series")],
     r"The graph gives ~1.5 Ω~ for ~0.30 m~ and ~4.5 Ω~ for ~0.90 m~. In parallel: \(\dfrac{1.5 \times 4.5}{1.5 + 4.5} = 1.1\ \Omega\).", kind="graph")

S = "3.5.1.5"
_g = graph([curve(lambda x: 600 / x, 50, 600, 55)], "light intensity / lux", "resistance / kΩ", 620, 12.5, [0, 100, 200, 300, 400, 500, 600], [0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12], h=280)
calc("P35-518", r"An LDR and a fixed ~4.0 kΩ~ resistor are connected in series across a ~12 V~ supply of negligible internal resistance. The graph shows how the resistance of the LDR varies with light intensity.<br>" + _g + r"<br>At what light intensity is the pd across the fixed resistor ~8.0 V~?",
     300, 2, "lux", [(75, "took 8.0 V to be the pd across the LDR"), (150, "took the resistances to be equal"), (450, "multiplied 4.0 kΩ by 4.0/12 instead of 4.0/8.0")],
     r"The current is \(\dfrac{8.0}{4.0 \times 10^3} = 2.0\text{ mA}\). The pd across the LDR is ~4.0 V~, so its resistance is \(\dfrac{4.0}{2.0 \times 10^{-3}} = 2.0\text{ k}\Omega\). The graph gives ~300 lux~.", diff=3, kind="graph")

S = "3.5.1.6"
_g = graph([[(0, 1.6), (4, 0.8)]], "current / A", "terminal pd / V", 4.2, 2.0, [0, 1, 2, 3, 4], [0, 0.4, 0.8, 1.2, 1.6, 2.0])
calc("P35-617", r"The graph shows how the terminal pd of a cell varies with the current in it.<br>" + _g + r"<br>Two of these cells are connected in series, both the same way round, with a ~1.2 Ω~ resistor. What is the current?",
     2, 3, "A", [(1.6 / 1.4, "used only one of the cells"), (3.2 / 1.4, "included the internal resistance of only one cell"), (3.2 / 1.2, "ignored the internal resistances")],
     r"The intercept gives an emf of ~1.6 V~ and the gradient gives \(r = \dfrac{1.6 - 0.8}{4} = 0.20\ \Omega\). With two cells, \(I = \dfrac{2 \times 1.6}{1.2 + 2 \times 0.20} = 2.0\text{ A}\).", diff=3, kind="graph")
calc("P35-618", r"A battery of internal resistance \(r\) is connected to a resistor of resistance \(4r\). The resistor is replaced by one of resistance \(r\). What is \(\dfrac{\text{terminal pd with resistance } r}{\text{terminal pd with resistance } 4r}\)?",
     0.625, 3, "", [(0.25, "took the terminal pd to be proportional to the resistance"), (0.4, "found the ratio of the currents, the other way up"), (1.6, "found the ratio the other way up")],
     r"With \(4r\) the terminal pd is \(\dfrac{4r}{5r}\varepsilon = 0.80\varepsilon\). With \(r\) it is \(\dfrac{r}{2r}\varepsilon = 0.50\varepsilon\). The ratio is \(\dfrac{0.50}{0.80} = 0.625\).")

# ================================================================== 3.6
S = "3.6.1.1"
_g = graph([[(0, 0), (0.20, 5.0)]], "distance from axis / m", "acceleration / m s⁻²", 0.21, 6, [0, 0.04, 0.08, 0.12, 0.16, 0.20], [0, 1, 2, 3, 4, 5, 6])
calc("P36-116", "The graph shows how the centripetal acceleration of points on a rotating disc varies with their distance from its axis.<br>" + _g + "<br>What is the period of rotation of the disc?",
     2 * pi / 5, 2, "s", [(2 * pi / 25, "used the gradient as ω; it is ω²"), (pi / 5, "used half of a circle, π, instead of 2π"), (5 / (2 * pi), "found the frequency, ω/2π")],
     r"\(a = \omega^2r\), so the gradient is \(\omega^2 = \dfrac{5.0}{0.20} = 25\text{ s}^{-2}\) and \(\omega = 5.0\text{ rad s}^{-1}\). \(T = \dfrac{2\pi}{\omega} = 1.3\text{ s}\).", kind="graph")

S = "3.6.1.2"
_g = graph([[(0, 0.36), (0.04, 0)]], "x² / m²", "v² / m² s⁻²", 0.042, 0.45, [0, 0.01, 0.02, 0.03, 0.04], [0, 0.09, 0.18, 0.27, 0.36, 0.45])
calc("P36-214", r"An object moves with simple harmonic motion. The graph shows how the square of its speed \(v\) varies with the square of its displacement \(x\).<br>" + _g + "<br>What is the period of the motion?",
     2 * pi / 3, 2, "s", [(2 * pi / 9, "used the gradient as ω; its magnitude is ω²"), (pi / 3, "used π instead of 2π"), (2 * pi * 3, "took ω as displacement ÷ speed")],
     r"\(v^2 = \omega^2(A^2 - x^2)\), so the gradient is \(-\omega^2\). \(\omega^2 = \dfrac{0.36}{0.04} = 9.0\text{ s}^{-2}\), so \(\omega = 3.0\text{ rad s}^{-1}\) and \(T = \dfrac{2\pi}{3.0} = 2.1\text{ s}\).", diff=3, kind="graph")

S = "3.6.1.3"
_g = graph([curve(lambda x: 0.18 * (1 - (x / 8) ** 2), -8, 8, 40)], "displacement / cm", "kinetic energy / J", 9, 0.21, [-8, -4, 0, 4, 8], [0, 0.03, 0.06, 0.09, 0.12, 0.15, 0.18, 0.21], xmin=-9)
calc("P36-317", r"An object of mass ~0.25 kg~ moves with simple harmonic motion. The graph shows how its kinetic energy varies with its displacement.<br>" + _g + "<br>What is the frequency of the motion?",
     15 / (2 * pi), 2, "Hz", [(7.5 / (2 * pi), "used 16 cm as the amplitude"), (112.5 ** 0.5 / (2 * pi), "left out the ½ in the kinetic energy"), (15, "gave the angular speed ω in rad s⁻¹")],
     r"The amplitude is ~0.080 m~. The greatest kinetic energy is \(\frac12m\omega^2A^2 = 0.18\text{ J}\), so \(\omega^2 = \dfrac{2 \times 0.18}{0.25 \times 0.080^2} = 225\) and \(\omega = 15\text{ rad s}^{-1}\). \(f = \dfrac{\omega}{2\pi} = 2.4\text{ Hz}\).", diff=3, kind="graph")

S = "3.6.2.1"
_g = graph([[(0, 20), (100, 60)], [(0, 20), (100, 30)]], "time / s", "temperature / °C", 105, 70, [0, 20, 40, 60, 80, 100], [0, 10, 20, 30, 40, 50, 60, 70], labels=[(80, 57, "X"), (80, 32, "Y")])
word("P36-514", r"Two liquids, X and Y, are heated by identical heaters with no energy losses. The mass of Y is twice the mass of X. The graph shows how their temperatures vary with time.<br>" + _g + r"<br>What is \(\dfrac{\text{specific heat capacity of Y}}{\text{specific heat capacity of X}}\)?",
     "2", [(r"\(\dfrac12\)", "found X ÷ Y"), ("4", "ignored the difference in mass"), ("8", "multiplied by the mass ratio instead of dividing")],
     r"Both receive the same energy in ~100 s~, so \(c = \dfrac{Q}{m\Delta\theta}\). The temperature of X rises by ~40 K~ and that of Y by ~10 K~. Ratio \(= \dfrac{40}{10} \times \dfrac12 = 2\).", pos="B", kind="graph")

S = "3.6.2.2"
_g = graph([[(2, 1), (2, 3), (6, 3), (6, 1), (2, 1)]], "volume / 10⁻³ m³", "pressure / 10⁵ Pa", 7, 4, [0, 1, 2, 3, 4, 5, 6, 7], [0, 1, 2, 3, 4], labels=[(1.6, 0.75, "W"), (1.6, 3.15, "X"), (6.2, 3.15, "Y"), (6.2, 0.75, "Z")])
calc("P36-617", "A fixed mass of gas is taken round the cycle W → X → Y → Z → W shown in the graph.<br>" + _g + "<br>What is the net work done by the gas in one cycle?",
     800, 2, "J", [(400, "found only the work done on the gas from Z to W"), (1200, "found only the work done by the gas from X to Y"), (1600, "added the work done by the gas and the work done on the gas")],
     r"No work is done at constant volume. From X to Y the gas does \(p\Delta V = 3 \times 10^5 \times 4 \times 10^{-3} = 1200\text{ J}\). From Z to W, \(1 \times 10^5 \times 4 \times 10^{-3} = 400\text{ J}\) is done on the gas. Net work by the gas \(= 800\text{ J}\).", kind="graph")
_g = graph([[(0, 0), (400, 4)], [(0, 0), (400, 2)]], "temperature / K", "pV / 10³ J", 420, 5, [0, 100, 200, 300, 400], [0, 1, 2, 3, 4, 5], labels=[(310, 3.6, "X"), (310, 1.15, "Y")])
word("P36-618", r"The graph shows how \(pV\) varies with kelvin temperature for samples of two ideal gases, X and Y. A molecule of Y has 4 times the mass of a molecule of X.<br>" + _g + r"<br>What is \(\dfrac{\text{mass of gas X}}{\text{mass of gas Y}}\)?",
     r"\(\dfrac12\)", [(r"\(\dfrac18\)", "divided by the ratio of the gradients instead of multiplying"), (r"\(2\)", "found the ratio of the numbers of molecules"), (r"\(8\)", "multiplied by the ratio of the molecular masses instead of dividing")],
     r"\(pV = NkT\), so the gradient is \(Nk\) and X has twice as many molecules as Y. The mass ratio is \(2 \times \dfrac14 = \dfrac12\).", pos="B", kind="graph")

S = "3.6.2.3"
_g = graph([[(0, 0), (400, 5.0)]], "temperature / K", "mean square speed / 10⁵ m² s⁻²", 420, 6, [0, 100, 200, 300, 400], [0, 1, 2, 3, 4, 5, 6])
calc("P36-717", r"The graph shows how the mean square speed of the molecules of an ideal gas varies with temperature.<br>" + _g + r"<br>At what temperature is the root mean square speed of the molecules ~1000 m s-1~?",
     527, 3, "°C", [(1000 / 5e5 ** 0.5 * 400 - 273, "took the rms speed, not the mean square speed, to be proportional to the temperature"), (800, "gave the temperature in kelvin"), (1073, "added 273 instead of subtracting it")],
     r"The mean square speed must be \((1000)^2 = 1.0 \times 10^6\text{ m}^2\text{ s}^{-2}\), twice its value at ~400 K~. Mean square speed is proportional to kelvin temperature, so \(T = 800\text{ K} = 527\text{ °C}\).", kind="graph")

# ================================================================== 3.7
S = "3.7.2.2"
_g = graph([[(0, 0), (4, 12)], [(0, 0), (1, 6)]], "(1/r²) / 10⁻¹⁴ m⁻²", "g / N kg⁻¹", 4.3, 14, [0, 1, 2, 3, 4], [0, 2, 4, 6, 8, 10, 12, 14], labels=[(3.7, 12.2, "X"), (0.75, 6.0, "Y")], points=[(4, 12), (1, 6)])
word("P37-312", r"The graph shows how the gravitational field strength \(g\) outside two planets, X and Y, varies with \(\dfrac{1}{r^2}\), where \(r\) is the distance from the centre of the planet. Each line ends at the surface of the planet.<br>" + _g + r"<br>What is \(\dfrac{\text{mean density of Y}}{\text{mean density of X}}\)?",
     r"\(\dfrac14\)", [(r"\(\dfrac{1}{32}\)", "took the ratio of 1/r² as the ratio of the radii; the radius of Y is only twice that of X"), (r"\(\dfrac12\)", "divided the mass ratio by the square of the radius ratio, not the cube"), (r"\(2\)", "found the ratio of the masses")],
     r"The gradient is \(GM\): 3 units for X and 6 for Y, so Y has twice the mass. At the surfaces \(\dfrac{1}{r^2}\) is 4 units for X and 1 for Y, so Y has twice the radius and 8 times the volume. Density ratio \(= \dfrac28 = \dfrac14\).", diff=3, pos="B", kind="graph")

S = "3.7.2.3"
_g = graph([curve(lambda r: -400 / r, 8, 22, 56)], "r / 10⁶ m", "V / MJ kg⁻¹", 22, 0, [0, 4, 8, 12, 16, 20], [-60, -50, -40, -30, -20, -10, 0], ymin=-60)
calc("P37-414", r"The graph shows how the gravitational potential \(V\) varies with distance \(r\) from the centre of a planet.<br>" + _g + r"<br>How much work must be done to move a ~200 kg~ probe from rest at \(r = 8.0 \times 10^6\text{ m}\) to rest at \(r = 20 \times 10^6\text{ m}\)?",
     6e9, 2, "J", [(4e9, "used only the potential at the final position"), (10e9, "used only the potential at the starting position"), (14e9, "added the two potentials instead of subtracting them")],
     r"The potential changes from ~-50 MJ kg-1~ to ~-20 MJ kg-1~, a rise of ~30 MJ kg-1~. Work \(= m\Delta V = 200 \times 30 \times 10^6 = 6.0 \times 10^9\text{ J}\).", kind="graph")

S = "3.7.2.4"
_g = graph([[(0, 0), (8, 2)], [(0, 0), (8, 8)]], "r³ / 10²⁶ m³", "T² / 10¹⁰ s²", 8.5, 9, [0, 2, 4, 6, 8], [0, 2, 4, 6, 8], labels=[(6.6, 2.2, "X"), (6.2, 7.1, "Y")])
word("P37-514", r"The graph shows how \(T^2\) varies with \(r^3\) for the moons of two planets, X and Y. \(T\) is the orbital period of a moon and \(r\) is the radius of its orbit.<br>" + _g + r"<br>A moon of X and a moon of Y have orbits of the same radius. What is \(\dfrac{\text{speed of X's moon}}{\text{speed of Y's moon}}\)?",
     r"\(2\)", [(r"\(\dfrac14\)", "found the ratio of the gradients"), (r"\(\dfrac12\)", "found the ratio of the periods; the speed is inversely proportional to the period"), (r"\(4\)", "found the ratio of the masses of the planets; the speed depends on its square root")],
     r"At the same \(r^3\), \(T^2\) for X is a quarter of that for Y, so the period is half as long. The orbits have the same circumference, so X's moon moves twice as fast.", pos="C", kind="graph")

S = "3.7.3.2"
_g = graph([[(0, 0), (50, 30)]], "(1/d) / m⁻¹", "E / kV m⁻¹", 53, 35, [0, 10, 20, 30, 40, 50], [0, 5, 10, 15, 20, 25, 30, 35])
calc("P37-714", r"Two parallel plates are connected to a constant pd. The graph shows how the electric field strength \(E\) between them varies with \(\dfrac1d\), where \(d\) is the separation of the plates.<br>" + _g + "<br>An electron is released from rest at the negative plate. What is its kinetic energy when it reaches the positive plate?",
     9.6e-17, 2, "J", [(4.8e-17, "multiplied by ½, as for the energy stored by a capacitor"), (4.8e-15, "multiplied the field strength by e, which gives a force"), (30e3 * 50 * 1.6e-19, "multiplied E by 1/d instead of dividing")],
     r"\(E = \dfrac Vd\), so the gradient is the pd: \(V = \dfrac{30 \times 10^3}{50} = 600\text{ V}\). Kinetic energy \(= eV = 1.60 \times 10^{-19} \times 600 = 9.6 \times 10^{-17}\text{ J}\).", kind="graph")

S = "3.7.3.3"
_g = graph([[(0, 0), (10, 1800)]], "(1/r) / m⁻¹", "V / V", 10.5, 2100, [0, 2.5, 5, 7.5, 10], [0, 300, 600, 900, 1200, 1500, 1800])
calc("P37-813", r"The graph shows how the electric potential \(V\) near a point charge varies with \(\dfrac1r\), where \(r\) is the distance from the charge.<br>" + _g + r"<br>What is the electric field strength ~0.20 m~ from the charge?",
     4500, 2, "V m-1", [(180, "multiplied the potential by r instead of dividing"), (900, "gave the potential, not the field strength"), (22500, "divided the potential by r²")],
     r"At \(r = 0.20\text{ m}\), \(\dfrac1r = 5.0\text{ m}^{-1}\) and \(V = 900\text{ V}\). For a point charge \(V = \dfrac{Q}{4\pi\varepsilon_0r}\) and \(E = \dfrac{Q}{4\pi\varepsilon_0r^2} = \dfrac Vr = \dfrac{900}{0.20} = 4500\text{ V m}^{-1}\).", kind="graph")

S = "3.7.4.1"
_g = graph([[(0, 40), (30, 40), (50, 0)]], "time / s", "current / μA", 53, 50, [0, 10, 20, 30, 40, 50], [0, 10, 20, 30, 40, 50])
calc("P37-912", r"The graph shows how the current varies with time as an uncharged capacitor is charged. At ~50 s~ the pd across the capacitor is ~8.0 V~.<br>" + _g + "<br>What is its capacitance?",
     200, 3, "μF", [(125, "used half of the greatest current for the whole 50 s"), (150, "left out the charge that flows after 30 s"), (250, "used 40 μA for the whole 50 s")],
     r"The charge is the area under the graph: \(40 \times 30 + \frac12 \times 40 \times 20 = 1600\ \mu\text{C}\). \(C = \dfrac QV = \dfrac{1600}{8.0} = 200\ \mu\text{F}\).", diff=3, kind="graph")

S = "3.7.4.2"
_g = graph([[(0, 0), (1000, 100)], [(0, 0), (1000, 300)]], "(1/d) / m⁻¹", "C / pF", 1050, 350, [0, 200, 400, 600, 800, 1000], [0, 50, 100, 150, 200, 250, 300, 350], labels=[(800, 45, "X"), (760, 262, "Y")])
calc("P37-1012", r"Capacitor X has air between its plates. Capacitor Y has plates of half the area, with a dielectric that fills the space between them. The graph shows how the capacitance \(C\) of each capacitor varies with \(\dfrac1d\), where \(d\) is the separation of its plates.<br>" + _g + "<br>What is the relative permittivity of the dielectric?",
     6, 2, "", [(1.5, "multiplied by the area ratio instead of dividing"), (3, "ignored the difference in area"), (12, "took Y's plates to have a quarter of the area")],
     r"\(C = \dfrac{A\varepsilon_0\varepsilon_r}{d}\), so the gradient is \(A\varepsilon_0\varepsilon_r\). Y's gradient is 3 times X's with half the area, so \(\varepsilon_r = \dfrac{3}{0.5} = 6.0\).", kind="graph")

S = "3.7.4.3"
_g = graph([[(0, 0), (100, 2.5)]], "(pd)² / V²", "energy stored / mJ", 105, 3, [0, 20, 40, 60, 80, 100], [0, 0.5, 1.0, 1.5, 2.0, 2.5, 3.0])
calc("P37-1112", r"The graph shows how the energy stored by a capacitor varies with the square of the pd \(V\) across it.<br>" + _g + r"<br>What charge does the capacitor store when the pd is ~8.0 V~?",
     4e-4, 2, "C", [(2e-4, "used the gradient as the capacitance; it is ½C"), (1.6e-3, "found the energy stored at 8.0 V and gave it as the charge"), (3.2e-3, "multiplied the capacitance by V² instead of V")],
     r"\(E = \frac12CV^2\), so the gradient is \(\frac12C = \dfrac{2.5 \times 10^{-3}}{100} = 2.5 \times 10^{-5}\) and \(C = 5.0 \times 10^{-5}\text{ F}\). \(Q = CV = 5.0 \times 10^{-5} \times 8.0 = 4.0 \times 10^{-4}\text{ C}\).", kind="graph")

S = "3.7.4.4"
_g = graph([curve(lambda t: 80 * 2 ** (-t / 20), 0, 80, 40), curve(lambda t: 80 * 2 ** (-t / 40), 0, 80, 40)], "time / s", "charge / μC", 84, 90, [0, 20, 40, 60, 80], [0, 10, 20, 30, 40, 50, 60, 70, 80, 90], labels=[(16, 34, "X"), (54, 36, "Y")])
word("P37-1215", r"Capacitors X and Y are given equal charges and then discharged through separate resistors. The graph shows how the charge on each capacitor varies with time. The capacitance of X is twice that of Y.<br>" + _g + r"<br>What is \(\dfrac{\text{resistance connected to X}}{\text{resistance connected to Y}}\)?",
     r"\(\dfrac14\)", [(r"\(\dfrac12\)", "found the ratio of the time constants and ignored the capacitances"), (r"\(1\)", "multiplied the ratio of the time constants by the ratio of the capacitances instead of dividing"), (r"\(4\)", "found the ratio the other way up")],
     r"The charge halves in ~20 s~ for X and ~40 s~ for Y, so \(\dfrac{R_XC_X}{R_YC_Y} = \dfrac12\). \(\dfrac{C_X}{C_Y} = 2\), so \(\dfrac{R_X}{R_Y} = \dfrac14\).", diff=3, pos="A", kind="graph")

S = "3.7.5.2"
_g = graph([[(0, 0), (4, 20)], [(0, 0), (4, 10)]], "speed / 10⁵ m s⁻¹", "radius / mm", 4.3, 25, [0, 1, 2, 3, 4], [0, 5, 10, 15, 20, 25], labels=[(3.2, 17.7, "X"), (3.2, 5.6, "Y")])
word("P37-1414", r"Ions X and Y move at right angles to the same uniform magnetic field. The graph shows how the radius of the path varies with speed for each type of ion. X has a charge of \(+2e\) and Y has a charge of \(+e\).<br>" + _g + r"<br>What is \(\dfrac{\text{mass of X}}{\text{mass of Y}}\)?",
     r"\(4\)", [(r"\(\dfrac12\)", "used only the ratio of the charges, the wrong way up"), (r"\(1\)", "divided by the charge ratio instead of multiplying"), (r"\(2\)", "ignored the difference in charge")],
     r"\(r = \dfrac{mv}{BQ}\), so the gradient is \(\dfrac{m}{BQ}\) and \(m \propto \text{gradient} \times Q\). The ratio is \(2 \times 2 = 4\).", pos="D", kind="graph")

S = "3.7.5.4"
_t = [(0, 0), (0.6, 0.8), (0.8, 0.8), (0.95, 0)]
_e = lambda a, b, c: [(0, a), (0.6, a), (0.6, b), (0.8, b), (0.8, c), (0.95, c)]
word("P37-1614", "The graph shows how the magnetic flux Φ through a coil varies with time t.<br>" + _mini(_t, "Φ") + "<br>Which graph shows how the magnitude of the emf ε induced in the coil varies with time?",
     _mini(_e(0.2, 0, 0.8), "ε"), [(_mini(_t, "ε"), "the emf depends on how fast the flux changes, not on the flux itself"), (_mini(_e(0.8, 0, 0.2), "ε"), "the flux changes faster at the end, so the emf is greatest then"),
     (_mini(_e(0, 0.8, 0), "ε"), "the emf is zero while the flux is constant, even though the flux is greatest then")],
     "The size of the emf is the rate of change of flux linkage, the steepness of the graph. It is small and constant while the flux rises slowly, zero while the flux is constant, and large and constant while the flux falls quickly.", kind="graph")

S = "3.7.5.5"
_g = graph([curve(lambda t: 48 * math.sin(2 * pi * t / 20) ** 2, 0, 20, 80)], "time / ms", "power / W", 21, 60, [0, 5, 10, 15, 20], [0, 12, 24, 36, 48, 60])
word("P37-1712", "A resistor is connected to a sinusoidal alternating supply. The graph shows how the power transferred in the resistor varies with time.<br>" + _g + "<br>Which row gives the mean power and the frequency of the supply?",
     "24 W; 50 Hz", [("24 W; 100 Hz", "the power peaks twice in each cycle, once for each direction of the current"), ("34 W; 50 Hz", "divided the peak power by √2; that applies to current and pd, not power"), ("34 W; 100 Hz", "the mean power is half the peak power, and the power peaks twice in each cycle")],
     r"Mean power \(= I_{rms}^2R = \frac12I_0^2R\), half of the peak power: ~24 W~. The power has two peaks in each cycle of the supply, so one cycle lasts ~20 ms~ and the frequency is \(\dfrac{1}{0.020} = 50\text{ Hz}\).", diff=3, pos="A", kind="graph")

S = "3.7.5.6"
_g = graph([[(0, 0), (4, 200)]], "I² / 10⁴ A²", "power wasted / kW", 4.2, 250, [0, 1, 2, 3, 4], [0, 50, 100, 150, 200, 250])
calc("P37-1813", r"The graph shows how the power wasted in a transmission cable varies with the square of the current \(I\) in it.<br>" + _g + r"<br>A power of ~10 MW~ is supplied to this cable at ~100 kV~. How much power is wasted in the cable?",
     50, 2, "kW", [(0.5, "multiplied the resistance by the current, not the current squared"), (100, "took the wasted power to be proportional to the current: half of 200 A gives half of 200 kW"), (200, "read off the greatest power shown without finding the current")],
     r"\(I = \dfrac PV = \dfrac{10 \times 10^6}{100 \times 10^3} = 100\text{ A}\), so \(I^2 = 1 \times 10^4\text{ A}^2\). The graph gives ~50 kW~.", kind="graph")

# ================================================================== 3.8
S = "3.8.1.2"
_g = graph([[(0, 0), (100, 500)]], "(1/d²) / m⁻²", "corrected count rate / min⁻¹", 105, 600, [0, 20, 40, 60, 80, 100], [0, 100, 200, 300, 400, 500, 600])
calc("P38-214", r"A detector is placed at several distances \(d\) from a small gamma source. The graph shows how the count rate, corrected for background, varies with \(\dfrac{1}{d^2}\). The background count rate is ~30 min-1~.<br>" + _g + r"<br>What count rate does the detector record when it is ~0.25 m~ from the source?",
     110, 2, "min-1", [(50, "subtracted the background; the recorded count rate includes it"), (80, "gave the corrected count rate, without adding the background"), (230, "took the count rate to be proportional to 1/d")],
     r"\(\dfrac{1}{0.25^2} = 16\text{ m}^{-2}\). The gradient is \(\dfrac{500}{100} = 5.0\), so the corrected count rate is \(5.0 \times 16 = 80\text{ min}^{-1}\). The detector also records the background: \(80 + 30 = 110\text{ min}^{-1}\).", diff=3, kind="graph")

S = "3.8.1.3"
_g = graph([curve(lambda t: 800 * 2 ** (-t / 2), 0, 4, 32), curve(lambda t: 200 * 2 ** (-t / 4), 0, 4, 32)], "time / h", "activity / Bq", 4.2, 900, [0, 1, 2, 3, 4], [0, 100, 200, 300, 400, 500, 600, 700, 800], labels=[(1.3, 580, "X"), (1.3, 225, "Y")], h=260)
assert 800 / 2 ** 4 == 200 / 2 ** 2
calc("P38-315", "The graph shows how the activities of two radioactive samples, X and Y, vary with time.<br>" + _g + "<br>How long after the start will the activities of the two samples be equal?",
     8, 2, "h", [(4, "this is when X's activity equals Y's initial activity"), (6, "used only the time for X to fall to 100 Bq, Y's activity at 4 h"), (12, "added the two half-lives and doubled the result")],
     r"The half-life of X is ~2 h~ and that of Y is ~4 h~. After ~8 h~, X has gone through 4 half-lives: \(\dfrac{800}{16} = 50\text{ Bq}\). Y has gone through 2: \(\dfrac{200}{4} = 50\text{ Bq}\).", diff=3, kind="graph")

S = "3.8.1.6"
_b = _smooth([(20, 8.0), (30, 8.38), (40, 8.6), (56, 8.79), (75, 8.75), (100, 8.6), (140, 8.4), (160, 8.27), (180, 8.12), (200, 7.96), (220, 7.785), (240, 7.6), (260, 7.4)])
_b = [q for q in _b if q[0] <= 240]
_g = graph([_b], "nucleon number", "average binding energy per nucleon / MeV", 250, 9.0, [20, 40, 60, 80, 100, 120, 140, 160, 180, 200, 220, 240], [7.0, 7.2, 7.4, 7.6, 7.8, 8.0, 8.2, 8.4, 8.6, 8.8, 9.0], xmin=20, ymin=7.0, points=[(100, 8.6), (140, 8.4), (240, 7.6)], labels=[(108, 8.68, "R"), (149, 8.48, "Q"), (231, 7.5, "P")], w=420, h=290)
calc("P38-614", "The graph shows how the average binding energy per nucleon varies with nucleon number. Nucleus P, with 240 nucleons, splits into nucleus Q, with 140 nucleons, and nucleus R, with 100 nucleons.<br>" + _g + "<br>How much energy is released?",
     140 * 8.4 + 100 * 8.6 - 240 * 7.6, 2, "MeV", [(1.8, "added the two changes in binding energy per nucleon, without the numbers of nucleons"), (9.4, "added and subtracted the values per nucleon, without the numbers of nucleons"), (140 * 8.4 + 100 * 8.6, "found the total binding energy of Q and R, without subtracting that of P")],
     r"Total binding energy of Q and R: \(140 \times 8.4 + 100 \times 8.6 = 2036\text{ MeV}\). Binding energy of P: \(240 \times 7.6 = 1824\text{ MeV}\). Energy released \(= 2036 - 1824 = 212\text{ MeV}\), about \(210\text{ MeV}\).", kind="graph")

S = "3.8.1.7"
_st = lambda t: 0.8 if t < 3 else 0.4 if t > 6 else 0.8 - 0.4 * (u := (t - 3) / 3) ** 2 * (3 - 2 * u)
_g = _say(graph([curve(_st, 0, 9, 90), [(3, 0), (3, 1)], [(6, 0), (6, 1)]], "time", "power", 9.2, 1.15, [], [], dashed=(1, 2), labels=[(1.5, 1.0, "stage 1"), (4.5, 1.0, "stage 2"), (7.5, 1.0, "stage 3")]), "Dashed vertical lines separate the three stages")
word("P38-715", "The graph shows how the power output of a nuclear reactor varies with time. The power is steady in stage 1, falls in stage 2, and is steady in stage 3.<br>" + _g + "<br>On average, how many neutrons from each fission go on to cause another fission in stages 1, 2 and 3?",
     "stage 1: 1; stage 2: less than 1; stage 3: 1", [("stage 1: 1; stage 2: less than 1; stage 3: less than 1", "the power is steady in stage 3, so each fission must lead to one more; it's just that fewer happen each second"), ("stage 1: more than 1; stage 2: 1; stage 3: less than 1", "with more than 1 the power would rise in stage 1, and with exactly 1 it would be steady in stage 2"), ("stage 1: more than 1; stage 2: less than 1; stage 3: 1", "with more than 1 the power would rise in stage 1")],
     "Whenever the power is steady, on average exactly one neutron from each fission causes another fission, whatever the power. In stage 2 the number of fissions per second is falling, so the average is less than 1.", kind="graph")

S = "3.8.1.8"
word("P38-813", r"Used reactor fuel contains equal numbers of nuclei of two nuclides, X and Y. X has a half-life of ~30 years~ and Y has a half-life of ~24000 years~. Which row compares their activities?",
     "at first: X is about 800 times more active; after 1000 years: Y is more active", [("at first: X is about 800 times more active; after 1000 years: X is more active", "after 1000 years X has gone through about 33 half-lives, so almost none is left"),
     ("at first: Y is about 800 times more active; after 1000 years: X is more active", "activity is λN, and a short half-life means a large decay constant"), ("at first: Y is about 800 times more active; after 1000 years: Y is more active", "activity is λN, and X has the larger decay constant")],
     r"\(A = \lambda N = \dfrac{N\ln2}{T_{1/2}}\), so with equal \(N\) the activity of X is \(\dfrac{24\,000}{30} = 800\) times greater. After 1000 years X has gone through about 33 half-lives and its activity has almost gone, while Y's has hardly changed.", diff=3)
_f = lambda t: 100 + 800 * 2 ** (-t / 10)
_g = graph([curve(_f, 0, 60, 60)], "time / years", "activity / 10¹² Bq", 63, 1000, [0, 10, 20, 30, 40, 50, 60], [0, 100, 200, 300, 400, 500, 600, 700, 800, 900, 1000], h=270)
_n = -10 * math.log2(350 / 800); _m = -10 * math.log2((900 / math.e - 100) / 800)
calc("P38-814", r"A sample of radioactive waste contains two nuclides. One has a very long half-life, and its activity stays at ~1.0e14 Bq~. The graph shows how the total activity of the sample varies with time.<br>" + _g + "<br>What is the half-life of the other nuclide?",
     10, 2, "years", [(_n, "found the time for the total activity to halve, without subtracting the long-lived nuclide"), (_m, "found the time for the total activity to fall to 1/e of its initial value"), (20, "used the time for two half-lives, 800 to 200, as one")],
     r"Subtract the constant ~100~ units. The activity of the other nuclide is ~800~ units at the start. It is ~400~ when the total is ~500~, which is at ~10 years~.", diff=3, kind="graph")

# ================================================================== 3.12
S = "3.12.1.2"
_g = graph([[(0, 0), (500, 1.76)]], "accelerating pd / V", "v² / 10¹⁴ m² s⁻²", 525, 2.0, [0, 100, 200, 300, 400, 500], [0, 0.4, 0.8, 1.2, 1.6, 2.0])
word("P312-212", r"Electrons of mass \(m\) and charge \(e\) are accelerated from rest in an electron gun. The graph shows how the square of their final speed \(v\) varies with the accelerating pd.<br>" + _g + "<br>What is the gradient of the graph equal to?",
     r"\(\dfrac{2e}{m}\)", [(r"\(\dfrac{e}{2m}\)", "divided by 2 instead of multiplying when rearranging ½mv² = eV"), (r"\(\dfrac{e}{m}\)", "left out the ½ in the kinetic energy"), (r"\(\dfrac{2m}{e}\)", "turned the fraction upside down")],
     r"\(\frac12mv^2 = eV\), so \(v^2 = \dfrac{2e}{m}V\). The gradient is \(\dfrac{2e}{m}\), about \(3.5 \times 10^{11}\text{ C kg}^{-1}\).", kind="graph", pos="C")

S = "3.12.1.3"
_g = graph([[(0, 0), (25, 1.5)]], "(1/r) / m⁻¹", "B / mT", 26.5, 1.8, [0, 5, 10, 15, 20, 25], [0, 0.3, 0.6, 0.9, 1.2, 1.5, 1.8])
_v = (6e-5) ** 2 * 1.76e11 / 2
calc("P312-311", r"In a fine-beam tube, electrons are accelerated from rest through a constant pd and then move in a circle in a uniform magnetic field. The graph shows how the flux density \(B\) needed varies with \(\dfrac1r\), where \(r\) is the radius of the circle.<br>" + _g + "<br>What is the accelerating pd?",
     _v, 2, "V", [(_v / 2, "squared the ½ as well as the speed in the kinetic energy"), (_v * 2, "left out the ½ in the kinetic energy"), (_v * 4, "moved the ½ to the wrong side when rearranging")],
     r"\(\dfrac{mv^2}{r} = Bev\) and \(\frac12mv^2 = eV\) give \(V = \dfrac{(Br)^2}{2} \times \dfrac em\). The gradient is \(Br = \dfrac{1.5 \times 10^{-3}}{25} = 6.0 \times 10^{-5}\text{ T m}\). \(V = \dfrac{(6.0 \times 10^{-5})^2 \times 1.76 \times 10^{11}}{2} = 320\text{ V}\).", diff=3, kind="graph")

S = "3.12.2.2"
word("P312-614", r"In a double-slit experiment with coherent light, each slit on its own gives an intensity \(I\) at the centre of the screen. Intensity is proportional to the square of the amplitude. Suppose that corpuscles from both slits could reach the centre. Which row gives the intensity there with both slits open, according to each theory?",
     r"wave theory: \(4I\); corpuscular theory: \(2I\)", [(r"wave theory: \(2I\); corpuscular theory: \(2I\)", "waves in phase add their amplitudes, and doubling the amplitude makes the intensity 4 times greater"), (r"wave theory: \(2I\); corpuscular theory: \(4I\)", "this is the wrong way round: numbers of corpuscles simply add"), (r"wave theory: \(4I\); corpuscular theory: \(4I\)", "twice as many corpuscles arrive, which doubles the intensity")],
     r"The waves arrive in phase at the centre, so the amplitude doubles and the intensity becomes \(2^2 = 4\) times greater. In the corpuscular theory twice as many corpuscles arrive, so the intensity only doubles.", diff=3)

S = "3.12.2.6"
_g = graph([curve(lambda x: 8 * 2 ** (-(x - 0.5) / 0.05), 0.5, 0.75, 50)], "gap between tip and surface / nm", "tunnelling current / nA", 0.76, 9, [0.50, 0.55, 0.60, 0.65, 0.70, 0.75], [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], xmin=0.5)
word("P312-1013", r"The graph shows how the current in a scanning tunnelling microscope varies with the gap between the tip and the surface.<br>" + _g + r"<br>The tip moves across the surface at a constant height, and the current rises from ~2 nA~ to ~8 nA~. What has the tip passed over?",
     r"a bump ~0.10 nm~ high", [(r"a bump ~0.05 nm~ high", "the current doubles for each 0.05 nm; here it becomes 4 times greater"), (r"a dip ~0.05 nm~ deep", "a dip would make the gap wider and the current smaller; the current has also doubled twice"), (r"a dip ~0.10 nm~ deep", "a dip would make the gap wider and the current smaller")],
     r"The gap is ~0.60 nm~ when the current is ~2 nA~ and ~0.50 nm~ when it is ~8 nA~. The gap has become ~0.10 nm~ smaller, so the surface is ~0.10 nm~ higher.", kind="graph")

S = "3.12.3.3"
_gm = lambda v: 1 / (1 - v * v) ** 0.5
_g = graph([curve(_gm, 0, 0.98, 98)], "speed as a fraction of c", "t / t₀", 1.0, 5.2, [0, 0.2, 0.4, 0.6, 0.8, 1.0], [0, 1, 2, 3, 4, 5], points=[(3 ** 0.5 / 2, 2)], labels=[(0.79, 2.15, "P")], h=260)
word("P312-1311", r"The graph shows how the ratio \(\dfrac{t}{t_0}\) of dilated time to proper time varies with speed.<br>" + _g + r"<br>A beam of unstable particles moves at the speed marked P. The half-life of the particles at rest is ~1.5 μs~. What fraction of the particles is left after ~6.0 μs~ in the laboratory?",
     r"\(\dfrac14\)", [(r"\(\dfrac{1}{256}\)", "halved the half-life; moving particles last longer in the laboratory"), (r"\(\dfrac{1}{16}\)", "ignored time dilation"), (r"\(\dfrac12\)", "found the number of half-lives, 2, and took the fraction as 1/2 instead of 1/2²")],
     r"At P, \(\dfrac{t}{t_0} = 2\), so the half-life in the laboratory is ~3.0 μs~. In ~6.0 μs~ there are 2 half-lives, and \(\left(\frac12\right)^2 = \frac14\) of the particles are left.", diff=3, pos="C", kind="graph")

S = "3.12.3.5"
_g = graph([curve(_gm, 0, 0.98, 98)], "speed as a fraction of c", "m / m₀", 1.0, 5.2, [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6, 0.7, 0.8, 0.9, 1.0], [0, 1, 2, 3, 4, 5], h=280, w=420)
_u = lambda k: (1 - 1 / k ** 2) ** 0.5
calc("P312-1514", r"The graph shows how the ratio of the mass \(m\) of a particle to its rest mass \(m_0\) varies with its speed.<br>" + _g + "<br>At what speed is the kinetic energy of the particle 1.5 times its rest energy?",
     _u(2.5), 2, "c", [(0.6, "used 1 − v/c = 1/2.5 instead of 1 − v²/c² = 1/2.5²"), (_u(1.5), "took the ratio as 1.5, leaving out the rest energy"), (_u(2.5) ** 2, "left out the final square root")],
     r"Total energy \(= mc^2 = E_k + m_0c^2 = 2.5m_0c^2\), so \(\dfrac{m}{m_0} = 2.5\). The graph gives a speed of about \(0.92c\).", kind="graph")

# ================================================================== choosing between graphs
_choose = lambda id, q, key, wrong, sol, diff=3: word(id, q, key, wrong, sol, diff=diff, kind="graph")
_ln = lambda f, a=0.0, b=0.95, n=60: [(round(a + (b - a) * k / n, 4), round(f(a + (b - a) * k / n), 4)) for k in range(n + 1)]

S = "3.2.2.1"
_h = lambda x: 0.32 / x - 0.4
_choose("P32-820", r"Light of different wavelengths λ falls in turn on a metal surface. The longest wavelengths used release no electrons. Which graph shows how the maximum kinetic energy E of the photoelectrons varies with wavelength?",
    _say(_mini(_ln(_h, 0.25, 0.8), "E", "λ"), "a curve that falls less and less steeply and meets the λ axis"), [(_say(_mini([(0.25, 0.88), (0.8, 0)], "E", "λ"), "a straight line that falls and meets the λ axis"), "E falls in a straight line with decreasing frequency, but frequency is inversely proportional to wavelength"),
    (_say(_mini([(0.3, 0), (0.9, 0.88)], "E", "λ"), "a straight line that rises from a point on the λ axis"), "this is the shape for E against frequency"), (_say(_mini(_ln(lambda x: 0.22 / x, 0.25), "E", "λ"), "a curve that falls less and less steeply and never meets the λ axis"), "this is the photon energy; the work function must be subtracted, so there is a longest wavelength that releases electrons")],
    r"\(E = \dfrac{hc}{\lambda} - \phi\). As \(\lambda\) increases \(E\) falls along a curve, and it reaches zero at the threshold wavelength.")

S = "3.3.1.1"
_w = lambda f: D.mini_graph([_ln(f, 0, 0.95, 90)], "t", "y")
_g = D.mini_graph([_ln(lambda x: 0.7 * math.sin(2 * pi * x / 0.8), 0, 0.95, 90)], "x", "y").replace("</svg>", '<circle cx="99.6" cy="60" r="3" class="ln" style="fill:currentColor"/><text x="104" y="54" class="tk">P</text></svg>').replace("</desc>", ". P is the point on the string where the curve first crosses the x axis after the start, going downwards</desc>")
_choose("P33-118", "A wave travels to the right along a string. The graph shows the displacement y of the string against distance x at time t = 0. P is a point on the string.<br>" + _g + "<br>Which graph shows how the displacement of P varies with time t?",
    _say(_w(lambda t: 0.7 * math.sin(2 * pi * t / 0.8)), "starts at zero and first goes up"), [(_say(_w(lambda t: -0.7 * math.sin(2 * pi * t / 0.8)), "starts at zero and first goes down"), "the string to the left of P arrives at P next, and it has a positive displacement; this is right for a wave moving to the left"),
    (_say(_w(lambda t: 0.7 * math.cos(2 * pi * t / 0.8)), "starts at its greatest positive value"), "the displacement of P is zero at t = 0"), (_say(_w(lambda t: -0.7 * math.cos(2 * pi * t / 0.8)), "starts at its greatest negative value"), "the displacement of P is zero at t = 0")],
    "At t = 0 the displacement of P is zero. The wave moves to the right, so the crest just to the left of P reaches it next. P first moves up.")

S = "3.4.1.3"
_v = [(0, 0.5), (0.35, 0.5), (0.95, -0.5)]
_s1 = lambda t: 0.5 * t if t <= 0.35 else 0.5 * t - (t - 0.35) ** 2 / 1.2
_k3 = 2.6
_choose("P34-317", "The graph shows how the velocity v of an object varies with time t.<br>" + D.mini_graph([_v], "t", "v") + "<br>The displacement s is zero at t = 0. Which graph shows how s varies with time?",
    _say(D.mini_graph([_ln(lambda t: _k3 * _s1(t))], "t", "s"), "a straight line rising from the origin, then a curve that rises to a maximum and falls"), [(_say(D.mini_graph([_ln(lambda t: _k3 * (_s1(t) if t <= 0.65 else _s1(0.65)))], "t", "s"), "a straight line rising from the origin, then a curve that levels off and stays level"), "the velocity becomes negative, so the object moves back towards its starting point"),
    (_say(D.mini_graph([[(0, 0), (0.35, 0.455), (0.65, 0.65), (0.95, 0.455)]], "t", "s"), "straight sections: rising, rising less steeply, then falling"), "the velocity changes steadily after the first stage, so the displacement graph is a curve there"), (_say(D.mini_graph([[(0, 0.65), (0.35, 0.65), (0.95, -0.65)]], "t", "s"), "level, then a straight line falling through zero"), "this has the shape of the velocity graph; the displacement is the area under it")],
    "While v is constant, s rises in a straight line. As v falls, the graph gets less steep. It is level when v is zero, and s then falls as v becomes negative.")

S = "3.4.1.4"
_vt = 0.5; _up = 1.056; _dn = math.acosh(1 / math.cos(_up))  # equal distances up and down, drag ∝ v²
_kk = (_up + _dn) / 0.95; _t0 = _up / _kk
_tv = lambda t: _vt * math.tan(_kk * (_t0 - t)) if t < _t0 else -_vt * math.tanh(_kk * (t - _t0))
_choose("P34-416", "A light ball is thrown vertically upwards. Air resistance is not negligible. Which graph shows how the velocity v of the ball varies with time t until just before it lands? Upwards is positive.",
    _say(D.mini_graph([_ln(_tv)], "t", "v"), "starts positive and falls steeply, then falls less and less steeply through zero and levels off at a negative value"), [(_say(D.mini_graph([[(0, 0.75), (0.95, -0.75)]], "t", "v"), "a straight line from positive to negative"), "this is the graph without air resistance, when the acceleration is constant"),
    (_say(D.mini_graph([_ln(lambda t: 0.7 - 1.45 * (t / 0.95) ** 2.2)], "t", "v"), "starts positive and falls slowly at first, then more and more steeply through zero to a negative value"), "on the way up drag acts downwards with the weight, so the acceleration is greatest at the start"), (_say(D.mini_graph([_ln(lambda t: abs(_tv(t)))], "t", "v"), "starts positive and falls steeply to zero, then rises and levels off at a positive value"), "this shows the speed; the velocity is negative on the way down")],
    "On the way up, weight and drag both act downwards, so the velocity changes most quickly at the start. The drag gets smaller as the ball slows. On the way down drag opposes the weight, so the acceleration falls and the velocity levels off towards a terminal value.")

S = "3.5.1.2"
_choose("P35-218", "A silicon diode, connected in forward bias, is in series with a fixed resistor and a variable supply. Which graph shows how the current I in the circuit varies with the pd V of the supply?",
    _say(_mini([(0, 0), (0.3, 0)] + _ln(lambda x: 1.3 * (x - 0.36) + 0.03 * math.exp(-(x - 0.36) / 0.06) if x > 0.36 else 0.03 * ((x - 0.3) / 0.06) ** 2 * 1.0, 0.3, 0.95, 60), "I", "V"), "zero at first, then a straight line that rises steadily"), [(_say(_mini([(0, 0), (0.95, 0.8)], "I", "V"), "a straight line from the origin"), "this ignores the diode, which hardly conducts until the pd across it is about 0.6 V"),
    (_say(_mini([(0, 0), (0.3, 0)] + _ln(lambda x: 0.8 * (1 - math.exp(-(x - 0.3) / 0.12)), 0.3), "I", "V"), "zero at first, then a curve that rises steeply and levels off"), "nothing limits the current to a fixed value; the resistor makes it rise in proportion to the extra pd"), (_say(_mini(_ln(lambda x: 0.8 * (1 - math.exp(-x / 0.25))), "I", "V"), "a curve that rises from the origin and gets less steep"), "this is the shape for a filament lamp")],
    "The diode hardly conducts until the pd across it is about 0.6 V. Above this, the pd across the diode stays almost constant, so the rest of the supply pd is across the resistor. The current then rises in a straight line, as Ohm's law gives for the resistor.")

S = "3.5.1.5"
_choose("P35-519", "A fixed resistor and a variable resistor are connected in series across a supply of constant pd and negligible internal resistance. Which graph shows how the pd V across the variable resistor varies with its resistance R, starting from R = 0?",
    _say(_mini(_ln(lambda x: 0.9 * x / (x + 0.18)), "V", "R"), "a curve that rises from the origin and gets less steep"), [(_say(_mini([(0, 0), (0.95, 0.8)], "V", "R"), "a straight line from the origin"), "this would need a constant current, but the current falls as R increases"),
    (_say(_mini(_ln(lambda x: 0.9 * 0.18 / (x + 0.18)), "V", "R"), "a curve that falls from its greatest value and gets less steep"), "this is the shape for the pd across the fixed resistor"), (_say(_mini([(0, 0.7), (0.95, 0.7)], "V", "R"), "level"), "only the pd of the supply is constant; it is shared between the two resistors")],
    r"\(V = \dfrac{R}{R + R_{fixed}}V_{supply}\). \(V\) is zero when \(R\) is zero and approaches the supply pd when \(R\) is much larger than the fixed resistance.", diff=2)

S = "3.6.1.3"
_choose("P36-318", "The graph shows how the displacement x of an object moving with simple harmonic motion varies with time t over one period.<br>" + D.mini_graph([_ln(lambda t: 0.75 * math.cos(2 * pi * t / 0.95), n=90)], "t", "x") + "<br>Which graph shows how its kinetic energy E varies with time over the same period?",
    _say(_mini(_ln(lambda t: 0.8 * math.sin(2 * pi * t / 0.95) ** 2, n=90), "E"), "starts at zero and has two peaks, with zeros at the start, middle and end"), [(_say(_mini(_ln(lambda t: 0.8 * math.cos(2 * pi * t / 0.95) ** 2, n=90), "E"), "starts at its greatest value, and is greatest at the start, middle and end, with two zeros between"), "this is the potential energy, which is greatest when the displacement is greatest"),
    (_say(_mini(_ln(lambda t: 0.8 * math.sin(pi * t / 0.95) ** 2, n=90), "E"), "starts at zero and has one peak, in the middle"), "the object passes through the centre twice in each period, so the kinetic energy has two peaks"), (_say(_mini(_ln(lambda t: 0.4 + 0.4 * math.cos(2 * pi * t / 0.95), n=90), "E"), "starts at its greatest value, falls to zero in the middle and returns to its greatest value"), "the object is at rest when its displacement is greatest, so its kinetic energy is zero at the start")],
    "At the start the displacement is greatest, so the object is at rest and E is zero. It moves fastest each time it passes through zero displacement, which happens twice in each period.")

S = "3.6.2.2"
_choose("P36-619", "A fixed mass of an ideal gas is compressed at constant temperature. Which graph shows how the product pV of its pressure p and volume V varies with p?",
    _say(_mini([(0.15, 0.55), (0.95, 0.55)], "pV", "p"), "a horizontal line"), [(_say(_mini([(0.15, 0.13), (0.95, 0.82)], "pV", "p"), "a straight line rising, in line with the origin"), "this would need V to stay constant; V falls as p rises"), (_say(_mini(_ln(lambda x: 0.13 / x, 0.15), "pV", "p"), "a curve that falls and gets less steep"), "this is the shape for V against p"),
    (_say(_mini([(0.15, 0.82), (0.95, 0.13)], "pV", "p"), "a straight line falling"), "V falls as p rises, but the product stays the same")],
    r"\(pV = nRT\). The amount of gas and the temperature are constant, so \(pV\) has the same value at every pressure.", diff=2)

S = "3.7.2.3"
_pot = lambda a, b: _ln(lambda x: -(a / x + b / (1 - x)), 0.08, 0.95, 160)
_clip = lambda pts, lo=-0.95: [(x, y) for x, y in pts if y >= lo]
_pl = lambda pts, t: _say(D.mini_graph([pts], "distance", "V", xlab_up=pts[-1][1] < 0), t)
_choose("P37-415", "A moon has a much smaller mass than its planet. Which graph shows how the gravitational potential V varies along the straight line from the surface of the planet to the surface of the moon? Distance is measured from the centre of the planet.",
    _pl(_clip(_pot(0.13, 0.015)), "always negative; rises from a large negative value to a maximum close to the moon, then falls a little"), [(_pl(_clip(_pot(0.06, 0.06)), "always negative; rises to a maximum half-way, then falls by the same amount"), "this is right for two objects of equal mass"),
    (_pl([(x, round(y + 0.5, 4)) for x, y in _clip(_pot(0.13, 0.015))], "starts negative, rises through zero to a positive maximum close to the moon, then falls"), "both objects attract, so the potential is negative everywhere between them"), (_pl([(x, -y) for x, y in _clip(_pot(0.13, 0.015))], "always positive; falls from a large value to a minimum close to the moon, then rises a little"), "gravitational potential is negative: work must be done to move a mass to infinity, where the potential is zero")],
    "The potential is the sum of two negative terms, so it is negative everywhere. It is greatest (least negative) where the resultant field strength is zero, which is closer to the moon because its mass is smaller. It is most negative at the surface of the planet.")

S = "3.7.4.4"
_choose("P37-1216", "An uncharged capacitor is charged through a fixed resistor by a battery of constant emf and negligible internal resistance. Which graph shows how the current I in the resistor varies with the charge Q on the capacitor?",
    _say(_mini([(0, 0.8), (0.9, 0)], "I", "Q"), "a straight line that falls from its greatest value to zero"), [(_say(_mini(_ln(lambda x: 0.8 * math.exp(-x / 0.25)), "I", "Q"), "a curve that falls from its greatest value and gets less steep"), "this is the shape for current against time, not against charge"),
    (_say(_mini([(0, 0), (0.9, 0.8)], "I", "Q"), "a straight line rising from the origin"), "this is right while a capacitor discharges; during charging the current is greatest when Q is zero"), (_say(_mini([(0, 0.6), (0.9, 0.6)], "I", "Q"), "level"), "the pd across the resistor falls as the capacitor charges, so the current isn't constant")],
    r"The pd across the resistor is \(\varepsilon - \dfrac QC\), so \(I = \dfrac{\varepsilon}{R} - \dfrac{Q}{RC}\). This is a straight line with a negative gradient. The current is an exponential function of time, but not of charge.")

S = "3.8.1.3"
_choose("P38-316", "A rock contained only radioactive nuclei X when it formed. X decays to a stable nuclide Y, and all the nuclei stay in the rock. Which graph shows how the ratio r of the number of Y nuclei to the number of X nuclei varies with time t?",
    _say(_mini(_ln(lambda t: 0.055 * (2 ** (t / 0.23) - 1)), "r"), "a curve that starts at zero and rises more and more steeply"), [(_say(_mini(_ln(lambda t: 0.8 * (1 - 2 ** (-t / 0.23))), "r"), "a curve that starts at zero, rises less and less steeply and levels off"), "this is the shape for the number of Y nuclei; the number of X nuclei is also falling, towards zero"),
    (_say(_mini([(0, 0), (0.95, 0.85)], "r"), "a straight line rising from the origin"), "after 1, 2 and 3 half-lives the ratio is 1, 3 and 7, which isn't a straight line"), (_say(_mini(_ln(lambda t: 0.8 * 2 ** (-t / 0.23)), "r"), "a curve that starts at its greatest value and falls less and less steeply"), "this is the shape for the number of X nuclei; at first there are no Y nuclei, so the ratio starts at zero")],
    r"At \(t = 0\) there is no Y, so the ratio is 0. After 1, 2 and 3 half-lives the fractions of X left are \(\frac12\), \(\frac14\) and \(\frac18\), and the ratios are 1, 3 and 7. The ratio rises more and more steeply.")
