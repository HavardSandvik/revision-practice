# Harder questions for 3.1, 3.3 and 3.5, added after the examiner review found those banks easier than AQA papers.
# Loaded by physics_questions.py after pq_31/pq_33/pq_35 (shares their namespace: num, txt, est, graph, D, sine, lampI, ...).

# lamp and diode curves used here, the same as in pq_35.py
_lb = 2.826788367772317; _la = 0.30872565409072383
_n = 0.15 / math.log(10)

# ================================================================== 3.1.1 Units
S = "3.1.1"
txt("P31-113", S, "Which expression has the units of power? (F is a force, v a velocity, m a mass, a an acceleration and t a time.)",
    ['\\(Ft\\)', '\\(ma/t\\)', '\\(Fv\\)', '\\(mv^2t\\)'], "C",
    ['N s, the unit of momentum or impulse', 'N s⁻¹, the rate of change of force', None, 'J s, energy multiplied by time'],
    r"\(Fv\): \(\text{N} \times \text{m s}^{-1} = \text{J s}^{-1} = \text{W}\). Power is the rate of doing work, \(P = Fv\).", diff=2)

txt("P31-114", S, r"The period \(T\) of oscillation of a small liquid drop depends on its density \(\rho\), its radius \(r\) and the surface tension \(\gamma\) of the liquid (unit \(\text{N m}^{-1}\)). Which equation could be correct? (\(k\) is a dimensionless constant.)",
    ['\\(T = k\\sqrt{\\rho r^2/\\gamma}\\)', '\\(T = k\\sqrt{\\rho r^3/\\gamma}\\)', '\\(T = k\\sqrt{\\gamma/(\\rho r^3)}\\)', '\\(T = k\\rho r^3/\\gamma\\)'], "B",
    ['gives \\(\\text{s m}^{-1/2}\\)', None, 'gives \\(\\text{s}^{-1}\\), a frequency', 'gives \\(\\text{s}^2\\)'],
    r"\(\gamma\): \(\text{N m}^{-1} = \text{kg s}^{-2}\). \(\rho r^3/\gamma\): \(\text{kg m}^{-3} \times \text{m}^3 / \text{kg s}^{-2} = \text{s}^2\), so its square root is in seconds.", diff=3)

txt("P31-115", S, r"The speed \(v\) of waves on deep water depends only on the gravitational field strength \(g\) and the wavelength \(\lambda\): \(v = k\,g^a\lambda^b\), where \(k\) is a dimensionless constant. What are \(a\) and \(b\)?",
    [r"\(a = \tfrac12,\ b = \tfrac12\)", r"\(a = 1,\ b = 1\)", r"\(a = \tfrac12,\ b = -\tfrac12\)", r"\(a = 1,\ b = -1\)"], "A",
    [None, r"gives \(\text{m}^2\text{ s}^{-2}\)", r"gives \(\text{s}^{-1}\)", r"gives \(\text{s}^{-2}\)"],
    r"\(g^a\lambda^b\): \(\text{m}^{a+b}\text{ s}^{-2a}\). Matching \(\text{m s}^{-1}\): \(-2a = -1\), so \(a = \tfrac12\); \(a + b = 1\), so \(b = \tfrac12\).", diff=3, ordered=True)

txt("P31-116", S, "Which quantity has the same SI base units as the Young modulus?",
    ['spring constant', 'energy per unit length', 'power per unit area', 'pressure'], "D",
    ['\\(\\text{N m}^{-1} = \\text{kg s}^{-2}\\)', '\\(\\text{J m}^{-1} = \\text{N} = \\text{kg m s}^{-2}\\)', '\\(\\text{W m}^{-2} = \\text{kg s}^{-3}\\)', None],
    r"Young modulus \(=\) stress/strain; strain has no units, so it has the units of stress, \(\text{N m}^{-2} = \text{Pa} = \text{kg m}^{-1}\text{ s}^{-2}\), the same as pressure.", diff=2)

# ================================================================== 3.1.2 Limitations of physical measurements
S = "3.1.2"
pg = 0.5 + 2 * 100 * 0.2 / 35.8
num("P31-213", S, r"A student finds \(g\) using \(T = 2\pi\sqrt{l/g}\). The length is \(0.800\text{ m} \pm 0.5\%\). The time for 20 oscillations is \(35.8 \pm 0.2\text{ s}\). What is the percentage uncertainty in \(g\)?",
    [1.1, 1.6, 2.1, 23], pg, 2, U["pc"],
    ["forgot to double the uncertainty in T", None, "doubled the uncertainty in l as well", "applied the 0.2 s to a single period"],
    r"\(g = 4\pi^2 l/T^2\). Timing: \(0.2/35.8 = 0.56\%\) (the same for one period). \(0.5 + 2 \times 0.56 = 1.6\%\).", diff=3,
    wrongvals={0: 0.5 + 100 * 0.2 / 35.8, 2: 1.0 + 2 * 100 * 0.2 / 35.8, 3: 0.5 + 2 * 100 * 0.2 / 1.79})

num("P31-214", S, r"A resistor has \(V = 6.0 \pm 0.1\text{ V}\) across it and \(I = 0.40 \pm 0.02\text{ A}\) through it. What is the absolute uncertainty in its resistance?",
    [0.25, 0.75, 1.0, 5.0], 15 * (0.1 / 6.0 + 0.02 / 0.40), 2, r"\ \Omega",
    ["divided ΔV by I", "ignored the uncertainty in V", None, "divided ΔV by ΔI"],
    r"\(R = 15\ \Omega\). Percentage uncertainty \(= 1.7\% + 5.0\% = 6.7\%\); \(6.7\%\) of \(15\ \Omega\) is \(\pm 1.0\ \Omega\).", diff=2,
    wrongvals={0: 0.1 / 0.4, 1: 15 * 0.05, 3: 0.1 / 0.02})

num("P31-215", S, r"The diameter of a ball bearing is \(20.0 \pm 0.1\text{ mm}\). What is the percentage uncertainty in its volume?",
    [0.17, 0.5, 1.5, 3.0], 3 * 0.5, 2, U["pc"],
    ["divided by 3 instead of multiplying", "forgot that V ∝ d³", None, "used the radius, 10.0 mm, with the same ±0.1 mm"],
    r"\(0.1/20.0 = 0.5\%\). \(V \propto d^3\), so \(3 \times 0.5 = 1.5\%\).", diff=2,
    wrongvals={0: 0.5 / 3, 1: 0.5, 3: 3 * 1.0})

