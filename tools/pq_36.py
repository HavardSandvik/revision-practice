# 3.6 Further mechanics and thermal physics. Loaded by physics_questions.py (uses calc, word, curve, graph).
import diagrams as D
from math import exp, log
R_ = 8.31; NA_ = 6.02e23; k_ = 1.38e-23

# ================================================================== 3.6.1.1 Circular motion
S = "3.6.1.1"
calc("P36-101", r"A washing machine drum spins at 1200 revolutions per minute. What is its angular speed?",
    1200 / 60 * 2 * pi, 3, "rad s-1",
    [(20, "found revolutions per second but left out the 2π"), (1200 / 60 * pi, "used π instead of 2π for one revolution"), (1200 * 2 * pi, "didn't convert minutes to seconds")],
    r"\(f = 1200/60 = 20\) revolutions per second, so \(\omega = 2\pi f = 2\pi \times 20 = 126\) rad s⁻¹.", diff=1)
word("P36-102", "An object moves in a horizontal circle at constant speed. Which statement is correct?",
    "Its acceleration has constant magnitude but changing direction.",
    [("Its acceleration is zero because its speed is constant.", "velocity is a vector: its direction changes, so there is an acceleration"),
     ("Its velocity is constant because its speed is constant.", "the direction of motion keeps changing, so velocity isn't constant"),
     ("The resultant force on it acts along the direction of motion.", "a force along the motion would change the speed; the resultant points to the centre")],
    "The direction of the velocity keeps changing, so there is an acceleration of fixed size v²/r. It always points towards the centre, so its direction changes as the object moves round.", diff=1, kind="recall")
calc("P36-103", r"A ~0.25 kg~ ball on a string moves at ~6.0 m s-1~ in a horizontal circle of radius ~0.80 m~ on a smooth table. What is the tension in the string?",
    0.25 * 36 / 0.8, 2, "N",
    [(0.25 * 6 / 0.8, "forgot to square the speed"), (0.25 * 36 * 0.8, "multiplied by the radius instead of dividing"), (36 / 0.8, "found the acceleration but didn't multiply by the mass")],
    r"The tension provides the centripetal force: \(F = \dfrac{mv^2}{r} = \dfrac{0.25 \times 6.0^2}{0.80} = 11\text{ N}\).", diff=1)
_v = sqrt(0.62 * g * 45)
calc("P36-104", r"A car goes round a level bend of radius ~45 m~. The maximum sideways friction force on the car is 0.62 of its weight. What is the greatest speed at which it can take the bend?",
    _v, 2, "m s-1",
    [(sqrt(0.62 * 45), "left out g"), (sqrt(g * 45), "took the maximum friction as equal to the whole weight"), (0.62 * g * 45, "forgot to take the square root")],
    r"Friction provides the centripetal force: \(0.62mg = \dfrac{mv^2}{r}\), so \(v = \sqrt{0.62 \times 9.81 \times 45} = 17\text{ m s}^{-1}\). The mass cancels.")
word("P36-105", "Two children sit on a rotating roundabout. Child P is twice as far from the axis as child Q. Which row compares P with Q?",
    "angular speed the same; acceleration of P is 2 × that of Q",
    [("angular speed the same; acceleration of P is ½ × that of Q", "used a = v²/r with the same v, but P moves faster than Q"),
     ("angular speed the same; acceleration of P is 4 × that of Q", "squared the radius: a = ω²r is proportional to r, not r²"),
     ("angular speed of P is 2 × that of Q; acceleration the same", "both go round once in the same time, so ω is the same")],
    "Every point on the roundabout has the same ω. Since a = ω²r, twice the radius gives twice the acceleration.", pos="B")
calc("P36-106", r"A ~900 kg~ car crosses the top of a hump-backed bridge, which is an arc of a vertical circle of radius ~30 m~, at ~11 m s-1~. What is the normal contact force from the road on the car at the top?",
    900 * g - 900 * 121 / 30, 2, "N",
    [(900 * 121 / 30, "gave the resultant (centripetal) force, not the contact force"), (900 * g, "ignored the circular motion and set the contact force equal to the weight"), (900 * g + 900 * 121 / 30, "added the centripetal force; that is the case at the bottom of a dip")],
    r"At the top the resultant force is towards the centre, so downwards: \(mg - N = \dfrac{mv^2}{r}\). \(N = 8829 - 3630 = 5.2 \times 10^3\text{ N}\).")
_fig = D.svg(300, 200, f'<circle cx="150" cy="100" r="72" class="sd dash" fill="none"/>' + D.ln(150, 100, 150, 172) + '<circle cx="150" cy="172" r="7" class="bx"/><circle cx="150" cy="28" r="7" class="bx"/><circle cx="150" cy="100" r="3" class="pvd"/>'
    + D.tx(166, 187, "Y", "start") + D.tx(166, 26, "X", "start") + D.tx(158, 142, "0.50 m", "start") + D.tx(158, 98, "O", "start"),
    "A ball on a string moves in a vertical circle of radius 0.50 m about a fixed point O. X is the highest point of the circle and Y is the lowest point.")
calc("P36-107", r"A ~0.20 kg~ ball on a light string moves in a vertical circle of radius ~0.50 m~.<br>" + _fig + r"<br>What is the smallest speed the ball can have at X if the string is to stay taut?",
    sqrt(g * 0.5), 2, "m s-1",
    [(sqrt(0.2 * g * 0.5), "left the mass in: it cancels"), (sqrt(2 * g * 0.5), "used v² = 2gr, which is for a fall through a height r"), (g * 0.5, "found v² but didn't take the square root")],
    r"At the smallest speed the tension at X is just zero, so the weight alone provides the centripetal force: \(mg = \dfrac{mv^2}{r}\), \(v = \sqrt{gr} = \sqrt{9.81 \times 0.50} = 2.2\text{ m s}^{-1}\).")
calc("P36-108", r"A pilot of mass ~70 kg~ flies in a vertical circle of radius ~600 m~. At the lowest point the speed is ~110 m s-1~. What is the force of the seat on the pilot at this point?",
    70 * g + 70 * 110 ** 2 / 600, 3, "N",
    [(70 * 110 ** 2 / 600 - 70 * g, "subtracted the weight; that applies at the top of the circle"), (70 * 110 ** 2 / 600, "gave the resultant force and left out the weight"), (70 * g, "gave the pilot's weight only")],
    r"At the lowest point the centre is above, so \(N - mg = \dfrac{mv^2}{r}\). \(N = 687 + 1412 = 2.10 \times 10^3\text{ N}\).")
_r = 6.37e6; _w = 2 * pi / 86400
calc("P36-109", r"The radius of the Earth is ~6.4e6 m~. What is the centripetal acceleration of a person standing on the equator, due to the rotation of the Earth?",
    _w ** 2 * 6.4e6, 2, "m s-2",
    [(6.4e6 / 86400 ** 2, "used ω = 1/T, leaving out the 2π"), (_w * 6.4e6, "found the speed ωr, not the acceleration ω²r"), (g, "gave the acceleration of free fall, which is mostly not used to keep the person in the circle")],
    r"\(\omega = \dfrac{2\pi}{24 \times 3600} = 7.27 \times 10^{-5}\text{ rad s}^{-1}\). \(a = \omega^2 r = (7.27 \times 10^{-5})^2 \times 6.4 \times 10^6 = 3.4 \times 10^{-2}\text{ m s}^{-2}\).")
_th = math.degrees(math.atan(9.0 ** 2 / (15 * g)))
_fig = D.svg(300, 190, D.ceiling(110, 190, 16) + D.ln(150, 16, 150, 160, "dm dash") + D.ln(150, 16, 216, 133, "sd") + '<path d="M219.3 132 A70 14 0 1 0 219.3 148" class="sd dash" fill="none"/>' + '<circle cx="220" cy="140" r="8" class="bx"/>' + D.tx(161, 62, "θ") + D.tx(232, 144, "m", "start"),
    "A conical pendulum. A bob of mass m hangs from a string fixed at the top. The bob moves in a horizontal circle so the string makes a constant angle θ with the vertical.")
word("P36-110", "The bob of a conical pendulum moves at constant speed in a horizontal circle. The string makes a constant angle θ with the vertical.<br>" + _fig + "<br>What is the centripetal acceleration of the bob?",
    r"\(g\tan\theta\)", [(r"\(g\sin\theta\)", "resolved the weight along the arc, as for a pendulum swinging in a plane"), (r"\(g\cos\theta\)", "used the component of g along the string"), (r"\(\dfrac{g}{\tan\theta}\)", "divided the two equations the wrong way up")],
    r"Vertically \(T\cos\theta = mg\); horizontally \(T\sin\theta = ma\). Dividing gives \(a = g\tan\theta\).", diff=3)
_f1 = graph([[(0, 0), (10, 8.0)]], "ω² / rad² s⁻²", "F / N", 11, 9, [0, 2, 4, 6, 8, 10], [0, 2, 4, 6, 8])
calc("P36-111", r"A mass moves in a horizontal circle of constant radius ~0.40 m~. The graph shows how the centripetal force \(F\) on it varies with the square of its angular speed \(\omega\).<br>" + _f1 + "<br>What is the mass?",
    0.8 / 0.4, 2, "kg", [(0.8 * 0.4, "multiplied the gradient by the radius instead of dividing"), (0.8, "gave the gradient, which is mr"), (0.8 / 0.16, "divided by r² instead of r")],
    r"\(F = m\omega^2 r\), so the gradient is \(mr = 8.0/10 = 0.80\text{ kg m}\). \(m = 0.80/0.40 = 2.0\text{ kg}\).")
word("P36-112", "A particle moves in a circle of radius r with constant speed v. How much work does the centripetal force F do on it in half a revolution?",
    "zero", [("Fr", "multiplied the force by the radius"), ("πrF", "multiplied the force by the distance travelled, although the force is at right angles to it"), ("2rF", "multiplied the force by the displacement, although the force keeps changing direction")],
    "The force is always at right angles to the direction of motion, so it does no work. The speed and kinetic energy stay constant.", kind="concept")
word("P36-113", "The speed of an object moving in a circle is doubled and the radius of the circle is halved. By what factor does the centripetal force change?",
    "8", [("2", "multiplied by the radius instead of dividing"), ("4", "included only the change in speed, or forgot to square it"), ("16", "squared the radius as well as the speed")],
    r"\(F = mv^2/r\): the speed gives a factor of \(2^2 = 4\) and halving the radius gives a further factor of 2, so 8.", pos="C", kind="calc")

# ================================================================== 3.6.1.2 Simple harmonic motion
S = "3.6.1.2"
word("P36-201", "Which condition defines simple harmonic motion?",
    "The acceleration is proportional to the displacement from a fixed point and directed towards that point.",
    [("The acceleration is constant in size and always directed towards a fixed point.", "in SHM the acceleration changes with displacement"),
     ("The velocity is proportional to the displacement from a fixed point and directed towards that point.", "the condition is about acceleration; the speed is greatest at zero displacement"),
     ("The acceleration is proportional to the displacement from a fixed point and directed away from that point.", "the acceleration must be towards the equilibrium position: hence the minus sign")],
    r"\(a = -\omega^2 x\): the acceleration is proportional to displacement, and the minus sign shows that it acts towards the equilibrium position.", diff=1, kind="recall")
calc("P36-202", r"A particle moves with simple harmonic motion of amplitude ~0.050 m~ and frequency ~4.0 Hz~. What is its maximum speed?",
    2 * pi * 4 * 0.05, 2, "m s-1", [(4 * 0.05, "used f instead of ω = 2πf"), (0.05 * 2 * pi / 4, "divided by the frequency"), ((2 * pi * 4) ** 2 * 0.05, "found the maximum acceleration ω²A")],
    r"\(v_{max} = \omega A = 2\pi \times 4.0 \times 0.050 = 1.3\text{ m s}^{-1}\).", diff=1)
calc("P36-203", r"An object oscillates with simple harmonic motion of period ~0.80 s~ and amplitude ~30 mm~. What is the magnitude of its maximum acceleration?",
    (2 * pi / 0.8) ** 2 * 0.03, 2, "m s-2", [(2 * pi / 0.8 * 0.03, "found the maximum speed ωA"), ((2 * pi * 0.8) ** 2 * 0.03, "used ω = 2πT instead of 2π/T"), (0.03 / 0.8 ** 2, "left out the 2π in ω")],
    r"\(\omega = 2\pi/0.80 = 7.85\text{ rad s}^{-1}\). \(a_{max} = \omega^2 A = 7.85^2 \times 0.030 = 1.9\text{ m s}^{-2}\).")
_g = graph([curve(lambda t: 6 * cos(2 * pi * t / 0.8), 0, 1.6, 64)], "t / s", "x / cm", 1.7, 7, [0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4, 1.6], [-6, -4, -2, 0, 2, 4, 6], ymin=-7)
calc("P36-204", "The graph shows how the displacement of an object varies with time.<br>" + _g + "<br>What is the maximum speed of the object?",
    2 * pi / 0.8 * 0.06, 2, "m s-1", [(0.06 / 0.2, "found the average speed over a quarter of a cycle"), (2 * pi / 1.6 * 0.06, "took the period as 1.6 s"), (2 * pi / 0.8 * 0.12, "used the peak-to-peak distance as the amplitude")],
    r"From the graph \(A = 6.0\text{ cm}\) and \(T = 0.80\text{ s}\). \(v_{max} = \dfrac{2\pi A}{T} = \dfrac{2\pi \times 0.060}{0.80} = 0.47\text{ m s}^{-1}\).")
word("P36-205", "The displacement of an object moving with simple harmonic motion is a maximum at time t = 0. Which row describes its speed and the magnitude of its acceleration one quarter of a period later?",
    "speed maximum; acceleration zero",
    [("speed zero; acceleration zero", "the object is at the equilibrium position, where it moves fastest"), ("speed zero; acceleration maximum", "this describes the object at t = 0"), ("speed maximum; acceleration maximum", "acceleration is proportional to displacement, which is zero here")],
    "After T/4 the object passes through the equilibrium position. Displacement is zero, so the acceleration is zero, and the speed is greatest.", pos="C", diff=1)
calc("P36-206", r"A particle moves with simple harmonic motion of amplitude ~80 mm~ and angular frequency ~5.0 rad s-1~. What is its speed when its displacement is ~48 mm~?",
    5 * sqrt(0.08 ** 2 - 0.048 ** 2), 2, "m s-1", [(5 * 0.032, "subtracted the displacement from the amplitude instead of using squares"), (5 * 0.048, "multiplied ω by the displacement"), (5 * 0.08, "gave the maximum speed")],
    r"\(v = \omega\sqrt{A^2 - x^2} = 5.0\sqrt{0.080^2 - 0.048^2} = 5.0 \times 0.064 = 0.32\text{ m s}^{-1}\).")
calc("P36-207", r"An object is released from rest at a displacement of ~0.12 m~ and moves with simple harmonic motion of period ~3.0 s~. What is its displacement ~0.40 s~ after release?",
    0.12 * cos(2 * pi * 0.4 / 3), 2, "m", [(0.12 * sin(2 * pi * 0.4 / 3), "used sine; the object starts at maximum displacement, so use cosine"), (0.12 * cos(radians(2 * pi * 0.4 / 3)), "calculator left in degrees"), (0.12 * (1 - 0.4 / 0.75), "assumed the object moves at constant speed")],
    r"\(x = A\cos\omega t = 0.12\cos\left(\dfrac{2\pi \times 0.40}{3.0}\right) = 0.12\cos(0.838\text{ rad}) = 0.080\text{ m}\).")
_g = graph([[(-0.05, 0.8), (0.05, -0.8)]], "x / m", "a / m s⁻²", 0.06, 1.0, [-0.05, -0.025, 0, 0.025, 0.05], [-0.8, -0.4, 0, 0.4, 0.8], ymin=-1.0, xmin=-0.06)
calc("P36-208", "The graph shows how the acceleration of an object varies with its displacement.<br>" + _g + "<br>What is the period of the motion?",
    2 * pi / 4, 2, "s", [(0.25, "used T = 1/ω"), (2 * pi / 16, "took the gradient as ω instead of ω²"), (4.0 / (2 * pi), "used ω/2π, which is the frequency")],
    r"\(a = -\omega^2 x\), so \(\omega^2 = 0.80/0.050 = 16\) and \(\omega = 4.0\text{ rad s}^{-1}\). \(T = 2\pi/\omega = 1.6\text{ s}\).")
_n = 24
_cs = lambda f: [(i / _n, f(2 * pi * i / _n)) for i in range(_n + 1)]
word("P36-209", "An object moves with simple harmonic motion. The graph shows how its displacement x varies with time t over one period.<br>" + D.mini_graph([[(x, .8 * y) for x, y in _cs(cos)]], "t", "x") + "<br>Which graph shows how its velocity v varies with t over the same period?",
    D.mini_graph([[(x, -.8 * y) for x, y in _cs(sin)]], "t", "v"),
    [(D.mini_graph([[(x, .8 * y) for x, y in _cs(cos)]], "t", "v"), "copied the displacement graph; the velocity is its gradient"),
     (D.mini_graph([[(x, .8 * y) for x, y in _cs(sin)]], "t", "v", xlab_up=True), "the gradient of x just after t = 0 is negative, not positive"),
     (D.mini_graph([[(x, -.8 * y) for x, y in _cs(cos)]], "t", "v"), "this is the shape of the acceleration graph")],
    "Velocity is the gradient of the displacement graph. It is zero at t = 0, then negative with its largest size a quarter of a period later.", pos="D", kind="graph")
word("P36-210", "Two particles P and Q move with simple harmonic motion. They have the same amplitude, but the period of P is twice that of Q. What is the ratio of the maximum acceleration of P to the maximum acceleration of Q?",
    r"\(\dfrac14\)", [(r"\(\dfrac12\)", "used the ratio of ω, which applies to the maximum speeds"), (r"\(2\)", "used the ratio of periods directly"), (r"\(4\)", "inverted the ratio: a longer period means a smaller acceleration")],
    r"\(a_{max} = \omega^2 A = \dfrac{4\pi^2 A}{T^2}\), so \(a_{max} \propto 1/T^2\). Doubling \(T\) gives a quarter of the acceleration.", pos="A", kind="calc")
_x = sqrt(3) / 2
word("P36-211", "An object moves with simple harmonic motion of amplitude A. At what displacement is its speed half of its maximum speed?",
    "0.87A", [("0.25A", "squared one half and stopped there"), ("0.50A", "assumed speed falls in proportion to displacement"), ("0.71A", "this is where the kinetic and potential energies are equal")],
    r"\(\omega\sqrt{A^2 - x^2} = \tfrac12\omega A\), so \(A^2 - x^2 = \tfrac14A^2\) and \(x = \sqrt{0.75}\,A = 0.87A\).", pos="D", kind="calc", diff=3)
calc("P36-212", r"A platform moves up and down with simple harmonic motion at a frequency of ~2.5 Hz~. A small stone rests on the platform. What is the greatest amplitude for which the stone stays in contact with the platform throughout?",
    g / (5 * pi) ** 2, 2, "m", [(g / (5 * pi), "used ωA = g instead of ω²A = g"), (g / (2.5) ** 2, "used f instead of 2πf"), (g / (2 * 2.5 ** 2 * pi ** 2) , "used ω² = 2π²f² instead of 4π²f²")],
    r"Contact is lost at the top if the platform's downward acceleration would exceed \(g\). At the limit \(\omega^2A = g\): \(A = \dfrac{9.81}{(2\pi \times 2.5)^2} = 0.040\text{ m}\).", diff=3)