gv = 2 * 1.20 / 0.50 ** 2; pu = 100 * 0.01 / 1.20 + 2 * 100 * 0.01 / 0.50
assert abs(gv * pu / 100 - 0.46) < 0.01
txt("P31-216", S, r"A student calculates \(g = 2h/t^2\) from \(h = 1.20 \pm 0.01\text{ m}\) and \(t = 0.50 \pm 0.01\text{ s}\). Which result is correctly stated?",
    [r"\(g = 9.6 \pm 0.5\text{ m s}^{-2}\)", r"\(g = 9.6 \pm 0.2\text{ m s}^{-2}\)", r"\(g = 9.60 \pm 0.08\text{ m s}^{-2}\)", r"\(g = 9.6 \pm 0.9\text{ m s}^{-2}\)"], "A",
    [None, "used the 2% in t once and ignored h", "used only the uncertainty in h", "doubled the combined uncertainty"],
    r"\(g = 2 \times 1.20/0.50^2 = 9.6\text{ m s}^{-2}\). Percentage uncertainty \(= 0.8\% + 2 \times 2\% = 4.8\%\), which is \(\pm 0.46\), so \(\pm 0.5\text{ m s}^{-2}\).", diff=3, ordered=True)

# ================================================================== 3.1.3 Estimation
S = "3.1.3"
est("P31-313", "What is the order of magnitude of the kinetic energy of a family car travelling at motorway speed?", [2, 4, 6, 8], 6, r"\text{ J}", 0.5 * 1500 * 31 ** 2,
    [], r"Mass about \(1500\text{ kg}\), speed about \(31\text{ m s}^{-1}\) (70 mph): \(\tfrac12 \times 1500 \times 31^2 \approx 7 \times 10^5\text{ J}\), nearest \(10^6\text{ J}\).", diff=2)
est("P31-314", r"A phone charges for one hour with a current of about \(1\text{ A}\). What is the order of magnitude of the number of electrons that flow through the cable?", [16, 18, 20, 22], 22, "", 1 * 3600 / 1.6e-19,
    [], r"\(Q = It \approx 1 \times 3600 = 3600\text{ C}\); \(N = Q/e \approx 2 \times 10^{22}\), nearest \(10^{22}\).", diff=2)
est("P31-315", "A walker climbs a 3000 m mountain in about 5 hours. What is the order of magnitude of the average useful power they develop against gravity?", [0, 2, 4, 6], 2, r"\text{ W}", 70 * 9.81 * 3000 / (5 * 3600),
    [], r"\(P = mgh/t \approx 70 \times 9.8 \times 3000/18\,000 \approx 110\text{ W}\), nearest \(10^2\text{ W}\).", diff=2)

txt("P31-316", S, r"Atmospheric pressure at the Earth's surface is about \(1 \times 10^5\text{ Pa}\) and the Earth's radius is \(6.4 \times 10^6\text{ m}\). What is the order of magnitude of the mass of the atmosphere?",
    [r"\(10^{16}\text{ kg}\)", r"\(10^{18}\text{ kg}\)", r"\(10^{20}\text{ kg}\)", r"\(10^{22}\text{ kg}\)"], "B",
    ["too small by a factor of about 500", None, "too large by a factor of about 20", "too large by a factor of about 2000"],
    r"The atmosphere's weight is supported by the surface: \(W = pA = 10^5 \times 4\pi(6.4 \times 10^6)^2 \approx 5 \times 10^{19}\text{ N}\). \(m = W/g \approx 5 \times 10^{18}\text{ kg}\), so of order \(10^{18}\text{ kg}\).", kind="estimate", diff=3, ordered=True)
assert 1e18 < 1e5 * 4 * pi * 6.4e6 ** 2 / 9.81 < 1e19

# ================================================================== 3.3.1.1 Progressive waves
S = "3.3.1.1"
num("P33-113", S, r"Two points on a progressive wave \(0.15\text{ m}\) apart oscillate with a phase difference of \(\dfrac{\pi}{3}\text{ rad}\). The frequency is \(200\text{ Hz}\). What is the wave speed?",
    [30, 60, 90, 180], 0.15 * 6 * 200, 2, U["ms"],
    ["took 0.15 m as the wavelength", "took 0.15 m as half a wavelength", "treated π rad as a whole cycle", None],
    r"\(\pi/3\) is \(1/6\) of a cycle, so \(\lambda = 6 \times 0.15 = 0.90\text{ m}\). \(v = f\lambda = 200 \times 0.90 = 180\text{ m s}^{-1}\).", diff=3,
    wrongvals={0: 0.15 * 200, 1: 0.30 * 200, 2: 0.45 * 200})

gx = graph([sine(3, 1.2, 1.8)], "distance / m", "displacement / mm", 1.9, 4, [0, 0.3, 0.6, 0.9, 1.2, 1.5, 1.8], [-4, -2, 0, 2, 4], ymin=-4, w=330, h=200)
gt = graph([sine(3, 4.0, 6.0)], "time / ms", "displacement / mm", 6.3, 4, [0, 1, 2, 3, 4, 5, 6], [-4, -2, 0, 2, 4], ymin=-4, w=330, h=200)
num("P33-114", S, "Graph 1 shows the displacement of a wave against distance at one instant. Graph 2 shows the displacement of one particle against time.<br>Graph 1<br>" + gx + "<br>Graph 2<br>" + gt + "<br>What is the speed of the wave?",
    [4.8e-3, 150, 300, 450], 1.2 / 4e-3, 2, U["ms"],
    ["multiplied wavelength by period", "used 1.2 m with the 8 ms the time axis could suggest for two cycles", None, "used the 1.8 m shown on graph 1 as the wavelength"],
    r"From graph 1, \(\lambda = 1.2\text{ m}\). From graph 2, \(T = 4.0\text{ ms}\), so \(f = 250\text{ Hz}\). \(v = f\lambda = 250 \times 1.2 = 300\text{ m s}^{-1}\).", kind="graph", diff=2,
    wrongvals={0: 1.2 * 4e-3, 1: 0.6 / 4e-3, 3: 1.8 / 4e-3})
PQ[-1]["why"][1] = "took the wavelength as 0.6 m (half a cycle)"

num("P33-116", S, r"A buoy on the sea rises from its lowest position to its highest position in \(1.5\text{ s}\). The wave crests are \(12\text{ m}\) apart. What is the speed of the waves?",
    [2.0, 4.0, 8.0, 18], 12 / 3.0, 2, U["ms"],
    ["took the period as 6 s", None, "took the period as 1.5 s", "multiplied the wavelength by 1.5 s"],
    r"Lowest to highest is half a cycle, so \(T = 3.0\text{ s}\). \(v = \lambda/T = 12/3.0 = 4.0\text{ m s}^{-1}\).", diff=2,
    wrongvals={0: 12 / 6, 2: 12 / 1.5, 3: 12 * 1.5})

# ================================================================== 3.3.1.2 Longitudinal and transverse waves
S = "3.3.1.2"
txt("P33-213", S, "Which list contains only waves that can be polarised?",
    ["light, sound in air, microwaves", "radio waves, seismic S-waves, light", "ultrasound, light, X-rays", "seismic P-waves, light, radio waves"], "B",
    ["sound in air is longitudinal", None, "ultrasound is longitudinal", "P-waves are longitudinal"],
    "Only transverse waves can be polarised. Sound (including ultrasound) and seismic P-waves are longitudinal; all electromagnetic waves and S-waves are transverse.", diff=2)