word("P36-213", "In simple harmonic motion, what is the phase difference between the displacement and the acceleration?",
    "π rad", [("0", "ignored the minus sign in a = −ω²x"), ("π/4 rad", "no pair of these quantities differs by π/4"), ("π/2 rad", "this is the phase difference between displacement and velocity")],
    "a = −ω²x: the acceleration is always in the opposite direction to the displacement, so the two are in antiphase (π rad).", pos="D", diff=1, kind="recall")

# ================================================================== 3.6.1.3 Simple harmonic systems
S = "3.6.1.3"
calc("P36-301", r"A ~0.40 kg~ mass hangs from a light spring of stiffness ~25 N m-1~. What is the period of its vertical oscillations?",
    2 * pi * sqrt(0.4 / 25), 2, "s", [(sqrt(0.4 / 25), "left out the 2π"), (2 * pi * 0.4 / 25, "forgot the square root"), (2 * pi * sqrt(25 / 0.4), "turned the fraction upside down")],
    r"\(T = 2\pi\sqrt{\dfrac{m}{k}} = 2\pi\sqrt{\dfrac{0.40}{25}} = 0.79\text{ s}\).", diff=1)
calc("P36-302", r"What length of simple pendulum has a period of ~1.5 s~?",
    g * (1.5 / (2 * pi)) ** 2, 2, "m", [(g * 1.5 / (2 * pi) ** 2, "didn't square the period"), (g * 1.5 ** 2 / (2 * pi), "squared the period but not the 2π"), (1.5 / (2 * pi) * sqrt(g), "found the square root of l and forgot to square it")],
    r"\(T = 2\pi\sqrt{l/g}\), so \(l = \dfrac{gT^2}{4\pi^2} = \dfrac{9.81 \times 1.5^2}{4\pi^2} = 0.56\text{ m}\).", diff=1)
word("P36-303", "A mass–spring system and a simple pendulum have the same period on Earth. Both are taken to the Moon, where the gravitational field strength is one sixth of that on Earth. What happens to each period?",
    "mass–spring unchanged; pendulum increases",
    [("mass–spring increases; pendulum increases", "the period of a mass on a spring doesn't depend on g"), ("mass–spring increases; pendulum unchanged", "swapped the two systems"), ("mass–spring unchanged; pendulum decreases", "a smaller g gives a smaller restoring force, so the pendulum is slower")],
    r"\(2\pi\sqrt{m/k}\) has no \(g\) in it. \(2\pi\sqrt{l/g}\) increases when \(g\) falls.", pos="C", diff=1)
calc("P36-304", r"A mass hanging from a spring oscillates with a period of ~0.60 s~. An identical spring is added so that the two springs support the mass in parallel. What is the new period?",
    0.6 / sqrt(2), 2, "s", [(0.3, "halved the period, forgetting the square root"), (0.6 * sqrt(2), "treated the springs as in series"), (1.2, "doubled the period")],
    r"Two springs in parallel have stiffness \(2k\). \(T \propto 1/\sqrt{k}\), so \(T = 0.60/\sqrt2 = 0.42\text{ s}\).")
calc("P36-305", r"When a mass is hung from a spring at rest, the spring extends by ~55 mm~. The mass is then pulled down a little and released. What is the frequency of its oscillations?",
    1 / (2 * pi) * sqrt(g / 0.055), 2, "Hz", [(2 * pi * sqrt(0.055 / g), "gave the period instead of the frequency"), (sqrt(g / 0.055), "gave the angular frequency ω"), (1 / (2 * pi) * sqrt(1 / 0.055), "left out g")],
    r"At rest \(mg = k\Delta L\), so \(m/k = \Delta L/g\). \(f = \dfrac{1}{2\pi}\sqrt{\dfrac{g}{\Delta L}} = \dfrac{1}{2\pi}\sqrt{\dfrac{9.81}{0.055}} = 2.1\text{ Hz}\).", diff=3)
calc("P36-306", r"A ~0.50 kg~ mass on a horizontal spring moves with simple harmonic motion of amplitude ~0.10 m~ and period ~1.2 s~. What is the total energy of the oscillation?",
    0.5 * 0.5 * (2 * pi / 1.2 * 0.1) ** 2, 2, "J", [(0.5 * (2 * pi / 1.2 * 0.1) ** 2, "left out the ½ in ½mv²"), (0.5 * 0.5 * (0.1 / 1.2) ** 2, "left out the 2π in the maximum speed"), (0.5 * 0.5 * (2 * pi / 1.2 * 0.1), "forgot to square the speed")],
    r"The total energy equals the maximum kinetic energy: \(\tfrac12 m\omega^2A^2 = \tfrac12 \times 0.50 \times \left(\dfrac{2\pi}{1.2} \times 0.10\right)^2 = 6.9 \times 10^{-2}\text{ J}\).")
_g = graph([curve(lambda x: 8 * (1 - (x / 4) ** 2), -4, 4, 32), curve(lambda x: 8 * (x / 4) ** 2, -4, 4, 32), [(-4, 8), (4, 8)]], "displacement / cm", "energy / mJ", 5, 9, [-4, -2, 0, 2, 4], [0, 2, 4, 6, 8], xmin=-5, labels=[(0, 7.1, "P"), (0, 0.6, "Q"), (-4.6, 7.8, "R")])
word("P36-307", "The graph shows how three energies of a simple harmonic oscillator vary with its displacement.<br>" + _g + "<br>Which row identifies the lines?",
    "P kinetic; Q potential; R total", [("P potential; Q kinetic; R total", "kinetic energy is greatest at zero displacement, which is line P"), ("P total; Q potential; R kinetic", "the total energy stays constant, so it is the horizontal line"), ("P kinetic; Q total; R potential", "the total energy can't be zero at the centre while the object is moving")],
    "The object moves fastest at zero displacement, so P is kinetic energy. Potential energy is zero there and greatest at the ends (Q). Their sum is constant (R).", pos="A", kind="graph", diff=1)
word("P36-308", "An object moves with simple harmonic motion of frequency f. With what frequency does its kinetic energy vary?",
    "2f", [("f/2", "halved instead of doubled"), ("f", "assumed the energy repeats once per oscillation"), ("4f", "counted four quarter-cycles as four repeats")],
    "The kinetic energy is a maximum each time the object passes the centre, which happens twice in each oscillation.", pos="C")
word("P36-309", "The amplitude of a lightly damped oscillator falls from 12 cm to 6.0 cm. What fraction of its initial total energy remains?",
    r"\(\dfrac14\)", [(r"\(\dfrac{1}{16}\)", "used the fourth power of the amplitude"), (r"\(\dfrac12\)", "took energy as proportional to amplitude"), (r"\(\dfrac34\)", "gave the fraction lost")],
    r"Total energy \(\propto A^2\), so halving the amplitude leaves \((\tfrac12)^2 = \tfrac14\).", pos="B", kind="calc")
_L = 0.32
calc("P36-310", r"The liquid in a U-tube oscillates with simple harmonic motion. The period is \(T = 2\pi\sqrt{\dfrac{L}{2g}}\), where \(L\) is the total length of the liquid column. The column is ~0.32 m~ long. How long do 10 complete oscillations take?",
    10 * 2 * pi * sqrt(_L / (2 * g)), 2, "s", [(10 * 2 * pi * sqrt(_L / g), "used the pendulum formula and left out the 2 with g"), (10 * 2 * pi * sqrt(2 * _L / g), "put the factor of 2 on the wrong side of the fraction"), (10 * sqrt(_L / (2 * g)), "left out the 2π")],
    r"\(T = 2\pi\sqrt{\dfrac{0.32}{2 \times 9.81}} = 0.80\text{ s}\), so 10 oscillations take \(8.0\text{ s}\).")
_g = graph([[(0, 0), (1.0, 10)]], "l / m", "T² / s²", 1.1, 12, [0, 0.2, 0.4, 0.6, 0.8, 1.0], [0, 2, 4, 6, 8, 10])
calc("P36-311", r"On another planet, the period \(T\) of a simple pendulum is measured for several lengths \(l\), and \(T^2\) is plotted against \(l\).<br>" + _g + "<br>What is the acceleration of free fall on the planet?",
    4 * pi ** 2 / 10, 2, "m s-2", [(4 * pi ** 2 * 10, "multiplied by the gradient instead of dividing"), (4 * pi ** 2 / sqrt(10), "used the square root of the gradient"), (4 * pi / 10, "used 4π instead of 4π²")],
    r"\(T^2 = \dfrac{4\pi^2}{g}l\), so the gradient is \(\dfrac{4\pi^2}{g} = \dfrac{10}{1.0}\text{ s}^2\text{ m}^{-1}\). \(g = \dfrac{4\pi^2}{10} = 3.9\text{ m s}^{-2}\).", kind="practical")
word("P36-312", "A student times a pendulum to find its period. Which method best reduces the percentage uncertainty in the period?",
    "Time 20 oscillations from the centre of the swing and divide by 20.",
    [("Time one oscillation with a stopwatch reading to 0.001 s.", "the uncertainty comes from the student's reaction time, not from the stopwatch"),
     ("Use a much larger amplitude so that the swing is easier to see.", "a large amplitude breaks the small-angle approximation, so T is no longer 2π√(l/g)"),
     ("Time 20 oscillations from the end of the swing and divide by 20.", "the bob is momentarily at rest at the end, so the instant is harder to judge than at the centre")],
    "Timing many oscillations shares the reaction-time error between them. The bob moves fastest through the centre, so the moment of passing a marker there is clearest.", kind="practical")
word("P36-313", "The formula for the period of a simple pendulum holds only for small angles θ. Which approximation, with θ in radians, is used in its derivation?",
    r"\(\sin\theta \approx \theta\)", [(r"\(\sin\theta \approx 1\)", "that is true only near 90°"), (r"\(\cos\theta \approx \theta\)", "cos θ is close to 1 for small angles"), (r"\(\tan\theta \approx 1\)", "tan θ is close to θ, not 1, for small angles")],
    r"The restoring force is \(mg\sin\theta\). For small angles \(\sin\theta \approx \theta = x/l\), which makes the acceleration proportional to displacement.", diff=1, kind="recall")
_g = D.mini_graph([[(i / 200, .9 * exp(-1.6 * i / 200) * cos(2 * pi * 5 * i / 200)) for i in range(201)]], "t", "x")
_g = _re.sub(r"<desc>.*?</desc>", "<desc>Sketch graph of x against t: an oscillation of 5 complete cycles that starts at a peak. The peaks are at t = 0, 0.2, 0.4, 0.6, 0.8 and 1.0 (equally spaced), with heights 0.90, 0.65, 0.47, 0.34, 0.25 and 0.18. The curve crosses zero at equal intervals.</desc>", _g)
word("P36-314", "The graph shows the displacement x of an oscillator against time t.<br>" + _g + "<br>Which row describes how the amplitude and the period change with time?",
    "amplitude decreases; period constant", [("amplitude decreases; period decreases", "the zero crossings are evenly spaced: light damping hardly affects the period"), ("amplitude constant; period constant", "the peaks get lower, so the amplitude falls"), ("amplitude decreases; period increases", "the zero crossings are evenly spaced, so the oscillations don't slow down")],
    "This is light damping: energy is lost, so the amplitude falls, but the period is almost unchanged.", pos="A", kind="graph", diff=1)

# ================================================================== 3.6.1.4 Forced vibrations and resonance
S = "3.6.1.4"
word("P36-401", "What is meant by a free vibration?",
    "A vibration with no periodic driving force, at the system's natural frequency.",
    [("A vibration at the frequency of a periodic driving force.", "that is a forced vibration"), ("A vibration whose amplitude grows because of a driving force.", "that describes a system being driven at resonance"), ("A vibration that has more than one natural frequency.", "the term refers to the lack of a driving force, not to the number of frequencies")],
    "A free vibration happens when a system is displaced and left alone. It vibrates at its natural frequency.", diff=1, kind="recall")
word("P36-402", "A system is made to vibrate by a periodic driving force. At what frequency does it vibrate once the motion is steady?",
    "the frequency of the driving force", [("its natural frequency", "that is true for free vibrations"), ("the difference between the driving and natural frequencies", "no such difference frequency remains in the steady motion"), ("midway between the driving and natural frequencies", "a driven system follows the driver exactly")],
    "A forced vibration has the frequency of the driver. Its amplitude is large only when that frequency is close to the natural frequency.", diff=1, kind="recall")
_res = lambda b: (lambda f: 1 / sqrt((1 - f * f) ** 2 + (b * f) ** 2))
_g = graph([curve(lambda f: 2 * _res(0.25)(f / 3), 0, 6, 120), curve(lambda f: 2 * _res(0.6)(f / 3), 0, 6, 60)], "driving frequency / Hz", "amplitude / cm", 6.3, 9, [0, 1, 2, 3, 4, 5, 6], [0, 2, 4, 6, 8], labels=[(3.55, 7.2, "X"), (3.0, 2.5, "Y")])
word("P36-403", "The graph shows how the amplitude of a driven system varies with driving frequency, for two different amounts of damping.<br>" + _g + "<br>Which row is correct?",
    "natural frequency about 3 Hz; X is less damped",
    [("natural frequency about 3 Hz; X is more damped", "more damping makes the peak lower and broader, so Y is more damped"), ("natural frequency about 8 Hz; X is less damped", "read the peak amplitude from the vertical axis instead of the frequency"), ("natural frequency about 8 Hz; X is more damped", "read the peak amplitude instead of the frequency, and more damping gives a lower peak")],
    "Resonance happens when the driving frequency is close to the natural frequency, here about 3 Hz. Less damping gives a taller, sharper peak.", pos="A", kind="graph", diff=1)
word("P36-404", "Damping on a driven oscillator is increased. Which row describes the change to its resonance curve?",
    "peak lower; peak broader; resonant frequency slightly lower",
    [("peak lower; peak sharper; resonant frequency slightly higher", "damping broadens the peak and moves it slightly to lower frequencies"), ("peak higher; peak sharper; resonant frequency unchanged", "damping removes energy, so the greatest amplitude is smaller"), ("peak lower; peak broader; resonant frequency slightly higher", "the peak moves slightly to lower, not higher, frequencies")],
    "More damping lowers and broadens the peak, and moves it to a slightly lower frequency.", pos="C")
word("P36-405", "A mass on a spring is driven at its resonant frequency with light damping. What is the phase relationship between the driving force and the displacement of the mass?",
    "The displacement lags the driving force by a quarter of a cycle.",
    [("They are in phase.", "that is the case when the driving frequency is far below resonance"), ("They are in antiphase.", "that is the case when the driving frequency is far above resonance"), ("The displacement leads the driving force by a quarter of a cycle.", "the response can't come before its cause: it lags")],
    "At resonance the displacement is a quarter of a cycle (π/2) behind the driving force, so the force is in phase with the velocity and transfers energy most effectively.", kind="recall")
_g = D.svg(360, 170, D.ln(20, 30, 340, 30, "sd") + "".join(D.ln(x, 30, x, 30 + L) + f'<circle cx="{x}" cy="{30+L}" r="6" class="bx"/>' + D.tx(x, 30 + L + 22, n) for x, L, n in [(60, 90, "X"), (130, 50, "P"), (200, 90, "Q"), (270, 110, "R")]),
    "Four pendulums hang from one horizontal string. X has a heavy bob and hangs down 90 units. P is 50 units long, Q is 90 units long, the same as X, and R is 110 units long.")
word("P36-406", "Four pendulums hang from the same horizontal string. X has a heavy bob. X is set swinging, and the light pendulums P, Q and R start to move.<br>" + _g + "<br>Which row is correct for P, Q and R after some time?",
    "largest amplitude Q; all swing at the same frequency",
    [("largest amplitude Q; each swings at its own natural frequency", "forced vibrations take the frequency of the driver X"), ("largest amplitude P; all swing at the same frequency", "P is shorter than X, so its natural frequency doesn't match"), ("largest amplitude R; each swings at its own natural frequency", "R is longer than X, and driven pendulums follow the driver's frequency")],
    "X drives the others, so all swing at X's frequency. Q has the same length as X, so its natural frequency matches and it resonates.", pos="A")
calc("P36-407", r"The panels of a bus vibrate strongly when the engine turns at 1500 revolutions per minute, driving them once per revolution. What is the natural frequency of the panels?",
    25, 2, "Hz", [(25 * 2 * pi, "gave the angular frequency in rad s⁻¹"), (1500, "didn't convert minutes to seconds"), (25 / (2 * pi), "divided by 2π")],
    r"Resonance happens when the driving frequency equals the natural frequency: \(1500/60 = 25\text{ Hz}\).", diff=1)
word("P36-408", "Which change would reduce the vibration of a footbridge that resonates when people walk across it at a normal pace?",
    "fitting dampers between the bridge and its supports",
    [("removing friction at the joints of the bridge", "friction gives damping, so removing it makes resonance worse"), ("asking people to walk in step with each other", "walking in step makes a larger periodic driving force"), ("changing the mass so its natural frequency equals the walking frequency", "that is the condition for resonance")],
    "Dampers remove energy from the vibration, so the amplitude at resonance is smaller. Moving the natural frequency away from the walking frequency would also help.", diff=1)
calc("P36-409", r"A ~0.60 kg~ trolley is attached to a spring of stiffness ~95 N m-1~ and driven by a vibrator with light damping. At what vibrator frequency is the amplitude of the trolley greatest?",
    sqrt(95 / 0.6) / (2 * pi), 2, "Hz", [(sqrt(95 / 0.6), "gave ω in rad s⁻¹"), (2 * pi * sqrt(0.6 / 95), "gave the natural period in seconds"), (95 / 0.6 / (2 * pi), "forgot the square root")],
    r"With light damping, resonance is at the natural frequency: \(f = \dfrac{1}{2\pi}\sqrt{\dfrac{k}{m}} = \dfrac{1}{2\pi}\sqrt{\dfrac{95}{0.60}} = 2.0\text{ Hz}\).")
calc("P36-410", r"A lightly damped mass–spring system resonates at ~3.0 Hz~. The mass is then made four times larger and the spring is replaced by one with twice the stiffness. What is the new resonant frequency?",
    3 * sqrt(0.5), 2, "Hz", [(3 * 0.5, "forgot the square root"), (3 * sqrt(2), "turned the ratio upside down"), (3 * sqrt(8), "multiplied the two factors instead of dividing")],
    r"\(f \propto \sqrt{k/m}\). The ratio changes by \(\sqrt{2/4} = 0.71\), so \(f = 3.0 \times 0.71 = 2.1\text{ Hz}\).")
word("P36-411", "A string fixed at both ends has a first harmonic of 60 Hz. A vibrator drives it with a small amplitude at a frequency that is slowly raised from 50 Hz to 200 Hz. At which frequencies are large-amplitude stationary waves seen?",
    "60 Hz, 120 Hz and 180 Hz", [("60 Hz only", "the string also has higher harmonics, each a natural frequency"), ("60 Hz and 180 Hz only", "odd harmonics only is wrong for a string fixed at both ends"), ("at every frequency from 60 Hz upwards", "between harmonics the string doesn't resonate, so its amplitude is small")],
    "Each harmonic is a natural frequency of the string. The string resonates at whole-number multiples of 60 Hz.", pos="C")