lg = graph([sine(2, 1.0, 1.0)], "position along wave / m", "displacement / mm", 1.05, 3, [0, 0.25, 0.5, 0.75, 1.0], [-2, 0, 2], ymin=-3, xmin=-0.08,
           labels=[(0.03, 0.7, "P"), (0.25, 2.5, "Q"), (0.5, 0.6, "R"), (0.75, -2.6, "S")], points=[(0.0, 0.0), (0.25, 2.0), (0.5, 0.0), (0.75, -2.0)], w=340, h=210)
txt("P33-214", S, "The graph shows the displacement of air particles against position for a sound wave at one instant. A positive displacement is to the right.<br>" + lg + "<br>Which point is at the centre of a compression?",
    ["P", "Q", "R", "S"], "C",
    ["here the particles on either side move apart: the centre of a rarefaction", "a particle with maximum displacement is midway between a compression and a rarefaction", None, "a particle with maximum displacement is midway between a compression and a rarefaction"],
    "At R, particles just to the left are displaced right (towards R) and particles just to the right are displaced left (towards R), so they crowd together: a compression. At P the opposite happens: a rarefaction.", kind="graph", diff=3, ordered=True)

dq = 20 / (1 / 4.5e3 - 1 / 8.0e3)
num("P33-215", S, r"After an earthquake, P-waves travel at \(8.0\text{ km s}^{-1}\) and S-waves at \(4.5\text{ km s}^{-1}\). A seismometer records the S-waves \(20\text{ s}\) after the P-waves. How far away is the earthquake?",
    [9.0e4, 1.6e5, 2.06e5, 2.5e5], dq, 3, U["m"],
    ["used the S-wave speed only", "used the P-wave speed only", None, "added the two speeds"],
    r"\(\dfrac{d}{4.5} - \dfrac{d}{8.0} = 20\text{ s}\) (\(d\) in km), so \(d = 20/0.0972 = 206\text{ km} = 2.06 \times 10^5\text{ m}\).", diff=3,
    wrongvals={0: 20 * 4.5e3, 1: 20 * 8.0e3, 3: 20 * 12.5e3})

# ================================================================== 3.3.1.3 Superposition and stationary waves
S = "3.3.1.3"
num("P33-313", S, r"A string vibrates in a stationary wave with three loops at \(180\text{ Hz}\). The tension is increased to four times its value, with the length unchanged. At what frequency does the string now vibrate with three loops?",
    [90, 180, 360, 720], 180 * 2, 2, r"\text{ Hz}",
    ["inverted the effect of tension", "assumed the frequency depends only on the length", None, "took f ∝ T instead of f ∝ √T"],
    r"\(f = \dfrac{n}{2l}\sqrt{T/\mu}\). Quadrupling \(T\) doubles \(f\): \(360\text{ Hz}\).", diff=2,
    wrongvals={0: 90, 1: 180, 3: 720})

Tm = 0.50 * 9.81; f1h = 1 / (2 * 0.90) * math.sqrt(Tm / 1.2e-3)
num("P33-314", S, r"A string of mass per unit length \(1.2 \times 10^{-3}\text{ kg m}^{-1}\) passes over a pulley and is kept taut by a \(0.50\text{ kg}\) mass hanging from it. The vibrating length is \(0.90\text{ m}\). What is the frequency of the first harmonic?",
    [11.3, 35.5, 71.0, 107], f1h, 3, r"\text{ Hz}",
    ["used the mass, 0.50, as the tension", None, "used λ = l instead of 2l", "this is the third harmonic"],
    r"\(T = mg = 4.91\text{ N}\). \(f_1 = \dfrac{1}{2l}\sqrt{T/\mu} = \dfrac{1}{1.80}\sqrt{4.91/1.2 \times 10^{-3}} = 35.5\text{ Hz}\).", diff=3,
    wrongvals={0: 1 / 1.8 * math.sqrt(0.5 / 1.2e-3), 2: 2 * f1h, 3: 3 * f1h})

num("P33-315", S, r"A string fixed at both ends can vibrate in stationary waves at \(240\text{ Hz}\) and at \(300\text{ Hz}\), and at no frequency in between. What is its first-harmonic frequency?",
    [30, 60, 120, 240], 300 - 240, 2, r"\text{ Hz}",
    ["halved the difference", None, "took 240 Hz as the second harmonic", "took the lower frequency as the first harmonic"],
    r"Harmonics are whole-number multiples of \(f_1\), so adjacent harmonics differ by \(f_1\): \(300 - 240 = 60\text{ Hz}\) (240 Hz and 300 Hz are the 4th and 5th).", diff=3,
    wrongvals={0: 30, 2: 120, 3: 240})

num("P33-316", S, r"Sound from a loudspeaker is reflected from a wall, forming a stationary wave. A microphone moved towards the wall detects minima \(0.17\text{ m}\) apart. The speed of sound is \(340\text{ m s}^{-1}\). What is the frequency?",
    [57.8, 500, 1000, 2000], 340 / 0.34, 2, r"\text{ Hz}",
    ["multiplied speed by the spacing", "took the wavelength as 4 × 0.17 m", None, "took the wavelength as 0.17 m"],
    r"Adjacent nodes are \(\lambda/2\) apart, so \(\lambda = 0.34\text{ m}\). \(f = 340/0.34 = 1000\text{ Hz}\).", diff=2,
    wrongvals={0: 340 * 0.17, 1: 340 / 0.68, 3: 340 / 0.17})

# ================================================================== 3.3.2.1 Interference
S = "3.3.2.1"
num("P33-413", S, r"In a Young's double-slit experiment, the slit separation is halved and the slit-to-screen distance is increased from \(1.5\text{ m}\) to \(2.0\text{ m}\). By what factor does the fringe spacing change?",
    [0.667, 1.33, 2.67, 5.33], 2 * 2.0 / 1.5, 3, "",
    ["treated w as proportional to s", "ignored the change in slit separation", None, "took w ∝ 1/s²"],
    r"\(w = \lambda D/s\). Halving \(s\) doubles \(w\); \(D\) rises by \(4/3\). Overall \(2 \times 4/3 = 2.67\).", diff=2,
    wrongvals={0: 0.5 * 4 / 3, 1: 4 / 3, 3: 4 * 4 / 3})

num("P33-414", S, r"A double-slit experiment is set up in air and then the whole apparatus is immersed in water of refractive index \(1.33\). By what factor does the fringe spacing change?",
    [0.565, 0.752, 1.00, 1.33], 1 / 1.33, 3, "",
    ["divided by n twice", None, "assumed nothing changes because the frequency is unchanged", "multiplied by n"],
    r"The frequency is unchanged but the speed falls by a factor \(n\), so \(\lambda\) in water is \(\lambda/n\). \(w = \lambda D/s\), so \(w\) is multiplied by \(1/1.33 = 0.752\).", diff=3,
    wrongvals={0: 1 / 1.33 ** 2, 2: 1.0, 3: 1.33})