word("P36-412", "A car drives over regular bumps that push its suspension at the suspension's natural frequency. The dampers are worn, so the damping is less than it should be. How does the steady vibration of the car body compare with that of an identical car with good dampers, driven over the same bumps at the same speed?",
    "larger amplitude; same frequency", [("larger amplitude; higher frequency", "the frequency is set by the bumps, not by the damping"), ("smaller amplitude; same frequency", "less damping gives a larger amplitude at resonance"), ("same amplitude; lower frequency", "a forced vibration has the driving frequency, and its amplitude depends on the damping")],
    "The vibration is forced, so it has the frequency of the bumps in both cars. At resonance, lighter damping means a larger amplitude.", pos="A")
# ================================================================== 3.6.2.1 Thermal energy transfer
S = "3.6.2.1"
word("P36-501", "What is the internal energy of a body?",
    "the sum of the randomly distributed kinetic and potential energies of its particles",
    [("the sum of the kinetic energies of its particles only", "true for an ideal gas, but in general particles also have potential energy"), ("the kinetic energy of the body as a whole plus its gravitational potential energy", "internal energy is about the random motion of the particles, not the motion of the whole body"), ("the energy transferred to it by heating", "heating is a way of changing the internal energy")],
    "Internal energy is the total of the random kinetic energies and the potential energies of all the particles.", diff=1, kind="recall")
word("P36-502", "Ice at 0 °C melts to form water at 0 °C. Which row describes the change in the mean kinetic energy and the potential energy of the molecules?",
    "kinetic energy unchanged; potential energy increases",
    [("kinetic energy increases; potential energy unchanged", "the temperature doesn't change, so the mean kinetic energy doesn't"), ("kinetic energy increases; potential energy increases", "the temperature stays at 0 °C, so the mean kinetic energy is unchanged"), ("kinetic energy unchanged; potential energy unchanged", "energy is supplied, so the internal energy must rise")],
    "Constant temperature means constant mean kinetic energy. The energy supplied changes the arrangement of the molecules, so their potential energy increases.", pos="B", diff=1)
calc("P36-503", r"A ~2.2 kW~ kettle contains ~0.80 kg~ of water at ~18 °C~. How long does it take to reach ~100 °C~ if no energy is lost? (specific heat capacity of water ~4200 J kg-1 K-1~)",
    0.8 * 4200 * 82 / 2200, 3, "s", [(0.8 * 4200 * 100 / 2200, "used 100 °C as the temperature change"), (4200 * 82 / 2200, "left out the mass"), (0.8 * 4200 * (82 + 273) / 2200, "added 273 to a temperature difference")],
    r"\(Pt = mc\Delta\theta\), so \(t = \dfrac{0.80 \times 4200 \times 82}{2200} = 125\text{ s}\).", diff=1)
calc("P36-504", r"How much energy is needed to change ~0.25 kg~ of ice at ~0 °C~ into water at ~20 °C~?<br>specific latent heat of fusion of ice = ~3.3e5 J kg-1~<br>specific heat capacity of water = ~4200 J kg-1 K-1~",
    0.25 * 3.3e5 + 0.25 * 4200 * 20, 2, "J", [(0.25 * 4200 * 20, "left out the energy needed to melt the ice"), (0.25 * 3.3e5, "left out the energy needed to warm the water"), (3.3e5 + 0.25 * 4200 * 20, "didn't multiply the latent heat by the mass")],
    r"\(ml + mc\Delta\theta = 0.25 \times 3.3 \times 10^5 + 0.25 \times 4200 \times 20 = 8.25 \times 10^4 + 2.1 \times 10^4 = 1.0 \times 10^5\text{ J}\).")
calc("P36-505", r"Water flows through an electric shower at ~0.070 kg s-1~. The heater has a power of ~8.5 kW~ and the water enters at ~14 °C~. At what temperature does it leave? (specific heat capacity of water ~4200 J kg-1 K-1~)",
    14 + 8500 / (0.07 * 4200), 2, "°C", [(8500 / (0.07 * 4200), "gave the temperature rise, not the final temperature"), (8500 / (0.07 * 4200) - 14, "subtracted the inlet temperature"), (14 + 8500 / 4200, "left out the flow rate")],
    r"\(P = \dfrac{\Delta m}{\Delta t}c\Delta\theta\), so \(\Delta\theta = \dfrac{8500}{0.070 \times 4200} = 29\text{ °C}\). The water leaves at \(14 + 29 = 43\text{ °C}\).")
_t = (0.15 * 390 * 95 + 0.2 * 4200 * 15) / (0.15 * 390 + 0.2 * 4200)
calc("P36-506", r"A ~0.15 kg~ copper block at ~95 °C~ is put into ~0.20 kg~ of water at ~15 °C~ in an insulated container of negligible heat capacity. What is the final temperature?<br>specific heat capacity of copper = ~390 J kg-1 K-1~<br>specific heat capacity of water = ~4200 J kg-1 K-1~",
    _t, 2, "°C", [((.15 * 4200 * 95 + .2 * 390 * 15) / (.15 * 4200 + .2 * 390), "swapped the two specific heat capacities"), ((0.15 * 95 + 0.2 * 15) / 0.35, "averaged the temperatures by mass and ignored the heat capacities"), ((95 + 15) / 2, "took the mean of the two temperatures")],
    r"\(0.15 \times 390 \times (95 - T) = 0.20 \times 4200 \times (T - 15)\). \(58.5(95 - T) = 840(T - 15)\) gives \(T = 20\text{ °C}\).", diff=3)
_g = graph([[(0, 20), (2, 60), (7, 60), (10, 140)]], "time / min", "temperature / °C", 11, 150, [0, 2, 4, 6, 8, 10], [0, 20, 40, 60, 80, 100, 120, 140])
calc("P36-507", r"A ~0.50 kg~ sample of a solid is heated at a constant rate of ~60 W~. The graph shows how its temperature varies with time.<br>" + _g + "<br>What is the specific latent heat of fusion of the substance?",
    60 * 300 / 0.5, 2, "J kg-1", [(60 * 5 / 0.5, "left the time in minutes"), (60 * 420 / 0.5, "used the time from the start instead of the flat section"), (60 * 300 * 0.5, "multiplied by the mass instead of dividing")],
    r"Melting takes place at constant temperature, from 2 to 7 minutes: \(5 \times 60 = 300\text{ s}\). \(l = \dfrac{Pt}{m} = \dfrac{60 \times 300}{0.50} = 3.6 \times 10^4\text{ J kg}^{-1}\).")
_sg = graph([[(0, 20), (2, 60), (7, 60), (9, 140)]], "time / min", "temperature / °C", 10, 150, [0, 1, 2, 3, 4, 5, 6, 7, 8, 9], [0, 20, 40, 60, 80, 100, 120, 140])
word("P36-508", "A solid is heated at a constant rate with no energy losses. The graph shows how its temperature varies with time.<br>" + _sg + "<br>What is the ratio of the specific heat capacity of the solid to that of the liquid?",
    "2.0", [("0.50", "inverted the ratio: a steeper line means a smaller heat capacity"), ("1.0", "compared the times taken and ignored the temperature changes"), ("2.5", "compared the melting time with the heating time")],
    r"For the same power and mass, gradient \(= P/(mc)\), so \(c \propto 1/\text{gradient}\). The gradients are 20 °C min⁻¹ (solid) and 40 °C min⁻¹ (liquid), so the ratio is \(40/20 = 2.0\).", pos="C", kind="graph", diff=3)
word("P36-509", "In which process does the internal energy of a gas increase with no energy transferred by heating?",
    "The gas is compressed in an insulated cylinder.",
    [("The gas expands and pushes back a piston in an insulated cylinder.", "the gas does work, so its internal energy falls"), ("The gas is warmed in a sealed rigid container over a flame.", "here energy is transferred by heating"), ("The gas is compressed slowly at constant temperature.", "at constant temperature the internal energy of an ideal gas doesn't change")],
    "Work is done on the gas, and no energy leaves by heating, so its internal energy goes up.")
calc("P36-510", r"Lead shot falls through ~1.2 m~ inside a closed vertical tube. The tube is turned over repeatedly, so that the shot falls ~1.2 m~ a total of 50 times. The shot gains all the energy transferred. What is its temperature rise? (specific heat capacity of lead ~130 J kg-1 K-1~)",
    50 * g * 1.2 / 130, 2, "K", [(g * 1.2 / 130, "used only one fall"), (50 * 1.2 / 130, "left out g"), (50 * g * 1.2 / 130 / 2, "used ½mgh for each fall")],
    r"\(50 \times mgh = mc\Delta\theta\), so \(\Delta\theta = \dfrac{50 \times 9.81 \times 1.2}{130} = 4.5\text{ K}\). The mass cancels.")
word("P36-511", "The specific heat capacity of a metal block is found by heating it electrically and using c = Pt/(mΔθ). The block isn't insulated. How does this affect the result?",
    "The calculated value is too large, which is a systematic error.",
    [("The calculated value is too small, which is a systematic error.", "energy lost to the surroundings makes Δθ too small, so Pt/(mΔθ) is too large"), ("The calculated value is too large, which is a random error.", "the loss always acts in the same direction, so it isn't random"), ("The calculated value is sometimes too large and sometimes too small.", "energy is always lost to the cooler surroundings, never gained")],
    "Some energy goes to the surroundings, so the temperature rise is smaller than it should be. Dividing by a Δθ that is too small gives c too large every time.", kind="practical")