Dq = 5.0e-3 * 0.30e-3 / 633e-9
num("P33-415", S, r"Laser light of wavelength \(633\text{ nm}\) passes through two slits \(0.30\text{ mm}\) apart. At what distance from the slits should the screen be placed to give a fringe spacing of \(5.0\text{ mm}\)?",
    [1.18, 2.37, 4.74, 2370], Dq, 3, U["m"],
    ["used half the slit separation", None, "used twice the slit separation", "left the fringe spacing in mm"],
    r"\(D = ws/\lambda = 5.0 \times 10^{-3} \times 0.30 \times 10^{-3} / 633 \times 10^{-9} = 2.37\text{ m}\).", diff=2,
    wrongvals={0: Dq / 2, 2: 2 * Dq, 3: 5.0 * 0.30e-3 / 633e-9})

lw = 10.8e-3 / 5 * 0.50e-3 / 1.8
num("P33-416", S, r"In a double-slit experiment the slits are \(0.50\text{ mm}\) apart and the screen is \(1.8\text{ m}\) away. The distance from the second bright fringe on one side of the central maximum to the third bright fringe on the other side is \(10.8\text{ mm}\). What is the wavelength?",
    [500e-9, 600e-9, 750e-9, 3000e-9], lw, 2, U["m"],
    ["counted six fringe spacings", None, "counted four fringe spacings", "took 10.8 mm as one fringe spacing"],
    r"The distance spans \(2 + 3 = 5\) fringe spacings, so \(w = 2.16\text{ mm}\). \(\lambda = ws/D = 2.16 \times 10^{-3} \times 0.50 \times 10^{-3}/1.8 = 6.0 \times 10^{-7}\text{ m}\).", diff=3,
    wrongvals={0: 10.8e-3 / 6 * 0.5e-3 / 1.8, 2: 10.8e-3 / 4 * 0.5e-3 / 1.8, 3: 10.8e-3 * 0.5e-3 / 1.8})

# ================================================================== 3.3.2.2 Diffraction
S = "3.3.2.2"
dg = 1e-3 / 300; nmax = int(dg / 590e-9)
txt("P33-514", S, r"White light (wavelengths \(400\)–\(700\text{ nm}\)) falls normally on a grating with \(500\text{ lines mm}^{-1}\). What is the highest order in which the complete visible spectrum is seen?",
    ["1", "2", "3", "4"], "B",
    ["stopped at the first order without checking the second", None, "used a mid-spectrum wavelength (550 nm): d/λ = 3.6", "used the violet end (400 nm): d/λ = 5"],
    r"\(d = 2.0 \times 10^{-6}\text{ m}\). For red (700 nm): second order \(\sin\theta = 0.70\), possible; third order \(\sin\theta = 1.05\), impossible. So order 2.", diff=2, ordered=True)

fct = 2 * 450 / 650
num("P33-515", S, r"Red light (\(650\text{ nm}\)) passes through a single slit. The light is changed to blue (\(450\text{ nm}\)) and the slit width is halved. The width of the central maximum is proportional to \(\lambda/a\), where \(a\) is the slit width. By what factor does the width change?",
    [0.346, 0.692, 1.38, 2.89], fct, 3, "",
    ["multiplied by the new slit width ratio instead of dividing", "ignored the change in slit width", None, "inverted the wavelength ratio"],
    r"The central maximum width is proportional to \(\lambda/a\): \(\dfrac{450}{650} \times 2 = 1.38\).", diff=3,
    wrongvals={0: 0.5 * 450 / 650, 1: 450 / 650, 3: 2 * 650 / 450})

s1 = 532e-9 * 3e5; th = lambda n: math.degrees(math.asin(n * s1))
num("P33-516", S, r"Green light of wavelength \(532\text{ nm}\) is incident normally on a grating with \(300\text{ lines mm}^{-1}\). What is the angle between the two first-order maxima?",
    [9.18, 18.4, 37.2, 57.2], 2 * th(1), 3, r"^\circ",
    ["this is the angle of one first-order maximum from the normal", None, "this is the angle between the second-order maxima", "this is the angle between the third-order maxima"],
    r"\(d = 3.33 \times 10^{-6}\text{ m}\); \(\sin\theta = \lambda/d = 0.160\), \(\theta = 9.18^\circ\). The angle between the two first orders is \(2\theta = 18.4^\circ\).", diff=2,
    wrongvals={0: th(1), 2: 2 * th(2), 3: 2 * th(3)})

# ================================================================== 3.3.2.3 Refraction, total internal reflection and fibres
S = "3.3.2.3"
rg = math.degrees(math.asin(math.sin(math.radians(60)) / 1.5)); rw = math.degrees(math.asin(math.sin(math.radians(60)) / 1.33))
num("P33-613", S, r"A ray in air strikes a flat glass plate (\(n = 1.50\)) at \(60^\circ\) to the normal. The plate rests on water (\(n = 1.33\)), and the ray passes through the glass into the water. What is the angle of refraction in the water?",
    [30.8, 35.3, 40.6, 49.4], rw, 3, r"^\circ",
    ["used 1.33 sin r_glass = 1.50 sin r_water (indices swapped)", "this is the angle in the glass", None, "gave the angle to the surface, not the normal"],
    r"For parallel boundaries \(n\sin\theta\) is the same in every layer: \(1.33\sin r = 1.00\sin 60^\circ\), so \(\sin r = 0.651\) and \(r = 40.6^\circ\).", diff=3,
    wrongvals={0: math.degrees(math.asin(1.33 * math.sin(math.radians(rg)) / 1.5)), 1: rg, 3: 90 - rw})

L = 1000; dt = L * 1.50 / 3e8 * (1.50 / 1.45 - 1)
num("P33-614", S, r"An optical fibre is \(1.0\text{ km}\) long, with core index \(1.50\) and cladding index \(1.45\). One ray travels along the axis; another reflects at the critical angle all the way. A ray at the critical angle travels a path \(n_{\text{core}}/n_{\text{clad}}\) times longer. What is the difference in their travel times?",
    [1.72e-7, 5.00e-6, 5.17e-6, 1.72e-4], dt, 3, U["s"],
    [None, "this is the travel time of the axial ray", "this is the travel time of the longer ray", "used 1.0 km as 10⁶ m"],
    r"Axial time \(= Ln/c = 1000 \times 1.50/3.00 \times 10^8 = 5.00\ \mu\text{s}\). The other ray takes \(1.50/1.45\) times as long: \(5.17\ \mu\text{s}\). Difference \(= 1.72 \times 10^{-7}\text{ s}\): this is modal dispersion.", diff=3,
    wrongvals={1: L * 1.5 / 3e8, 2: L * 1.5 / 3e8 * 1.5 / 1.45, 3: 1e6 * 1.5 / 3e8 * (1.5 / 1.45 - 1)})

nl = 3.00e8 / 2.26e8; rl = math.degrees(math.asin(math.sin(math.radians(45)) / nl))
num("P33-615", S, r"Light travels at \(2.26 \times 10^8\text{ m s}^{-1}\) in a liquid. A ray in air strikes the liquid surface at \(45^\circ\) to the normal. What is the angle of refraction?",
    [32.2, 33.9, 57.8, 69.8], rl, 3, r"^\circ",
    [None, "divided the angle by n", "gave the angle to the surface", "used n = v/c"],
    r"\(n = c/v = 1.33\). \(\sin r = \sin 45^\circ/1.33 = 0.533\), so \(r = 32.2^\circ\).", diff=2,
    wrongvals={1: 45 / nl, 2: 90 - rl, 3: math.degrees(math.asin(math.sin(math.radians(45)) / (2.26 / 3.00)))})

nliq = 1.50 * math.sin(math.radians(62))
num("P33-616", S, r"Light in glass of refractive index \(1.50\) is totally internally reflected at a boundary with a liquid for all angles of incidence above \(62^\circ\). What is the refractive index of the liquid?",
    [1.13, 1.32, 1.70, 3.20], nliq, 3, "",
    ["used 1/sin 62°, as if the light were going into air", None, "divided by sin 62° instead of multiplying", "divided by cos 62°"],
    r"\(\sin\theta_c = n_{\text{liquid}}/n_{\text{glass}}\), so \(n_{\text{liquid}} = 1.50 \sin 62^\circ = 1.32\).", diff=2,
    wrongvals={0: 1 / math.sin(math.radians(62)), 2: 1.5 / math.sin(math.radians(62)), 3: 1.5 / math.cos(math.radians(62))})

# ================================================================== 3.5.1.1 Basics of electricity
S = "3.5.1.1"
num("P35-113", S, r"A phone battery has an emf of \(3.7\text{ V}\) and a capacity of \(3000\text{ mA h}\). How much energy does it store when fully charged?",
    [2.92e3, 1.11e4, 4.00e4, 4.00e7], 3.7 * 3.0 * 3600, 3, U["J"],
    ["divided the charge by the emf", "multiplied mA h by V without converting to coulombs", None, "ignored the milli prefix"],
    r"\(Q = 3.0\text{ A} \times 3600\text{ s} = 1.08 \times 10^4\text{ C}\). \(E = QV = 1.08 \times 10^4 \times 3.7 = 4.00 \times 10^4\text{ J}\).", diff=2,
    wrongvals={0: 3.0 * 3600 / 3.7, 1: 3000 * 3.7, 3: 3.7 * 3000 * 3600})

it2 = graph([[(0, 0.2), (3, 0.2), (3, 0.5), (5, 0.5), (9, 0)]], "time / s", "current / A", 9.5, 0.6, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], [0, 0.1, 0.2, 0.3, 0.4, 0.5, 0.6])
num("P35-114", S, "The graph shows how the current in a component varies with time.<br>" + it2 + "<br>What is the total charge that flows in the 9.0 s shown?",
    [1.6, 2.0, 2.6, 3.6], 0.6 + 1.0 + 1.0, 2, r"\text{ C}",
    ["left out the final triangle", "left out the first 3 s", None, "treated the final section as a rectangle"],
    r"Area under the graph: \(0.2 \times 3 + 0.5 \times 2 + \tfrac12 \times 0.5 \times 4 = 0.6 + 1.0 + 1.0 = 2.6\text{ C}\).", kind="graph", diff=2,
    wrongvals={0: 1.6, 1: 2.0, 3: 3.6})

txt("P35-115", S, r"In an electron gun, electrons are accelerated through a pd of \(2.0\text{ kV}\) and form a beam carrying a current of \(5.0\text{ mA}\). Which row gives the number of electrons per second in the beam and the energy gained by each electron?",
    [r"\(3.1 \times 10^{16}\text{ s}^{-1}\); \(3.2 \times 10^{-16}\text{ J}\)", r"\(3.1 \times 10^{19}\text{ s}^{-1}\); \(3.2 \times 10^{-16}\text{ J}\)", r"\(3.1 \times 10^{16}\text{ s}^{-1}\); \(3.2 \times 10^{-19}\text{ J}\)", r"\(8.0 \times 10^{-22}\text{ s}^{-1}\); \(1.25 \times 10^{22}\text{ J}\)"], "A",
    [None, "ignored the milli prefix on the current", "ignored the kilo prefix on the pd", "multiplied by e instead of dividing, and divided V by e"],
    r"Electrons per second \(= I/e = 5.0 \times 10^{-3}/1.60 \times 10^{-19} = 3.1 \times 10^{16}\). Energy each \(= eV = 1.60 \times 10^{-19} \times 2000 = 3.2 \times 10^{-16}\text{ J}\).", diff=3, ordered=True)
assert abs(5e-3 / 1.6e-19 - 3.125e16) < 1e13 and abs(1.6e-19 * 2000 - 3.2e-16) < 1e-20

num("P35-116", S, r"A lightning stroke transfers \(25\text{ C}\) of charge through a pd of \(5.0 \times 10^8\text{ V}\) in \(0.20\text{ ms}\). What is the average power?",
    [1.25e10, 6.25e10, 6.25e13, 6.25e16], 25 * 5e8 / 0.2e-3, 3, U["W"],
    ["this is the energy, not the power", "used 0.20 s for the time", None, "used 0.20 µs for the time"],
    r"\(E = QV = 25 \times 5.0 \times 10^8 = 1.25 \times 10^{10}\text{ J}\). \(P = E/t = 1.25 \times 10^{10}/2.0 \times 10^{-4} = 6.25 \times 10^{13}\text{ W}\).", diff=2,
    wrongvals={0: 25 * 5e8, 1: 25 * 5e8 / 0.2, 3: 25 * 5e8 / 0.2e-6})

# ================================================================== 3.5.1.2 Current–voltage characteristics
S = "3.5.1.2"
IL3 = lampI(3.0)
assert abs(IL3 - 0.24) < 0.006
num("P35-213", S, r"The graph shows the I–V characteristic of a filament lamp. The lamp is connected in parallel with a \(20\ \Omega\) resistor across a \(3.0\text{ V}\) supply of negligible internal resistance.<br>" + lamp2 + "<br>What is the current drawn from the supply?",
    [0.090, 0.15, 0.24, 0.39], 0.24 + 3.0 / 20, 2, r"\text{ A}",
    ["subtracted the currents", "this is the resistor's current only", "this is the lamp's current only", None],
    r"From the graph the lamp takes \(0.24\text{ A}\) at \(3.0\text{ V}\). The resistor takes \(3.0/20 = 0.15\text{ A}\). Total \(= 0.39\text{ A}\).", kind="graph", diff=3,
    wrongvals={0: 0.24 - 0.15, 1: 0.15, 2: 0.24})