_c = (45 * 300 - 25 * 300) / ((0.040 - 0.020) / 60 * 300 * 12)
_m1, _m2, _P1, _P2 = 2.0e-3, 4.0e-3, 86.0, 152.0
calc("P36-512", r"In a continuous-flow experiment a liquid passes a heater and its temperature rises by ~12 K~. When the flow rate is ~2.0e-3 kg s-1~ the heater power is ~86 W~. When the flow rate is ~4.0e-3 kg s-1~ the power needed for the same temperature rise is ~152 W~. The rate of energy loss is the same both times. What is the specific heat capacity of the liquid?",
    66 / (2.0e-3 * 12), 2, "J kg-1 K-1", [(_P2 / (_m2 * 12), "ignored the energy losses and used the second set of readings"), (_P1 / (_m1 * 12), "ignored the energy losses and used the first set of readings"), (238 / (6.0e-3 * 12), "added the two sets of readings instead of subtracting, so the losses don't cancel")],
    r"Subtracting the two energy equations removes the losses: \(P_2 - P_1 = (m_2 - m_1)c\Delta\theta\) with masses per second. \(c = \dfrac{152 - 86}{2.0 \times 10^{-3} \times 12} = 2.75 \times 10^3\text{ J kg}^{-1}\text{ K}^{-1}\).", diff=3, kind="practical")
calc("P36-513", r"A ~1.5 kW~ heater boils water at ~100 °C~. What mass of water turns to steam in ~5.0~ minutes, if no energy is lost? (specific latent heat of vaporisation of water ~2.3e6 J kg-1~)",
    1500 * 300 / 2.3e6, 2, "kg", [(1500 * 5 / 2.3e6, "left the time in minutes"), (2.3e6 / (1500 * 300), "turned the fraction upside down"), (1500 * 300 / (4200 * 100), "used mcΔθ, although the temperature doesn't change")],
    r"\(Pt = ml\), so \(m = \dfrac{1500 \times 300}{2.3 \times 10^6} = 0.20\text{ kg}\).", diff=1)

# ================================================================== 3.6.2.2 Ideal gases
S = "3.6.2.2"
calc("P36-601", r"A gas at ~27 °C~ and ~1.0e5 Pa~ is heated in a sealed rigid container to ~127 °C~. What is its new pressure?",
    1.0e5 * 400 / 300, 2, "Pa", [(1.0e5 * 127 / 27, "used Celsius temperatures"), (0.75e5, "divided the temperatures the wrong way round"), (1.0e5, "assumed the pressure depends only on the volume")],
    r"At constant volume \(p/T\) is constant, with \(T\) in kelvin: \(p = 1.0 \times 10^5 \times \dfrac{400}{300} = 1.3 \times 10^5\text{ Pa}\).", diff=1)
calc("P36-602", r"How many moles of an ideal gas occupy ~0.024 m3~ at a pressure of ~1.5e5 Pa~ and a temperature of ~20 °C~?",
    1.5e5 * 0.024 / (R_ * 293), 2, "mol", [(1.5e5 * 0.024 / (R_ * 20), "used the temperature in °C"), (R_ * 293 / (1.5e5 * 0.024), "turned the fraction upside down"), (1.5e5 * 0.024 / 293, "left out the gas constant")],
    r"\(n = \dfrac{pV}{RT} = \dfrac{1.5 \times 10^5 \times 0.024}{8.31 \times 293} = 1.5\text{ mol}\).", diff=1)
word("P36-603", "A fixed mass of an ideal gas is kept at constant temperature. Which graph is a straight line through the origin?",
    r"\(p\) against \(\dfrac1V\)", [(r"\(p\) against \(V\)", "p is inversely proportional to V, so this is a curve"), (r"\(pV\) against \(V\)", "pV is constant, so this is a horizontal line"), (r"\(\dfrac1p\) against \(\dfrac1V\)", "1/p is proportional to V, so this is a curve")],
    r"Boyle's law: \(pV\) is constant, so \(p \propto 1/V\).", diff=1, kind="recall")
_g = graph([[(0, 27.3), (100, 37.3)], [(-273, 0), (0, 27.3)]], "temperature / °C", "volume / cm³", 120, 45, [-300, -200, -100, 0, 100], [0, 10, 20, 30, 40], ymin=0, xmin=-320, dashed=(1,))
word("P36-604", "A gas is cooled at constant pressure. Its volume is plotted against its Celsius temperature, and the line is extended back (dashed).<br>" + _g + "<br>What does the point where the line meets the temperature axis show?",
    "the absolute zero of temperature", [("the lowest temperature reached in the experiment", "the line is extended well beyond the measurements"), ("the freezing point of water", "that is 0 °C, where the volume isn't zero"), ("the boiling point of the substance", "a real gas would condense above this temperature; the line assumes ideal behaviour")],
    "For an ideal gas V ∝ T in kelvin (Charles's law). The line reaches zero volume at −273 °C, which is absolute zero.", diff=1, kind="graph")
calc("P36-605", r"An ideal gas expands from ~2.0e-3 m3~ to ~5.0e-3 m3~ at a constant pressure of ~1.2e5 Pa~. How much work does the gas do?",
    1.2e5 * 3e-3, 2, "J", [(1.2e5 * 2e-3, "used the initial volume"), (1.2e5 * 5e-3, "used the final volume"), (1.2e5 * 7e-3, "added the volumes")],
    r"\(W = p\Delta V = 1.2 \times 10^5 \times 3.0 \times 10^{-3} = 360\text{ J}\).", diff=1)
calc("P36-606", r"A cylinder of volume ~0.012 m3~ holds nitrogen at ~2.0e7 Pa~ and ~290 K~. The molar mass of nitrogen is ~0.028 kg mol-1~. What mass of nitrogen is in the cylinder?",
    2.0e7 * 0.012 / (R_ * 290) * 0.028, 2, "kg", [(2.0e7 * 0.012 / (R_ * 290), "gave the number of moles"), (2.0e7 * 0.012 / (R_ * 290) / 28, "divided by the molar mass in grams"), (2.0e7 * 0.012 / (R_ * 290) * 0.014, "used the molar mass of nitrogen atoms instead of molecules")],
    r"\(n = \dfrac{pV}{RT} = \dfrac{2.0 \times 10^7 \times 0.012}{8.31 \times 290} = 99.6\text{ mol}\). Mass \(= 99.6 \times 0.028 = 2.8\text{ kg}\).")
calc("P36-607", r"A vacuum pump reduces the pressure in a chamber to ~4.0e-6 Pa~ at ~300 K~. How many gas molecules are left in each cubic metre?",
    4.0e-6 / (k_ * 300), 2, "", [(4.0e-6 / (R_ * 300), "used R, which gives the number of moles"), (4.0e-6 / (k_ * 27), "used the temperature in °C"), (4.0e-6 / (1.5 * k_ * 300), "used 3/2 kT instead of kT")],
    r"\(pV = NkT\), so \(\dfrac{N}{V} = \dfrac{p}{kT} = \dfrac{4.0 \times 10^{-6}}{1.38 \times 10^{-23} \times 300} = 9.7 \times 10^{14}\text{ per m}^3\).")
_g = graph([curve(lambda v: 12 / v, 1.3, 8, 40), curve(lambda v: 24 / v, 2.6, 8, 40)], "V / 10⁻³ m³", "p / 10⁵ Pa", 8.5, 10, [0, 1, 2, 3, 4, 5, 6, 7, 8], [0, 2, 4, 6, 8, 10], labels=[(3.55, 2.4, "X"), (6.6, 4.4, "Y")], points=[(3, 4), (6, 4)])
word("P36-608", "The graph shows pressure against volume for the same mass of an ideal gas at two constant temperatures, X and Y.<br>" + _g + "<br>The kelvin temperature for X is T. What is the temperature for Y?",
    "2T", [("0.5T", "inverted the ratio: Y has the larger pV"), (r"\(\sqrt2\,T\)", "took a square root that isn't needed: pV is proportional to T"), ("4T", "multiplied the pressure ratio by the volume ratio at different points")],
    r"\(pV = nRT\). At the marked points \(p = 4 \times 10^5\text{ Pa}\) on both curves, with \(V = 3\) and \(6 \times 10^{-3}\text{ m}^3\). Twice the \(pV\) means twice the kelvin temperature.", pos="C", kind="graph")
_n1 = 3.0e5 * 0.02 / (R_ * 300)
calc("P36-609", r"A cylinder of volume ~0.020 m3~ contains gas at ~3.0e5 Pa~ and ~300 K~. A valve is opened until the pressure falls to ~1.0e5 Pa~, with the temperature unchanged. How many moles of gas escape?",
    2.0e5 * 0.02 / (R_ * 300), 2, "mol", [(1.0e5 * 0.02 / (R_ * 300), "gave the amount left in the cylinder"), (_n1, "gave the amount at the start"), (4.0e5 * 0.02 / (R_ * 300), "added the pressures instead of subtracting")],
    r"\(\Delta n = \dfrac{\Delta p\,V}{RT} = \dfrac{2.0 \times 10^5 \times 0.020}{8.31 \times 300} = 1.6\text{ mol}\).")
calc("P36-610", r"An air bubble of volume ~1.5 cm3~ is released at the bottom of a lake, where the pressure is ~3.2e5 Pa~ and the temperature is ~6 °C~. What is its volume just below the surface, where the pressure is ~1.0e5 Pa~ and the temperature is ~20 °C~?",
    1.5 * 3.2 * 293 / 279, 2, "cm3", [(1.5 * 3.2 * 279 / 293, "inverted the temperature ratio"), (1.5 * 3.2 * 20 / 6, "used Celsius temperatures"), (1.5 / 3.2 * 293 / 279, "inverted the pressure ratio")],
    r"\(\dfrac{p_1V_1}{T_1} = \dfrac{p_2V_2}{T_2}\), so \(V_2 = 1.5 \times \dfrac{3.2}{1.0} \times \dfrac{293}{279} = 5.0\text{ cm}^3\).")