dio2 = graph([[(0, 0)] + [(v / 100, 0.020 * math.exp((v / 100 - 0.75) / _n)) for v in range(40, 80)]], "V / V", "I / A", 0.85, 0.04, [0, 0.2, 0.4, 0.6, 0.8], [0, 0.01, 0.02, 0.03, 0.04])
num("P35-214", S, r"The graph shows the forward characteristic of a silicon diode.<br>" + dio2 + r"<br>The diode is connected in series with a resistor R across a \(2.0\text{ V}\) supply of negligible internal resistance. The current is \(20\text{ mA}\). What is the resistance of R?",
    [37.5, 62.5, 100, 138], (2.0 - 0.75) / 0.020, 3, r"\ \Omega",
    ["this is the resistance of the diode", None, "ignored the pd across the diode", "added the diode's pd instead of subtracting"],
    r"From the graph, \(20\text{ mA}\) flows when the diode has \(0.75\text{ V}\) across it. R has \(2.0 - 0.75 = 1.25\text{ V}\): \(R = 1.25/0.020 = 62.5\ \Omega\).", kind="graph", diff=3,
    wrongvals={0: 0.75 / 0.02, 2: 2.0 / 0.02, 3: 2.75 / 0.02})

num("P35-216", S, r"Two identical filament lamps with the I–V characteristic shown are connected in series across a \(4.0\text{ V}\) supply of negligible internal resistance.<br>" + lamp2 + "<br>What is the total power dissipated in the two lamps?",
    [0.38, 0.76, 1.1, 1.8], 4.0 * 0.19, 2, U["W"],
    ["this is the power in one lamp", None, "assumed each lamp has the full 4.0 V", "used the current at 6.0 V across 6.0 V"],
    r"Each lamp has \(2.0\text{ V}\), so from the graph \(I = 0.19\text{ A}\). Total power \(= 4.0 \times 0.19 = 0.76\text{ W}\).", kind="graph", diff=2,
    wrongvals={0: 2.0 * 0.19, 2: 4.0 * 0.27, 3: 6.0 * 0.30})
assert abs(lampI(2.0) - 0.19) < 0.005 and abs(lampI(4.0) - 0.27) < 0.006

# ================================================================== 3.5.1.3 Resistivity
S = "3.5.1.3"
Rc = 4.9e-7 * 2.0 / (pi * 0.10e-3 ** 2)
num("P35-313", S, r"A constantan wire is \(2.0\text{ m}\) long with a diameter of \(0.20\text{ mm}\) (resistivity \(4.9 \times 10^{-7}\ \Omega\text{ m}\)). It is cut into two equal halves, which are connected in parallel. What is the resistance of the combination?",
    [7.80, 15.6, 31.2, 62.4], Rc / 4, 3, r"\ \Omega",
    [None, "this is the resistance of one half", "this is the resistance of the whole wire", "doubled the whole wire's resistance"],
    r"Whole wire: \(R = \rho L/A = 4.9 \times 10^{-7} \times 2.0/\pi(0.10 \times 10^{-3})^2 = 31.2\ \Omega\). Each half is \(15.6\ \Omega\); two in parallel give \(7.80\ \Omega\).", diff=3,
    wrongvals={1: Rc / 2, 2: Rc, 3: 2 * Rc})

txt("P35-314", S, "A metal wire and an NTC thermistor have equal resistances at 20 °C. They are connected in series across a fixed supply, and both are heated to 60 °C. What happens to the pd across the thermistor?",
    ["It increases.", "It decreases.", "It stays the same, because the two changes cancel.", "It falls to zero."], "B",
    ["the thermistor's resistance falls while the wire's rises", None, "both changes reduce the thermistor's share", "the thermistor still has some resistance"],
    "The thermistor's resistance falls and the wire's rises, so the thermistor takes a smaller share of the supply pd.", diff=3)

mr = 2.8e-8 * 2700 / (1.7e-8 * 8900)
num("P35-315", S, r"An aluminium wire and a copper wire have the same length and the same resistance. Resistivities: aluminium \(2.8 \times 10^{-8}\ \Omega\text{ m}\), copper \(1.7 \times 10^{-8}\ \Omega\text{ m}\). Densities: aluminium \(2700\text{ kg m}^{-3}\), copper \(8900\text{ kg m}^{-3}\). What is \(\dfrac{\text{mass of aluminium wire}}{\text{mass of copper wire}}\)?",
    [0.303, 0.500, 1.65, 2.00], mr, 3, "",
    ["used the density ratio only", None, "used the resistivity ratio only", "inverted the ratio"],
    r"Same \(R\) and \(L\): \(A \propto \rho\), so \(A_{\text{Al}}/A_{\text{Cu}} = 2.8/1.7 = 1.65\). Mass \(\propto\) density \(\times A\): \(1.65 \times 2700/8900 = 0.500\).", diff=3,
    wrongvals={0: 2700 / 8900, 2: 2.8 / 1.7, 3: 1 / mr})

pr = 2 * 100 * 0.01 / 0.36 + 100 * 0.002 / 0.500 + 100 * 0.1 / 4.2
num("P35-316", S, r"In a resistivity experiment: diameter \(0.36 \pm 0.01\text{ mm}\), length \(0.500 \pm 0.002\text{ m}\), resistance \(4.2 \pm 0.1\ \Omega\). What is the percentage uncertainty in the resistivity?",
    [5.6, 8.3, 11.1, 16.7], pr, 2, U["pc"],
    ["forgot to double the diameter's uncertainty", None, "tripled the diameter's uncertainty", "doubled the total"],
    r"Diameter \(2.8\%\), doubled for \(d^2\): \(5.6\%\). Length \(0.4\%\). Resistance \(2.4\%\). Total \(8.3\%\).", diff=3,
    wrongvals={0: pr - 100 * 0.01 / 0.36, 2: pr + 100 * 0.01 / 0.36, 3: 2 * pr})

# ================================================================== 3.5.1.4 Circuits
S = "3.5.1.4"
num("P35-413", S, r"Three identical lamps, each treated as a constant \(8.0\ \Omega\) resistor, are connected to a \(12\text{ V}\) supply of negligible internal resistance: two in parallel, and that pair in series with the third. What is the power in the third lamp?",
    [2.0, 4.0, 8.0, 12], 1.0 ** 2 * 8, 2, U["W"],
    ["this is the power in each of the parallel lamps", "used the resistance of the parallel pair", None, "this is the total power"],
    r"Total resistance \(= 8.0 + 4.0 = 12\ \Omega\), so \(I = 1.0\text{ A}\). The series lamp: \(P = I^2R = 8.0\text{ W}\).", diff=2,
    wrongvals={0: 0.5 ** 2 * 8, 1: 1.0 ** 2 * 4, 3: 12 * 1.0})

bb = D.circuit([("batt", 40, 200, 40, 40, "", None), ("wire", 40, 40, 260, 40), ("wire", 40, 200, 260, 200),
                ("res", 120, 40, 120, 120, "120 Ω", (154, 84)), ("res", 120, 120, 120, 200, "80 Ω", (150, 164)),
                ("res", 260, 40, 260, 120, "300 Ω", (294, 84)), ("res", 260, 120, 260, 200, "X", (282, 164)),
                ("V", 260, 120, 120, 120, ""), ("dot", 120, 120), ("dot", 260, 120), ("dot", 120, 40), ("dot", 120, 200)], w=330, h=230,
               desc="Battery across two parallel branches: left branch 120 Ω (top) and 80 Ω (bottom); right branch 300 Ω (top) and resistor X (bottom); a voltmeter connects the midpoint of the left branch to the midpoint of the right branch")