word("P36-611", "An ideal gas has pressure p, molar mass M and temperature T. What is its density?",
    r"\(\dfrac{pM}{RT}\)", [(r"\(\dfrac{RT}{pM}\)", "turned the expression upside down"), (r"\(\dfrac{pRT}{M}\)", "RT belongs below: a hotter gas is less dense"), (r"\(\dfrac{p}{MRT}\)", "a larger molar mass makes the gas denser, so M belongs on top")],
    r"\(n = m/M\), so \(pV = \dfrac{m}{M}RT\) and \(\rho = \dfrac{m}{V} = \dfrac{pM}{RT}\).", kind="calc")
_g = graph([[(1, 3), (4, 3), (4, 1), (1, 1), (1, 3)]], "V / 10⁻³ m³", "p / 10⁵ Pa", 5, 4, [0, 1, 2, 3, 4, 5], [0, 1, 2, 3, 4], labels=[(1, 3.25, "W"), (4, 3.25, "X"), (4.2, 0.75, "Y"), (0.8, 0.75, "Z")])
word("P36-612", "An ideal gas is taken round the cycle W → X → Y → Z → W shown.<br>" + _g + "<br>At which point is the temperature of the gas highest?",
    "X", [("W", "W has the highest pressure but the smallest volume"), ("Y", "Y has the largest volume but the lowest pressure"), ("Z", "Z has the smallest pV, so the lowest temperature")],
    "For a fixed mass, T ∝ pV. In units of 100 J, pV is 3 at W, 12 at X, 4 at Y and 1 at Z.", pos="B", kind="graph")
word("P36-613", "In an experiment on Boyle's law, trapped air is compressed. Why should the pressure be increased slowly, with a pause before each reading?",
    "so that the temperature of the gas stays constant",
    [("so that no gas leaks from the apparatus", "a slow change doesn't stop a leak"), ("so that the volume of the gas stays constant", "the volume is meant to change in this experiment"), ("so that the gas molecules stop colliding with the walls", "the collisions never stop: they cause the pressure")],
    "Compressing a gas quickly does work on it and warms it. Boyle's law needs a constant temperature, so the gas is given time to return to room temperature.", kind="practical", diff=1)
calc("P36-614", r"Two containers X and Y are joined by a thin tube with a closed tap. X has volume ~2.0 m3~ and holds an ideal gas at ~6.0e4 Pa~. Y has volume ~3.0 m3~ and holds the same gas at ~1.0e4 Pa~. Both are at the same temperature. The tap is opened. What is the final pressure?",
    (12e4 + 3e4) / 5, 2, "Pa", [(12e4 / 5, "left out the gas in Y"), (3.5e4, "took the mean of the pressures, ignoring the volumes"), (7.0e4, "added the pressures")],
    r"The total number of moles, and so the total \(pV\), stays the same: \(p = \dfrac{(6.0 \times 2.0 + 1.0 \times 3.0) \times 10^4}{5.0} = 3.0 \times 10^4\text{ Pa}\).", diff=3)

# ================================================================== 3.6.2.3 Molecular kinetic theory
S = "3.6.2.3"
word("P36-701", "Smoke particles in air are seen through a microscope to move in a jerky, random way. What does this show?",
    "Fast-moving air molecules hit the smoke particles unevenly.",
    [("Smoke particles attract and repel each other as they move past.", "the motion comes from collisions with air molecules"), ("Convection currents carry the smoke particles through the air.", "convection would give a steady drift, not random jerks"), ("Air molecules are about the same size as smoke particles.", "the air molecules are far too small to be seen")],
    "This is Brownian motion. Random, unequal bombardment by tiny, fast molecules gives evidence that they exist.", diff=1, kind="recall")
word("P36-702", r"Which is not an assumption used to derive \(pV = \tfrac13Nm(c_{rms})^2\)?",
    "All the molecules move at the same speed.",
    [("The collisions are perfectly elastic.", "this is one of the assumptions"), ("The volume of the molecules is negligible compared with the volume of the gas.", "this is one of the assumptions"), ("The time of a collision is negligible compared with the time between collisions.", "this is one of the assumptions")],
    "The molecules have a range of speeds, which is why the root mean square speed is used.", diff=1, kind="recall")
calc("P36-703", r"What is the mean kinetic energy of a molecule of an ideal gas at ~27 °C~?",
    1.5 * k_ * 300, 2, "J", [(1.5 * k_ * 27, "used the temperature in °C"), (k_ * 300, "left out the factor of 3/2"), (.5 * k_ * 300, "used ½kT instead of 3/2 kT")],
    r"\(\tfrac32kT = 1.5 \times 1.38 \times 10^{-23} \times 300 = 6.2 \times 10^{-21}\text{ J}\).", diff=1)
word("P36-704", "The kelvin temperature of an ideal gas is doubled. By what factor does the rms speed of its molecules increase?",
    r"\(\sqrt2\)", [("1", "the speed must rise with temperature"), ("2", "the mean square speed doubles, not the rms speed"), ("4", "squared instead of taking the square root")],
    r"\(\tfrac12m(c_{rms})^2 = \tfrac32kT\), so \(c_{rms} \propto \sqrt T\).", pos="B", kind="calc", diff=1)
calc("P36-705", r"Four molecules have speeds of ~200 m s-1~, ~400 m s-1~, ~600 m s-1~ and ~800 m s-1~. What is their rms speed?",
    sqrt((4 + 16 + 36 + 64) / 4) * 100, 3, "m s-1", [(500, "gave the mean speed"), (sqrt(120) * 100, "didn't divide by the number of molecules"), (sqrt(120) * 100 / 4, "divided by 4 after taking the square root")],
    r"Mean square speed \(= \dfrac{200^2 + 400^2 + 600^2 + 800^2}{4} = 3.00 \times 10^5\text{ m}^2\text{ s}^{-2}\). The square root is \(548\text{ m s}^{-1}\).", diff=1)
calc("P36-706", r"The molar mass of oxygen is ~0.032 kg mol-1~. What is the rms speed of oxygen molecules at ~290 K~?",
    sqrt(3 * R_ * 290 / 0.032), 2, "m s-1", [(sqrt(R_ * 290 / 0.032), "left out the factor of 3"), (sqrt(3 * R_ * 290 / 32), "left the molar mass in grams"), (sqrt(3 * R_ * 17 / 0.032), "used the temperature in °C")],
    r"\(\tfrac12M(c_{rms})^2 = \tfrac32RT\) for one mole, so \(c_{rms} = \sqrt{\dfrac{3 \times 8.31 \times 290}{0.032}} = 480\text{ m s}^{-1}\).")
calc("P36-707", r"A gas has a density of ~0.18 kg m-3~ at a pressure of ~1.0e5 Pa~. What is the rms speed of its molecules?",
    sqrt(3e5 / .18), 2, "m s-1", [(sqrt(1e5 / .18), "left out the factor of 3"), (3e5 / .18, "forgot to take the square root"), (sqrt(1e5 / .54), "put the factor of 3 on the wrong side")],
    r"\(p = \tfrac13\rho(c_{rms})^2\), so \(c_{rms} = \sqrt{\dfrac{3 \times 1.0 \times 10^5}{0.18}} = 1.3 \times 10^3\text{ m s}^{-1}\).")
word("P36-708", "A mixture of helium and neon is in thermal equilibrium. A neon atom has five times the mass of a helium atom. Which row compares the atoms?",
    r"mean kinetic energies equal; rms speed of helium is \(\sqrt5\) times that of neon",
    [("mean kinetic energies equal; rms speed of helium is 5 times that of neon", "forgot the square root: ½mc² is the same for both"), (r"mean kinetic energy of neon is 5 times greater; rms speeds equal", "at the same temperature the mean kinetic energies are equal"), ("mean kinetic energies equal; rms speeds equal", "equal kinetic energy with different mass means different speeds")],
    r"At one temperature the mean kinetic energy \(\tfrac32kT\) is the same for all gases. So \(c_{rms} \propto 1/\sqrt m\), and helium is \(\sqrt5\) times faster.", pos="B")
word("P36-709", "A molecule of mass m moves at right angles to a wall with speed u and rebounds elastically. The opposite walls of the box are a distance l apart. What is the average force that this molecule exerts on the wall?",
    r"\(\dfrac{mu^2}{l}\)", [(r"\(\dfrac{mu^2}{2l}\)", "used a momentum change of mu instead of 2mu"), (r"\(\dfrac{2mu^2}{l}\)", "used a time l/u between hits instead of 2l/u"), (r"\(\dfrac{mu^2}{3l}\)", "included the ⅓ that comes from averaging over three directions")],
    r"The momentum change per hit is \(2mu\), and the time between hits on the same wall is \(2l/u\). Force \(= \dfrac{2mu}{2l/u} = \dfrac{mu^2}{l}\).", kind="calc")
word("P36-710", "A fixed mass of gas is heated at constant volume. Which statement explains the increase in pressure?",
    "The molecules hit the walls more often, and with a greater change of momentum each time.",
    [("The molecules hit the walls more often, but with the same change of momentum each time.", "faster molecules have more momentum, so each hit changes it more"), ("The molecules hit each other more often, and this pushes them outwards.", "pressure comes from collisions with the walls"), ("The molecules expand, so there is less space between them.", "molecules don't get bigger when a gas is heated")],
    "Higher temperature means faster molecules. They reach the walls more often, and each collision changes the momentum by more, so the force on the walls increases.", diff=1)
calc("P36-711", r"What is the total internal energy of ~2.5 mol~ of a monatomic ideal gas at ~350 K~?",
    1.5 * 2.5 * R_ * 350, 2, "J", [(2.5 * R_ * 350, "used nRT, leaving out the 3/2"), (1.5 * R_ * 350, "gave the energy for one mole"), (1.5 * 2.5 * R_ * 77, "converted the temperature to °C")],
    r"The internal energy of an ideal gas is all kinetic: \(\tfrac32nRT = 1.5 \times 2.5 \times 8.31 \times 350 = 1.1 \times 10^4\text{ J}\).")
calc("P36-712", r"The rms speed of the molecules in a sample of gas is ~420 m s-1~ at ~10 °C~. To what temperature must the gas be heated for the rms speed to be ~630 m s-1~?",
    283 * 2.25 - 273, 3, "°C", [(10 * 2.25, "used the Celsius temperature in the ratio"), (283 * 1.5 - 273, "forgot to square the speed ratio"), (283 * 2.25, "gave the temperature in kelvin")],
    r"\(T \propto (c_{rms})^2\): \(T = 283 \times (630/420)^2 = 637\text{ K}\), which is \(364\text{ °C}\).", diff=3)
word("P36-713", "How do the gas laws differ from the kinetic theory of gases?",
    "The gas laws come from experiments; the kinetic theory is a model derived from assumptions.",
    [("The gas laws are derived from the kinetic theory; the kinetic theory comes from experiments.", "this is the wrong way round"), ("The gas laws apply to ideal gases; the kinetic theory applies only to real gases.", "the kinetic theory model describes an ideal gas"), ("The gas laws describe molecules; the kinetic theory describes pressure, volume and temperature only.", "it is the kinetic theory that describes molecules")],
    "Boyle's and Charles's laws are empirical: they summarise measurements. The kinetic theory explains them using a model of moving molecules.", kind="recall", diff=1)
calc("P36-714", r"An ideal gas at ~1.0e5 Pa~ and volume ~0.030 m3~ is compressed to ~0.010 m3~, and its pressure rises to ~4.5e5 Pa~. By what factor does the rms speed of its molecules change?",
    sqrt(1.5), 3, "", [(1.5, "found the ratio of temperatures but not its square root"), (sqrt(4.5), "ignored the change of volume"), (sqrt(1 / 1.5), "inverted the ratio")],
    r"\(pV\) goes from \(3000\) to \(4500\text{ J}\), so the mean square speed is 1.5 times larger. The rms speed changes by \(\sqrt{1.5} = 1.22\).", diff=3)

S = "3.6.1.1"
calc("P36-114", r"A ~0.30 kg~ ball on a light string is released from rest with the string horizontal. It swings down in a vertical circle. What is the tension in the string at the lowest point?", 3 * .3 * g, 2, "N", [(.3 * g, "used only the weight, as if the ball were at rest"), (2 * .3 * g, "gave the resultant (centripetal) force, mv²/r, and left out the weight"), (5 * .3 * g, "used a fall of twice the length of the string")],
    r"The ball falls a height \(r\): \(\tfrac12mv^2 = mgr\), so \(\dfrac{mv^2}{r} = 2mg\). \(T - mg = 2mg\), so \(T = 3mg = 3 \times 0.30 \times 9.81 = 8.8\text{ N}\).", diff=3)
calc("P36-115", r"A coin on a horizontal turntable slips if it is more than ~160 mm~ from the axis when the turntable rotates at a certain rate. The rate of rotation is doubled. What is now the greatest distance from the axis at which the coin doesn't slip?", 40, 2, "mm", [(80, "took F ∝ ωr instead of ω²r"), (320, "multiplied by 2"), (640, "multiplied by 4 instead of dividing")],
    r"The greatest friction force is fixed, so \(m\omega^2r\) is the same at the limit. Doubling \(\omega\) makes \(r\) four times smaller: \(40\text{ mm}\).", diff=2)

S = "3.6.1.3"
word("P36-315", "A mass on a spring moves with simple harmonic motion of amplitude A. At what displacement is its kinetic energy three times its potential energy?", r"\(\dfrac A2\)", [(r"\(\dfrac A4\)", "took the potential energy as proportional to x: a quarter of the energy is at A/2"), (r"\(\dfrac{A}{\sqrt3}\)", "set the potential energy equal to a third of the total instead of a quarter"), (r"\(\dfrac{\sqrt3A}{2}\)", "this is where the potential energy is three times the kinetic energy")],
    r"The potential energy is a quarter of the total: \(\tfrac12kx^2 = \tfrac14 \times \tfrac12kA^2\), so \(x = \tfrac12A\).", pos="B", kind="calc", diff=3)
calc("P36-316", r"A mass on a spring oscillates with a period of ~0.80 s~. When ~0.20 kg~ is added to it, the period becomes ~1.0 s~. What was the original mass?", .2 / .5625, 2, "kg", [(.2 / .25, "took the period as proportional to the mass"), (.2 / .5625 + .2, "gave the total mass after the addition"), (.2 * .5625, "multiplied by 0.5625 instead of dividing")],
    r"\(T^2 \propto m\), so \(\dfrac{m + 0.20}{m} = \left(\dfrac{1.0}{0.80}\right)^2 = 1.5625\). \(m = \dfrac{0.20}{0.5625} = 0.36\text{ kg}\).", diff=3)

S = "3.6.1.4"
calc("P36-413", r"The body of an empty car has a mass of ~1200 kg~. It sinks by ~40 mm~ when a load of ~300 kg~ is added. The loaded car drives over bumps that are ~8.0 m~ apart. At what speed do the bumps make its body resonate?", 8 / (2 * pi) * sqrt(300 * g / .04 / 1500), 2, "m s-1", [(8 / (2 * pi) * sqrt(300 * g / .04 / 1200), "used the mass of the empty car"), (8 / (2 * pi) * sqrt(300 * g / .04 / 300), "used the mass of the load alone"), (8 * sqrt(300 * g / .04 / 1500), "used ω as the frequency")],
    r"\(k = \dfrac{300 \times 9.81}{0.040} = 7.4 \times 10^4\text{ N m}^{-1}\). \(f = \dfrac{1}{2\pi}\sqrt{\dfrac{k}{1500}} = 1.1\text{ Hz}\). The car must cover \(8.0\text{ m}\) in each period: \(v = 8.0 \times 1.11 = 8.9\text{ m s}^{-1}\).", diff=3)
word("P36-414", "A lightly damped mass–spring system is driven at a frequency that rises slowly from far below its natural frequency to far above it. How does the phase difference between the displacement of the driver and that of the mass change?", "from about zero to about π, passing π/2 at resonance", [("from about π to about zero, passing π/2 at resonance", "at low frequency the mass follows the driver, so they are in phase"), ("from about zero to about π/2, reaching it at resonance", "the phase lag goes on growing above resonance"), ("it stays at π/2 at all frequencies", "this is the value at resonance only")],
    "Well below resonance the mass follows the driver, almost in phase. At resonance it lags by π/2, and well above resonance it is almost in antiphase.", diff=3)

S = "3.6.2.2"
calc("P36-615", r"A flask open to the air is heated from ~27 °C~ to ~127 °C~. What fraction of the air in the flask escapes?", .25, 2, "", [(100 / 300, "divided the change in temperature by the initial instead of the final kelvin temperature"), (.75, "gave the fraction that stays in the flask"), (1 - 27 / 127, "used temperatures in °C")],
    r"\(p\) and \(V\) are constant, so \(n \propto \dfrac1T\). The fraction left is \(\dfrac{300}{400} = 0.75\), so \(0.25\) escapes.", diff=3)
calc("P36-616", r"An ideal gas at ~300 K~ has a volume of ~0.010 m3~. It is heated at a constant pressure of ~1.0e5 Pa~ and does ~400 J~ of work as it expands. What is its final temperature?", 420, 2, "K", [(120, "gave the rise in temperature"), (300 / 1.4, "divided by the ratio of the volumes"), (300 / .6, "subtracted the increase in volume from 0.010 m³")],
    r"\(\Delta V = \dfrac{W}{p} = \dfrac{400}{1.0 \times 10^5} = 0.0040\text{ m}^3\), so the volume becomes \(0.014\text{ m}^3\). \(T = 300 \times \dfrac{0.014}{0.010} = 420\text{ K}\).", diff=3)

S = "3.6.2.3"
calc("P36-715", r"The molar mass of helium is ~0.0040 kg mol-1~ and that of neon is ~0.020 kg mol-1~. At what temperature do neon atoms have the same rms speed as helium atoms at ~300 K~?", 1500, 2, "K", [(300, "assumed equal temperatures give equal speeds; they give equal mean kinetic energies"), (60, "divided by the ratio of the masses"), (300 * sqrt(5), "used the square root of the ratio of the masses")],
    r"\(c_{rms}^2 = \dfrac{3RT}{M}\), so \(\dfrac TM\) must be the same. \(T = 300 \times \dfrac{0.020}{0.0040} = 1500\text{ K}\).", diff=2)
calc("P36-716", r"A sealed rigid container holds ~1.2 mol~ of a monatomic ideal gas. The gas is given ~500 J~ of energy by heating. By how much does its temperature rise?", 500 / (1.8 * R_), 2, "K", [(500 / (1.2 * R_), "used nRT for the internal energy, leaving out the 3/2"), (500 / (1.5 * R_), "used one mole"), (500 / (.6 * R_), "used ½nRT for the internal energy")],
    r"No work is done, so all the energy increases the internal energy: \(\tfrac32nR\Delta T = 500\). \(\Delta T = \dfrac{500}{1.5 \times 1.2 \times 8.31} = 33\text{ K}\).", diff=3)