num("P35-414", S, "The voltmeter reads zero.<br>" + bb + "<br>What is the resistance of X?",
    [200, 300, 450, 500], 300 * 80 / 120, 2, r"\ \Omega",
    [None, "assumed X equals the resistor above it", "inverted the ratio", "added the other three resistances"],
    r"Zero reading means the midpoints are at the same potential, so the ratios match: \(120/80 = 300/X\), giving \(X = 200\ \Omega\).", diff=3,
    wrongvals={1: 300, 2: 300 * 120 / 80, 3: 120 + 80 + 300})

num("P35-415", S, r"Four \(12\ \Omega\) resistors are joined end to end to form a square. What is the resistance between two adjacent corners?",
    [3.0, 9.0, 12, 48], par(12, 36), 2, r"\ \Omega",
    ["treated all four as in parallel", None, "took only the single resistor between those corners", "treated all four as in series"],
    r"Between adjacent corners there is one \(12\ \Omega\) resistor in parallel with the other three in series (\(36\ \Omega\)): \(12 \times 36/48 = 9.0\ \Omega\).", diff=3,
    wrongvals={0: 3.0, 2: 12, 3: 48})

txt("P35-416", S, "Lamp X is in series with a parallel pair of lamps, Y and Z, across a supply of negligible internal resistance. All the lamps are identical. Lamp Z's filament breaks. What happens to the brightness of X and Y?",
    ["X dimmer; Y brighter", "X brighter; Y dimmer", "both dimmer", "both brighter"], "A",
    [None, "the total resistance rises, so the current through X falls", "Y now gets a larger share of the supply pd", "the current through X falls"],
    r"Total resistance rises from \(1.5R\) to \(2R\), so the current through X falls: X dims. Y's pd rises from \(V/3\) to \(V/2\): Y brightens.", diff=3, ordered=True)

# ================================================================== 3.5.1.5 Potential divider
S = "3.5.1.5"
Rb = par(2.0, 1.0)
num("P35-508", S, r"Two \(2.0\text{ k}\Omega\) resistors are in series across a \(10\text{ V}\) supply of negligible internal resistance. A \(1.0\text{ k}\Omega\) load is connected across the lower resistor. What is the pd across the load?",
    [2.5, 3.3, 5.0, 7.5], 10 * Rb / (Rb + 2.0), 2, r"\text{ V}",
    [None, "replaced the lower resistor with the load instead of combining them", "ignored the load", "this is the pd across the upper resistor"],
    r"Lower resistor and load in parallel: \(2.0 \parallel 1.0 = 0.67\text{ k}\Omega\). \(V = 10 \times 0.67/2.67 = 2.5\text{ V}\).", diff=3,
    wrongvals={1: 10 / 3, 2: 5.0, 3: 10 - 10 * Rb / (Rb + 2.0)})

num("P35-513", S, r"An NTC thermistor has resistance \(3.0\text{ k}\Omega\) at \(20^\circ\text{C}\) and \(1.0\text{ k}\Omega\) at \(60^\circ\text{C}\). It is in series with a fixed resistor across a \(9.0\text{ V}\) supply. The fixed resistor is chosen so that the pd across the thermistor is \(3.0\text{ V}\) at \(60^\circ\text{C}\). What is the pd across the thermistor at \(20^\circ\text{C}\)?",
    [3.0, 4.5, 5.4, 6.75], 9.0 * 3.0 / 5.0, 2, r"\text{ V}",
    ["assumed it doesn't change", "assumed equal shares", None, "took the fixed resistor as 1.0 kΩ"],
    r"At \(60^\circ\text{C}\): the fixed resistor has \(6.0\text{ V}\), twice the thermistor's, so it is \(2.0\text{ k}\Omega\). At \(20^\circ\text{C}\): \(9.0 \times 3.0/5.0 = 5.4\text{ V}\).", diff=3,
    wrongvals={0: 3.0, 1: 4.5, 3: 9 * 3 / 4})

txt("P35-514", S, "An LDR and a fixed resistor are in series across a battery. A lamp switches on when the pd across the LDR rises above 4.0 V. What change makes the lamp switch on only when it is darker?",
    ["decrease the fixed resistance", "increase the fixed resistance", "increase the supply pd", "none: only the LDR affects when it switches"], "B",
    ["the LDR would reach 4.0 V sooner, in brighter light", None, "the LDR would reach 4.0 V sooner, in brighter light", "the fixed resistor sets the LDR's share of the pd"],
    "With a larger fixed resistor, the LDR's resistance must be higher (darker) before its share of the pd reaches 4.0 V.", diff=3)

txt("P35-515", S, r"A \(1.0\text{ k}\Omega\) resistor, a \(2.0\text{ k}\Omega\) potentiometer and another \(1.0\text{ k}\Omega\) resistor are in series across a \(12\text{ V}\) supply. The output is taken between the potentiometer's slider and the bottom of the chain. What is the range of output pd?",
    [r"\(0\) to \(12\text{ V}\)", r"\(0\) to \(6.0\text{ V}\)", r"\(3.0\) to \(6.0\text{ V}\)", r"\(3.0\) to \(9.0\text{ V}\)"], "D",
    ["the fixed resistors stop the output reaching 0 or 12 V", "gave the pd across the potentiometer alone", "this is the pd range across the potentiometer's lower part plus... the maximum is wrong", None],
    r"Current is constant: \(12/4.0\text{ k}\Omega = 3.0\text{ mA}\). Slider at the bottom of the potentiometer: \(1.0\text{ k}\Omega\) below, \(3.0\text{ V}\). At the top: \(3.0\text{ k}\Omega\) below, \(9.0\text{ V}\).", diff=3, ordered=True)
PQ[-1]["why"][2] = "the maximum includes the whole potentiometer: 3.0 kΩ below the slider gives 9.0 V"

num("P35-516", S, r"The thermistor with the resistance–temperature graph shown is in series with a fixed \(3.0\text{ k}\Omega\) resistor across a \(6.0\text{ V}\) supply.<br>" + th_g + r"<br>What is the pd across the fixed resistor at \(20^\circ\text{C}\)?",
    [2.81, 3.00, 3.19, 6.0], 6.0 * 3.0 / 6.4, 3, r"\text{ V}",
    [None, "assumed equal shares", "this is the pd across the thermistor", "assumed the full supply pd"],
    r"At \(20^\circ\text{C}\) the graph gives \(3.4\text{ k}\Omega\). \(V = 6.0 \times 3.0/6.4 = 2.81\text{ V}\).", kind="graph", diff=2,
    wrongvals={1: 3.0, 2: 6.0 * 3.4 / 6.4, 3: 6.0})

# ================================================================== 3.5.1.6 Emf and internal resistance
S = "3.5.1.6"
txt("P35-613", S, r"A car battery of emf \(12.0\text{ V}\) and internal resistance \(0.020\ \Omega\) supplies \(150\text{ A}\) to a starter motor. Which row gives the terminal pd and the power wasted inside the battery?",
    [r"\(9.0\text{ V}\); \(450\text{ W}\)", r"\(9.0\text{ V}\); \(1350\text{ W}\)", r"\(3.0\text{ V}\); \(450\text{ W}\)", r"\(12\text{ V}\); \(0\text{ W}\)"], "A",
    [None, "this is the power delivered to the motor", "3.0 V is the lost volts, not the terminal pd", "ignored the internal resistance"],
    r"Lost volts \(= Ir = 150 \times 0.020 = 3.0\text{ V}\), so terminal pd \(= 9.0\text{ V}\). Power wasted \(= I^2r = 150^2 \times 0.020 = 450\text{ W}\).", diff=3, ordered=True)

I4 = 6.0 / (5.0 + 1.0)
num("P35-614", S, r"Four cells, each of emf \(1.5\text{ V}\) and internal resistance \(0.25\ \Omega\), are connected in series to a \(5.0\ \Omega\) resistor. What is the terminal pd of the battery?",
    [1.0, 5.0, 5.71, 6.0], 6.0 - I4 * 1.0, 2, r"\text{ V}",
    ["this is the lost volts", None, "used the internal resistance of one cell only", "ignored the internal resistance"],
    r"Emf \(= 6.0\text{ V}\), \(r = 1.0\ \Omega\). \(I = 6.0/6.0 = 1.0\text{ A}\). Terminal pd \(= 6.0 - 1.0 \times 1.0 = 5.0\text{ V}\).", diff=2,
    wrongvals={0: 1.0, 2: 6.0 - 6.0 / 5.25 * 0.25, 3: 6.0})

rg_ = graph([[(0, 0.75), (10, 5.75)]], "R / Ω", "(1/I) / A⁻¹", 10.5, 6, [0, 2, 4, 6, 8, 10], [0, 1, 2, 3, 4, 5, 6])
txt("P35-615", S, r"In an experiment on a cell, the current \(I\) is measured for different external resistances \(R\). The graph shows \(1/I\) against \(R\).<br>" + rg_ + "<br>Which row gives the emf and the internal resistance of the cell?",
    [r"emf \(0.50\text{ V}\); \(r = 0.75\ \Omega\)", r"emf \(2.0\text{ V}\); \(r = 0.75\ \Omega\)", r"emf \(2.0\text{ V}\); \(r = 1.5\ \Omega\)", r"emf \(0.50\text{ V}\); \(r = 1.5\ \Omega\)"], "C",
    ["read the gradient and intercept directly as emf and r", "took the intercept itself as r", None, "took the gradient itself as the emf"],
    r"\(\varepsilon = I(R + r)\) gives \(\dfrac{1}{I} = \dfrac{R}{\varepsilon} + \dfrac{r}{\varepsilon}\). Gradient \(= 0.50 = 1/\varepsilon\), so \(\varepsilon = 2.0\text{ V}\). Intercept \(= 0.75 = r/\varepsilon\), so \(r = 1.5\ \Omega\).", kind="graph", diff=3, ordered=True)

num("P35-616", S, r"A battery of emf \(12.0\text{ V}\) and internal resistance \(2.0\ \Omega\) is being recharged: a charger drives a current of \(0.50\text{ A}\) into its positive terminal. What is the pd across the battery's terminals?",
    [11, 12, 13, 14], 12 + 0.5 * 2.0, 2, r"\text{ V}",
    ["used the discharging relation V = ε − Ir", "ignored the internal resistance", None, "doubled the pd across the internal resistance"],
    r"When charging, the charger must supply the emf plus the pd across the internal resistance: \(V = \varepsilon + Ir = 12.0 + 0.50 \times 2.0 = 13\text{ V}\).", diff=3,
    wrongvals={0: 11, 1: 12, 3: 14})

# ------------------------------------------------------------------ extra harder items (round 5)
S = "3.5.1.2"
rv_a = D.mini_graph([[(0, 0), (1, 0.9)]], "V", "R", zero_mid=False)
_R = lambda v: v / lampI(v) if v > 0 else _lb / _la
rv_b = D.mini_graph([[(k / 40, 0.9 * _R(6 * k / 40) / _R(6.0)) for k in range(41)]], "V", "R", zero_mid=False)
rv_c = D.mini_graph([[(0, 0.6), (1, 0.6)]], "V", "R", zero_mid=False)
rv_d = D.mini_graph([[(k / 40, 0.9 - 0.55 * math.tanh(2.2 * k / 40) / math.tanh(2.2)) for k in range(41)]], "V", "R", zero_mid=False)
txt("P35-217", S, "Which graph shows how the resistance R of a filament lamp varies with the potential difference V across it?",
    [rv_a, rv_b, rv_c, rv_d], "B",
    ["the cold filament still has resistance, so R isn't zero at V = 0", None, "this is an ohmic conductor at constant temperature", "the resistance rises, not falls, as the filament heats up"],
    "At low pd the filament is cool but still has resistance, so the graph starts above zero. As V rises the filament heats up and R increases.", kind="graph", diff=3, ordered=True)

S = "3.5.1.4"
Vn = 6 / (1 / 2 + 1 + 1 / 3)
S = "3.5.1.5"
R2s = 4.5e3; Rps = R2s * 6e3 / (R2s + 6e3)
assert abs(9.0 * Rps / (Rps + 2 * R2s) - 2.0) < 1e-9
num("P35-517", S, r"Two resistors \(R_1\) (upper) and \(R_2\) (lower) are in series across a \(9.0\text{ V}\) supply of negligible internal resistance. The pd across \(R_2\) is \(3.0\text{ V}\). When a \(6.0\text{ k}\Omega\) load is connected across \(R_2\), the pd across it falls to \(2.0\text{ V}\). What is \(R_2\)?",
    [3.0e3, 4.5e3, 9.0e3, 15e3], R2s, 2, r"\ \Omega",
    ["assumed the current is unchanged, so R₂ ∥ 6.0 kΩ = ⅔R₂", None, "this is R₁", "took R₁ = R₂"],
    r"Unloaded, \(R_1\) has twice the pd of \(R_2\), so \(R_1 = 2R_2\). Loaded, the split is \(2.0 : 7.0\), so \(R_2 \parallel 6.0\text{ k}\Omega = \tfrac27 R_1 = \tfrac47 R_2\). Then \(\dfrac{6.0R_2}{R_2 + 6.0} = \tfrac47 R_2\), giving \(R_2 + 6.0 = 10.5\) and \(R_2 = 4.5\text{ k}\Omega\).", diff=3,
    wrongvals={0: 3.0e3, 2: 9.0e3, 3: 15e3})
assert abs(3.0 * 6 / 9.0 - 2 / 3 * 3.0) < 1e-9 and abs(15 * 6 / 21 - 2 / 7 * 15) < 1e-9
