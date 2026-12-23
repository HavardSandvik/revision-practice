# 3.3 Waves. Loaded by physics_questions.py.
import diagrams as D
c0 = 3.00e8

def sine(A, lam, x1, n=120, x0=0.0, phase=0.0):
    return [(x0 + (x1 - x0) * k / n, A * math.sin(2 * pi * (x0 + (x1 - x0) * k / n) / lam + phase)) for k in range(n + 1)]

# ================================================================== 3.3.1.1 Progressive waves
S = "3.3.1.1"
num("P33-101", S, r"A radio station broadcasts at \(98\text{ MHz}\). What is the wavelength of the waves?",
    [3.06, 30.6, 3060, 2.94e16], c0 / 98e6, 3, U["m"],
    [None, "used 9.8 MHz", "used kHz instead of MHz", "multiplied c by f"],
    r"\(\lambda = c/f = 3.00 \times 10^8 / 98 \times 10^6 = 3.06\text{ m}\).", diff=1,
    wrongvals={1: c0 / 9.8e6, 2: c0 / 98e3, 3: c0 * 98e6})

txt("P33-102", S, r"Two points on a progressive wave are \(0.15\text{ m}\) apart along the direction of travel. The wavelength is \(0.60\text{ m}\). What is their phase difference?",
    [r"\(\dfrac{\pi}{4}\text{ rad}\)", r"\(\dfrac{\pi}{2}\text{ rad}\)", r"\(\pi\text{ rad}\)", r"\(4\pi\text{ rad}\)"], "B",
    ["used π instead of 2π for a whole cycle", None, "that would need half a wavelength", "divided the wavelength by the separation"],
    r"\(0.15/0.60 = \tfrac14\) of a cycle, so \(\Delta\phi = \tfrac14 \times 2\pi = \tfrac{\pi}{2}\text{ rad}\).", diff=1, ordered=True)

wg = graph([sine(3, 0.8, 1.6)], "distance / m", "displacement / mm", 1.7, 4, [0, 0.4, 0.8, 1.2, 1.6], [-4, -2, 0, 2, 4], ymin=-4)
num("P33-103", S, r"The graph shows the displacement of the particles in a sound wave against distance at one instant. The speed of sound is \(340\text{ m s}^{-1}\).<br>" + wg + "<br>What is the frequency of the wave?",
    [213, 425, 850, 1.13e5], 340 / 0.8, 3, r"\text{ Hz}",
    ["took the wavelength as 1.6 m", None, "took the wavelength as half a cycle (0.4 m)", "multiplied speed by amplitude in mm... used 340/0.003"],
    r"One complete cycle spans \(0.80\text{ m}\), so \(\lambda = 0.80\text{ m}\). \(f = v/\lambda = 340/0.80 = 425\text{ Hz}\).", kind="graph", diff=2,
    wrongvals={0: 340 / 1.6, 2: 340 / 0.4, 3: 340 / 0.003})
PQ[-1]["why"][3] = "divided the speed by the amplitude (3 mm) instead of the wavelength"

osc = graph([sine(2, 4, 8)], "time base 2 ms / div", "y / div", 8.4, 3, [0, 1, 2, 3, 4, 5, 6, 7, 8], [-3, -2, -1, 0, 1, 2, 3], ymin=-3)
num("P33-104", S, r"An oscilloscope shows the trace below. The time base is set to \(2.0\text{ ms}\) per division.<br>" + osc + "<br>What is the frequency of the signal?",
    [62.5, 125, 250, 500], 1 / (4 * 2e-3), 3, r"\text{ Hz}",
    ["read two cycles as one", None, "took half a cycle as the period", "took one division as the period"],
    r"One cycle spans 4 divisions: \(T = 4 \times 2.0\text{ ms} = 8.0\text{ ms}\). \(f = 1/T = 125\text{ Hz}\).", kind="graph", diff=2,
    wrongvals={0: 1 / (8 * 2e-3), 2: 1 / (2 * 2e-3), 3: 1 / 2e-3})

pq5 = graph([sine(2, 0.8, 1.0)], "distance / m", "displacement", 1.05, 3, [0, 0.2, 0.4, 0.6, 0.8, 1.0], [], ymin=-3,
            labels=[(0.1, 2.0, "P"), (0.4, 0.6, "Q")], points=[(0.1, 2 * math.sin(2 * pi * 0.1 / 0.8)), (0.4, 0.0)])
txt("P33-105", S, "The graph shows a progressive wave at one instant. What is the phase difference between the particles at P and Q?<br>" + pq5,
    [r"\(\dfrac{\pi}{4}\text{ rad}\)", r"\(\dfrac{3\pi}{8}\text{ rad}\)", r"\(\dfrac{3\pi}{4}\text{ rad}\)", r"\(\dfrac{5\pi}{4}\text{ rad}\)"], "C",
    ["used P's distance from the origin, 0.1 m", "used π for a full cycle", None, "measured the long way round the cycle"],
    r"P is at \(0.1\text{ m}\) and Q at \(0.4\text{ m}\): \(\Delta x = 0.3\text{ m}\) and \(\lambda = 0.8\text{ m}\). \(\Delta\phi = 2\pi \times 0.3/0.8 = \tfrac{3\pi}{4}\text{ rad}\).", kind="graph", diff=2, ordered=True)

lam = 1.0
pts = [(0.125, "P"), (0.25, "Q"), (0.375, "R"), (0.75, "S")]
tg = graph([sine(2, lam, 1.0)], "distance", "displacement", 1.05, 3, [], [], ymin=-3,
           labels=[(x, 2 * math.sin(2 * pi * x) + (0.55 if 2 * math.sin(2 * pi * x) >= 0 else -0.85), L) for x, L in pts],
           points=[(x, 2 * math.sin(2 * pi * x)) for x, _ in pts])
# particle velocity for a wave moving in +x: v_y = -v * dy/dx; moving down where the slope is positive
slopes = {L: math.cos(2 * pi * x) for x, L in pts}
assert slopes["P"] > 0.5 and abs(slopes["Q"]) < 1e-9 and slopes["R"] < -0.5
txt("P33-106", S, "A transverse wave travels to the right along a rope. The graph shows the rope at one instant. Which point is moving downwards at this instant?<br>" + tg,
    ["P", "Q", "R", "S"], "A",
    [None, "a crest is momentarily at rest", "R is moving upwards: the crest is about to arrive there", "a trough is momentarily at rest"],
    "For a wave moving right, each point is about to copy the point just to its left. P is on the leading side of the crest just after it has passed... more simply: the crest at Q has just passed P, so P is now moving down towards the trough behind it. R is ahead of the crest and is moving up.", kind="graph", diff=3, ordered=True)
PQ[-1]["solution"] = "For a wave moving right, each point is about to do what the point just to its left is doing now. The point just left of P is lower than P, so P is moving down. The point just left of R is higher, so R is moving up; Q and S, at a crest and a trough, are momentarily at rest."

num("P33-107", S, r"A radar transmitter emits pulses of microwaves of frequency \(3.0\text{ GHz}\). Each pulse lasts \(2.0\ \mu\text{s}\). How many complete waves are in each pulse?",
    [6.0, 6.0e3, 6.0e6, 1.5e15], 3.0e9 * 2.0e-6, 2, "",
    ["ignored both prefixes", None, "used milliseconds instead of microseconds", "divided the frequency by the time"],
    r"Number of waves \(= f \times t = 3.0 \times 10^9 \times 2.0 \times 10^{-6} = 6.0 \times 10^3\).", diff=2,
    wrongvals={0: 6.0, 2: 3.0e9 * 2.0e-3, 3: 3.0e9 / 2.0e-6})

v = 2.4 / 8e-3
num("P33-108", S, r"A wave on a string travels \(2.4\text{ m}\) in \(8.0\text{ ms}\). Its frequency is \(150\text{ Hz}\). What is its wavelength?",
    [2.0, 4.0, 300, 4.5e4], v / 150, 2, U["m"],
    [None, "doubled the wavelength", "gave the wave speed instead", "multiplied v by f"],
    r"\(v = 2.4/8.0 \times 10^{-3} = 300\text{ m s}^{-1}\). \(\lambda = v/f = 300/150 = 2.0\text{ m}\).", diff=2,
    wrongvals={1: 2 * v / 150, 2: v, 3: v * 150})

txt("P33-109", S, r"Two points on a wave of frequency \(100\text{ Hz}\) oscillate with the same amplitude. Point Y reaches its maximum displacement \(2.5\text{ ms}\) after point X. What is their phase difference?",
    [r"\(\dfrac{\pi}{4}\text{ rad}\)", r"\(\dfrac{\pi}{2}\text{ rad}\)", r"\(\pi\text{ rad}\)", r"\(\dfrac{3\pi}{2}\text{ rad}\)"], "B",
    ["used π for a full cycle", None, "took the period as 5 ms", "subtracted from a full cycle"],
    r"\(T = 1/100 = 10\text{ ms}\). \(2.5\text{ ms}\) is \(\tfrac14\) of a period, so \(\Delta\phi = \tfrac{\pi}{2}\text{ rad}\).", diff=2, ordered=True)

txt("P33-110", S, r"Two particles on a progressive wave are \(1.5\) wavelengths apart. Which statement is correct?",
    ["They are in phase.", "They are in antiphase.", r"Their phase difference is \(\dfrac{3\pi}{2}\text{ rad}\).", "Their phase difference depends on the amplitude."], "B",
    ["that would need a whole number of wavelengths", None, "used π instead of 2π per wavelength", "phase difference depends only on separation and wavelength"],
    r"\(1.5\lambda\) corresponds to \(1.5 \times 2\pi = 3\pi\), which is the same as \(\pi\): antiphase.", diff=1)

dt = graph([sine(5, 4, 10)], "time / ms", "displacement / mm", 10.5, 6, [0, 2, 4, 6, 8, 10], [-6, -3, 0, 3, 6], ymin=-6)
num("P33-111", S, r"The graph shows how the displacement of one particle varies with time as a sound wave passes. The speed of sound is \(320\text{ m s}^{-1}\).<br>" + dt + "<br>What is the wavelength?",
    [1.28, 2.56, 3.20, 8.0e4], 320 * 4e-3, 3, U["m"],
    [None, "took two cycles as the period", "used the whole 10 ms shown as the period", "divided speed by period"],
    r"This is a displacement–time graph, so one cycle gives the period: \(T = 4.0\text{ ms}\). \(\lambda = vT = 320 \times 4.0 \times 10^{-3} = 1.28\text{ m}\).", kind="graph", diff=2,
    wrongvals={1: 320 * 8e-3, 2: 320 * 10e-3, 3: 320 / 4e-3})

num("P33-112", S, r"Sound passes from air, where its speed is \(340\text{ m s}^{-1}\), into water, where its speed is \(1500\text{ m s}^{-1}\). What is \(\dfrac{\text{wavelength in water}}{\text{wavelength in air}}\)?",
    [0.227, 1.00, 4.41, 19.5], 1500 / 340, 3, "",
    ["inverted the ratio", "assumed the wavelength doesn't change", None, "squared the ratio of speeds"],
    r"The frequency is set by the source and doesn't change, so \(\lambda \propto v\): ratio \(= 1500/340 = 4.41\).", diff=2,
    wrongvals={0: 340 / 1500, 1: 1.0, 3: (1500 / 340) ** 2})

# ================================================================== 3.3.1.2 Longitudinal and transverse waves
S = "3.3.1.2"
txt("P33-201", S, "Which of these is a longitudinal wave?",
    ["a sound wave in air", "a microwave", "a wave on a stretched string", "light"], "A",
    [None, "all electromagnetic waves are transverse", "the string moves at right angles to the wave", "electromagnetic, so transverse"],
    "In sound the air particles oscillate parallel to the direction of energy transfer.", kind="recall", diff=1)

txt("P33-202", S, "Which property shows that a type of wave is transverse?",
    ["It can be diffracted.", "It can be polarised.", "It can be refracted.", "It can interfere."], "B",
    ["all waves diffract", None, "all waves refract", "all waves can interfere"],
    "Only transverse waves can be polarised, because only they have a direction of oscillation at right angles to the motion that can be restricted to one plane.", kind="recall", diff=1)

txt("P33-203", S, "In a longitudinal wave, how do the particles of the medium move?",
    ["at right angles to the direction of energy transfer", "parallel to the direction of energy transfer", "in circles around their rest positions", "along with the wave, at the wave speed"], "B",
    ["that describes a transverse wave", None, "not for an A-level longitudinal wave", "particles oscillate about fixed positions; only energy travels"],
    "Longitudinal: oscillations parallel to the direction of energy transfer, forming compressions and rarefactions.", kind="recall", diff=1)

txt("P33-204", S, "Unpolarised light passes through two polarising filters whose transmission axes are parallel. The second filter is then rotated through 360°. How many times during the rotation is the transmitted intensity zero?",
    ["1", "2", "3", "4"], "B",
    ["the filters are crossed twice in each full turn", None, "counted an extra position", "counted the maxima as well as the minima"],
    "The filters are crossed after 90° and again after 270° of rotation, so the intensity is zero twice per full turn (maxima at 0°, 180° and 360°).", diff=2, ordered=True)

txt("P33-205", S, "A TV transmitter emits vertically polarised radio waves. How should the rods of a receiving aerial be arranged for the strongest signal?",
    ["horizontal and pointing at the transmitter", "vertical", "horizontal and at right angles to the direction of the transmitter", "at 45° to the vertical"], "B",
    ["the rods must be parallel to the oscillating electric field", None, "still at right angles to the field", "only part of the signal would be received"],
    "The aerial rods must be aligned with the plane of polarisation (the oscillating electric field), so vertical.", diff=2)

txt("P33-206", S, "Which of the following statements is/are correct?<br>1. All electromagnetic waves are transverse.<br>2. All electromagnetic waves travel at the same speed in a vacuum.<br>3. Sound waves can be polarised.",
    ["1 only", "1 and 2 only", "2 and 3 only", "1, 2 and 3"], "B",
    ["2 is also correct", None, "1 is correct and 3 is wrong", "sound is longitudinal, so cannot be polarised"],
    r"Electromagnetic waves are transverse and all travel at \(3.00 \times 10^8\text{ m s}^{-1}\) in a vacuum. Sound is longitudinal and cannot be polarised.", diff=2, ordered=True)

lw = D.longitudinal("0.17 m", desc="Longitudinal wave: lines bunched into compressions C; the distance between the centres of two adjacent compressions is 0.17 m")
num("P33-207", S, r"The diagram represents a sound wave of frequency \(2.0\text{ kHz}\) at one instant. C marks the centres of compressions.<br>" + lw + "<br>What is the speed of the sound?",
    [170, 340, 680, 1.2e4], 2.0e3 * 0.17, 2, U["ms"],
    ["took the wavelength as half the distance between compressions", None, "doubled the wavelength", "divided frequency by wavelength"],
    r"Adjacent compression centres are one wavelength apart: \(\lambda = 0.17\text{ m}\). \(v = f\lambda = 2000 \times 0.17 = 340\text{ m s}^{-1}\).", diff=2,
    wrongvals={0: 2e3 * 0.085, 2: 2e3 * 0.34, 3: 2e3 / 0.17})

num("P33-208", S, r"In a longitudinal wave, the distance between the centre of a compression and the centre of the nearest rarefaction is \(0.40\text{ m}\). What is the wavelength?",
    [0.20, 0.40, 0.80, 1.6], 0.80, 2, U["m"],
    ["halved instead of doubling", "a compression to the next compression is one wavelength, not compression to rarefaction", None, "doubled twice"],
    r"A compression and the next rarefaction are half a wavelength apart, so \(\lambda = 2 \times 0.40 = 0.80\text{ m}\).", diff=1)

txt("P33-209", S, "Light reflected from water is partly polarised, with its oscillations mainly horizontal. Why do polarising sunglasses reduce this glare?",
    ["Their transmission axis is horizontal, so they let the reflected light through.", "Their transmission axis is vertical, so they block most of the reflected light.", "They absorb all polarised light.", "They reduce the frequency of the reflected light."], "B",
    ["that would let the glare through", None, "they block only light polarised at right angles to their axis", "frequency is unchanged by a polariser"],
    "A polariser transmits oscillations parallel to its axis. With a vertical axis, the mainly horizontal oscillations of the reflected light are largely blocked.", diff=2)

txt("P33-210", S, "Which pair consists only of transverse waves?",
    ["sound and light", "radio waves and waves on a stretched string", "ultrasound and microwaves", "sound and waves on a stretched string"], "B",
    ["sound is longitudinal", None, "ultrasound is longitudinal", "sound is longitudinal"],
    "Radio waves are electromagnetic (transverse) and a stretched string oscillates at right angles to the wave's direction.", kind="recall", diff=1)

txt("P33-211", S, "A microwave transmitter emits vertically polarised microwaves towards a receiver. A grille of parallel metal rods is placed between them and rotated. When is the received signal largest?",
    ["when the rods are vertical", "when the rods are horizontal", "when the rods are at 45° to the vertical", "the signal is the same at all angles"], "B",
    ["rods parallel to the field absorb or reflect the waves", None, "only part of the signal gets through", "the grille acts as a polariser for the microwaves"],
    "The oscillating electric field drives currents along rods parallel to it, so energy is absorbed or reflected. With the rods horizontal (at right angles to the field), the waves pass through.", diff=3)

txt("P33-212", S, "Which statement about electromagnetic waves is correct?",
    ["They need a medium to travel through.", "They are longitudinal.", "They can travel through a vacuum and are transverse.", "Radio waves travel faster than light in a vacuum."], "C",
    ["they travel through a vacuum", "they are transverse", None, "all travel at the same speed in a vacuum"],
    "Electromagnetic waves are transverse, need no medium, and all travel at the same speed in a vacuum.", kind="recall", diff=1)

# ================================================================== 3.3.1.3 Superposition and stationary waves
S = "3.3.1.3"
num("P33-301", S, r"Adjacent nodes on a stationary wave are \(0.25\text{ m}\) apart. What is the wavelength?",
    [0.125, 0.25, 0.50, 1.0], 0.50, 2, U["m"],
    ["halved instead of doubling", "took node spacing as a whole wavelength", None, "multiplied by 4"],
    r"Adjacent nodes are half a wavelength apart: \(\lambda = 2 \times 0.25 = 0.50\text{ m}\).", kind="recall", diff=1)

f1 = (1 / (2 * 0.80)) * math.sqrt(40 / 1.0e-3)
num("P33-302", S, r"A string of length \(0.80\text{ m}\) and mass per unit length \(1.0 \times 10^{-3}\text{ kg m}^{-1}\) is under a tension of \(40\text{ N}\). What is the frequency of its first harmonic?",
    [125, 250, 500, 2.5e4], f1, 3, r"\text{ Hz}",
    [None, "used 1/l instead of 1/2l", "used l/2 instead of 2l", "forgot the square root"],
    r"\(f = \dfrac{1}{2l}\sqrt{\dfrac{T}{\mu}} = \dfrac{1}{1.6}\sqrt{\dfrac{40}{1.0 \times 10^{-3}}} = \dfrac{200}{1.6} = 125\text{ Hz}\).", diff=2,
    wrongvals={1: 2 * f1, 2: 4 * f1, 3: (1 / 1.6) * 40 / 1e-3})

num("P33-303", S, "A stretched string vibrates in its first harmonic. Its length is halved and its tension is doubled, with the same wire. By what factor does the first-harmonic frequency change?",
    [1.41, 2.00, 2.83, 4.00], 2 * math.sqrt(2), 3, "",
    ["only allowed for the tension", "only allowed for the length", None, "doubled for each change, ignoring the square root"],
    r"\(f \propto \dfrac{1}{l}\sqrt{T}\): halving \(l\) doubles \(f\); doubling \(T\) multiplies it by \(\sqrt{2}\). Overall \(2\sqrt{2} = 2.83\).", diff=3,
    wrongvals={0: math.sqrt(2), 1: 2, 3: 4})

st3 = D.stationary(3, "1.2 m", desc="String 1.2 m long fixed at both ends, vibrating with three loops")
num("P33-304", S, r"The diagram shows a string \(1.2\text{ m}\) long vibrating in a stationary wave at \(150\text{ Hz}\).<br>" + st3 + "<br>What is the speed of the waves on the string?",
    [60, 120, 180, 360], 150 * (2 * 1.2 / 3), 2, U["ms"],
    ["took each loop as a full wavelength", None, "took the whole string as one wavelength", "took the whole string as half a wavelength"],
    r"Three loops, each half a wavelength: \(\tfrac32\lambda = 1.2\text{ m}\), so \(\lambda = 0.80\text{ m}\). \(v = f\lambda = 150 \times 0.80 = 120\text{ m s}^{-1}\).", diff=2,
    wrongvals={0: 150 * 0.4, 2: 150 * 1.2, 3: 150 * 2.4})

st2 = D.stationary(2, "", points=[(0.25, "P"), (0.62, "Q")], desc="String fixed at both ends vibrating with two loops; P is in the first loop and Q in the second")
txt("P33-305", S, "The diagram shows a stationary wave on a string. P and Q are points on the string.<br>" + st2 + "<br>What is the phase difference between the oscillations of P and Q?",
    ["0", r"\(\dfrac{\pi}{2}\text{ rad}\)", r"\(\pi\text{ rad}\)", r"\(2\pi\text{ rad}\)"], "C",
    ["points in the same loop are in phase, but these are in adjacent loops", "phase differences on a stationary wave are 0 or π only", None, "2π is the same as in phase"],
    r"On a stationary wave, all points between two adjacent nodes oscillate in phase, and points in adjacent loops are in antiphase: \(\pi\text{ rad}\).", diff=2, ordered=True)

txt("P33-306", S, "Which statement about a stationary wave is correct?",
    ["The amplitude is the same at every point.", "Energy is transferred along the wave.", "The amplitude is different at different points.", "Adjacent antinodes are one wavelength apart."], "C",
    ["that describes a progressive wave", "a stationary wave does not transfer energy", None, "they are half a wavelength apart"],
    "A stationary wave stores energy; its amplitude varies from zero at nodes to a maximum at antinodes, which are half a wavelength apart.", kind="recall", diff=1)

txt("P33-307", S, "Which conditions are needed for two progressive waves to form a stationary wave?",
    ["same frequency, travelling in the same direction", "same frequency, travelling in opposite directions", "different frequencies, travelling in opposite directions", "same amplitude only"], "B",
    ["waves in the same direction just superpose into another progressive wave", None, "the pattern wouldn't stay still", "the frequencies must match"],
    "Two waves of the same frequency (and similar amplitude) travelling in opposite directions superpose to give a stationary pattern, usually from a wave and its reflection.", kind="recall", diff=1)

mu = 7800 * pi * (0.25e-3) ** 2
f8 = (1 / (2 * 0.60)) * math.sqrt(50 / mu)
num("P33-308", S, r"A steel wire of diameter \(0.50\text{ mm}\) is stretched between two points \(0.60\text{ m}\) apart with a tension of \(50\text{ N}\). The density of steel is \(7800\text{ kg m}^{-3}\). What is the frequency of the first harmonic?",
    [75.3, 151, 301, 2.72e4], f8, 3, r"\text{ Hz}",
    ["used the diameter as the radius", None, "used 1/l instead of 1/2l", "forgot the square root"],
    r"\(\mu = \rho A = 7800 \times \pi (0.25 \times 10^{-3})^2 = 1.53 \times 10^{-3}\text{ kg m}^{-1}\). \(f = \dfrac{1}{2 \times 0.60}\sqrt{\dfrac{50}{1.53 \times 10^{-3}}} = 151\text{ Hz}\).", diff=3,
    wrongvals={0: (1 / 1.2) * math.sqrt(50 / (4 * mu)), 2: 2 * f8, 3: (1 / 1.2) * 50 / mu})

grad = 60.0
mu9 = 9.0 / (4 * grad ** 2)
num("P33-309", S, r"In the required practical with a stretched string, a graph of first-harmonic frequency \(f\) against \(1/l\) is a straight line through the origin with gradient \(60\text{ m s}^{-1}\). The tension is \(9.0\text{ N}\). What is the mass per unit length of the string?",
    [6.25e-4, 2.5e-3, 3.75e-2, 0.15], mu9, 3, r"\text{ kg m}^{-1}",
    [None, "forgot the factor of 4 (from the 2 in 2l)", "forgot to square the gradient", "used T divided by the gradient"],
    r"\(f = \dfrac{1}{2}\sqrt{\dfrac{T}{\mu}} \times \dfrac{1}{l}\), so gradient \(= \tfrac12\sqrt{T/\mu}\). \(\mu = \dfrac{T}{4 \times 60^2} = \dfrac{9.0}{14\,400} = 6.25 \times 10^{-4}\text{ kg m}^{-1}\).", kind="practical", diff=3,
    wrongvals={1: 9.0 / 60 ** 2, 2: 9.0 / (4 * 60), 3: 9.0 / 60})

num("P33-310", S, r"Microwaves are reflected from a metal plate and form a stationary wave. A detector moved towards the plate finds minima \(14\text{ mm}\) apart. What is the frequency of the microwaves?",
    [5.36e9, 1.07e10, 2.14e10, 4.29e10], c0 / 0.028, 3, r"\text{ Hz}",
    ["took the wavelength as 56 mm", None, "took the spacing of minima as a full wavelength", "took the wavelength as 7 mm"],
    r"Adjacent minima (nodes) are \(\lambda/2\) apart, so \(\lambda = 28\text{ mm}\). \(f = c/\lambda = 3.00 \times 10^8 / 0.028 = 1.07 \times 10^{10}\text{ Hz}\).", diff=2,
    wrongvals={0: c0 / 0.056, 2: c0 / 0.014, 3: c0 / 0.007})

txt("P33-311", S, "A string vibrates in a stationary wave. At one instant the string is momentarily straight. Which statement is correct at that instant?",
    ["Every point on the string is momentarily at rest.", "The antinodes are moving at their maximum speed.", "The energy of the wave has been lost.", "The antinodes are moving and all other points are at rest."], "B",
    ["the string is straight because the points are passing through equilibrium", None, "the energy is all kinetic at that instant", "all points except the nodes move, each with its own amplitude"],
    "When the string is straight, every point is passing through its equilibrium position, where its speed is greatest. The energy is momentarily all kinetic.", diff=3)

num("P33-312", S, r"A string \(0.90\text{ m}\) long vibrates in its second harmonic. The wave speed on the string is \(270\text{ m s}^{-1}\). What is the frequency?",
    [150, 300, 450, 600], 270 / 0.90, 3, r"\text{ Hz}",
    ["this is the first harmonic", None, "this is the third harmonic", "this is the fourth harmonic"],
    r"In the second harmonic the string holds one full wavelength: \(\lambda = 0.90\text{ m}\). \(f = 270/0.90 = 300\text{ Hz}\).", diff=2,
    wrongvals={0: 270 / 1.8, 2: 270 / 0.6, 3: 270 / 0.45})

# ================================================================== 3.3.2.1 Interference
S = "3.3.2.1"
num("P33-401", S, r"In a Young's double-slit experiment, light of wavelength \(600\text{ nm}\) passes through slits \(0.40\text{ mm}\) apart onto a screen \(2.0\text{ m}\) away. What is the fringe spacing?",
    [0.30e-3, 3.0e-3, 30e-3, 0.30], 600e-9 * 2.0 / 0.40e-3, 2, U["m"],
    ["used D = 0.20 m", None, "used s = 0.040 mm", "used s = 4.0 μm... a power-of-ten slip of 100 in s"],
    r"\(w = \lambda D/s = (600 \times 10^{-9})(2.0)/(0.40 \times 10^{-3}) = 3.0 \times 10^{-3}\text{ m} = 3.0\text{ mm}\).", diff=1,
    wrongvals={0: 600e-9 * 0.2 / 0.40e-3, 2: 600e-9 * 2.0 / 0.040e-3, 3: 600e-9 * 2.0 / 4.0e-6})
PQ[-1]["why"][3] = "slipped two powers of ten in the slit separation"

w2 = 18e-3 / 9
num("P33-402", S, r"In a double-slit experiment the slits are \(0.45\text{ mm}\) apart and the screen is \(1.5\text{ m}\) away. Ten bright fringes are seen, and the distance from the first to the tenth is \(18\text{ mm}\). What is the wavelength?",
    [60e-9, 540e-9, 600e-9, 6000e-9], w2 * 0.45e-3 / 1.5, 2, U["m"],
    ["power-of-ten slip in the slit separation", "divided by 10 fringes instead of 9 spacings", None, "power-of-ten slip the other way"],
    r"Ten bright fringes span 9 spacings: \(w = 18/9 = 2.0\text{ mm}\). \(\lambda = ws/D = (2.0 \times 10^{-3})(0.45 \times 10^{-3})/1.5 = 6.0 \times 10^{-7}\text{ m}\).", diff=3,
    wrongvals={0: w2 * 0.045e-3 / 1.5, 1: 1.8e-3 * 0.45e-3 / 1.5, 3: w2 * 4.5e-3 / 1.5})

txt("P33-403", S, "Two coherent sources are in phase. What is the path difference at the second dark fringe from the centre of the pattern?",
    [r"\(\tfrac12\lambda\)", r"\(\lambda\)", r"\(\tfrac32\lambda\)", r"\(2\lambda\)"], "C",
    ["that is the first dark fringe", "that is the first bright fringe beside the centre", None, "that is the second bright fringe"],
    r"Dark fringes occur where the path difference is \((n + \tfrac12)\lambda\): \(\tfrac12\lambda, \tfrac32\lambda, \ldots\). The second is \(\tfrac32\lambda\).", diff=2, ordered=True)

txt("P33-404", S, "What does it mean for two wave sources to be coherent?",
    ["They have the same amplitude.", "They have a constant phase difference.", "They are exactly in phase at all times.", "They emit light of the same colour."], "B",
    ["amplitude doesn't matter for coherence", None, "a constant phase difference is enough; it needn't be zero", "same frequency alone isn't enough; the phase difference must stay constant"],
    "Coherent sources have the same frequency (wavelength) and a constant phase difference.", kind="recall", diff=1)

txt("P33-405", S, r"Two loudspeakers connected to the same signal generator emit sound of frequency \(680\text{ Hz}\) in phase. The speed of sound is \(340\text{ m s}^{-1}\). At a point P, the path difference from the two speakers is \(0.75\text{ m}\). What is heard at P?",
    ["a maximum, because the path difference is a whole number of wavelengths", "a minimum, because the path difference is an odd number of half-wavelengths", "a maximum, because the path difference is an odd number of half-wavelengths", "neither, because sound waves cannot interfere"], "B",
    ["0.75 m is 1.5 wavelengths", None, "odd half-wavelengths give destructive interference", "sound interferes like any other wave"],
    r"\(\lambda = 340/680 = 0.50\text{ m}\). \(0.75\text{ m} = 1.5\lambda\): the waves arrive in antiphase, so a minimum (quiet) is heard.", diff=2)

txt("P33-406", S, "In a double-slit experiment, the slit separation is halved and the distance to the screen is doubled. By what factor does the fringe spacing change?",
    [r"\(\times\tfrac14\)", r"\(\times 1\)", r"\(\times 2\)", r"\(\times 4\)"], "D",
    ["inverted both changes", "assumed the changes cancel", "only allowed for one change", None],
    r"\(w = \lambda D/s\): doubling \(D\) doubles \(w\), and halving \(s\) doubles it again: \(\times 4\).", diff=1, ordered=True)

txt("P33-407", S, "White light is used in a double-slit experiment. Which describes the pattern?",
    ["identical white fringes everywhere", "a white central fringe; other fringes are coloured, with the blue edge nearer the centre", "a white central fringe; other fringes are coloured, with the red edge nearer the centre", "a dark central fringe with coloured fringes either side"], "B",
    ["each wavelength has a different fringe spacing", None, "red has the longest wavelength, so the widest spacing", "all wavelengths have zero path difference at the centre, so it is bright"],
    r"At the centre all wavelengths reinforce, so it is white. Elsewhere \(w \propto \lambda\), so blue (short wavelength) maxima lie closer to the centre than red.", diff=2)

txt("P33-408", S, "Which is a sensible safety precaution when using a laser in a double-slit experiment?",
    ["Look along the beam to check it is aligned.", "Avoid looking into the beam or its reflections.", "Use a more powerful laser so the fringes are brighter.", "Remove the screen so the light isn't reflected."], "B",
    ["never look along the beam", None, "this increases the risk", "the screen is needed and is not the hazard"],
    "Laser light can damage the retina. Never look into the beam directly or via reflections from shiny surfaces.", kind="recall", diff=1)

num("P33-409", S, r"Microwaves of wavelength \(3.0\text{ cm}\) pass through two slits. A detector moves from the central maximum. What is the path difference at the second minimum from the centre?",
    [1.5e-2, 3.0e-2, 4.5e-2, 6.0e-2], 1.5 * 3.0e-2, 2, U["m"],
    ["this is the first minimum", "this is the first maximum beside the centre", None, "this is the second maximum"],
    r"Minima occur at path differences of \(\tfrac12\lambda, \tfrac32\lambda, \ldots\). The second is \(1.5 \times 3.0 = 4.5\text{ cm}\).", diff=2)

txt("P33-410", S, "Why is a laser a good light source for a double-slit experiment?",
    ["Its light is unpolarised.", "Its light is monochromatic and coherent.", "Its light has a very short wavelength.", "Its light spreads out widely."], "B",
    ["polarisation is not needed", None, "its wavelength is ordinary visible light", "a laser beam hardly spreads"],
    "A laser gives a single wavelength (sharp fringes) and coherent light (a stable interference pattern).", kind="recall", diff=1)

txt("P33-411", S, "Two loudspeakers emit sound of the same frequency, but exactly in antiphase. A listener stands at a point equidistant from both. What is heard?",
    ["a maximum, because the path difference is zero", "a minimum, because the waves arrive in antiphase", "a maximum, because the sources are coherent", "the loudness rises and falls regularly"], "B",
    ["zero path difference gives a maximum only for sources in phase", None, "coherent doesn't mean in phase", "the frequencies are equal, so there are no beats"],
    "With zero path difference, the waves arrive with the same phase difference they left with: π. They cancel, giving a minimum.", diff=3)

num("P33-412", S, r"A double-slit experiment gives a fringe spacing of \(2.7\text{ mm}\) with light of wavelength \(450\text{ nm}\). The light is replaced by light of wavelength \(600\text{ nm}\), with nothing else changed. What is the new fringe spacing?",
    [2.0e-3, 2.7e-3, 3.6e-3, 4.8e-3], 2.7e-3 * 600 / 450, 2, U["m"],
    ["inverted the ratio", "assumed the spacing doesn't depend on wavelength", None, "squared the ratio"],
    r"\(w \propto \lambda\): \(2.7 \times 600/450 = 3.6\text{ mm}\).", diff=1,
    wrongvals={0: 2.7e-3 * 450 / 600, 1: 2.7e-3, 3: 2.7e-3 * (600 / 450) ** 2})

# ================================================================== 3.3.2.2 Diffraction
S = "3.3.2.2"
d1 = 1e-3 / 300
th1 = math.degrees(math.asin(550e-9 / d1))
num("P33-501", S, r"Light of wavelength \(550\text{ nm}\) falls normally on a grating with \(300\) lines per mm. At what angle is the first-order maximum?",
    [9.5, 19.3, 29.7, 80.5], th1, 3, r"^\circ",
    [None, "this is the second order", "this is the third order", "used cos instead of sin"],
    r"\(d = 1/300\text{ mm} = 3.33 \times 10^{-6}\text{ m}\). \(\sin\theta = \lambda/d = 0.165\), so \(\theta = 9.5^\circ\).", diff=2,
    wrongvals={1: math.degrees(math.asin(2 * 550e-9 / d1)), 2: math.degrees(math.asin(3 * 550e-9 / d1)), 3: math.degrees(math.acos(550e-9 / d1))})

d2 = 1e-3 / 500
nmax = int(d2 / 650e-9)
txt("P33-502", S, r"Light of wavelength \(650\text{ nm}\) falls normally on a grating with \(500\) lines per mm. How many maxima are produced in total, including the zero order?",
    ["3", "4", "6", "7"], "D",
    ["counted the orders on one side only", "added the zero order to one side", "forgot the zero order", None],
    r"\(d = 2.0 \times 10^{-6}\text{ m}\). \(n_{\max} < d/\lambda = 3.08\), so \(n = 3\). Three orders each side plus the central maximum: 7.", diff=3, ordered=True)
assert nmax == 3 and 2 * nmax + 1 == 7

txt("P33-503", S, "Monochromatic light passes through a narrow single slit. The light is replaced by light of a longer wavelength. What happens to the central maximum?",
    ["It becomes narrower.", "It becomes wider.", "It stays the same width.", "It splits into two."], "B",
    ["longer wavelength diffracts more", None, "the width depends on wavelength", "the pattern keeps one central maximum"],
    "Diffraction increases as wavelength increases relative to the slit width, so the central maximum spreads out.", diff=1)

th = 20; d4 = 1e-3 / 600
lam4 = d4 * math.sin(math.radians(th))
num("P33-504", S, r"Monochromatic light falls normally on a grating with \(600\) lines per mm. The angle between the two first-order maxima, on opposite sides of the centre, is \(40^\circ\). What is the wavelength?",
    [285e-9, 570e-9, 1070e-9, 1140e-9], lam4, 3, U["m"],
    ["halved the answer", None, "used the whole 40° as θ", "doubled the answer"],
    r"Each first-order maximum is \(20^\circ\) from the centre. \(d = 1.67 \times 10^{-6}\text{ m}\), \(\lambda = d\sin 20^\circ = 5.70 \times 10^{-7}\text{ m}\).", diff=3,
    wrongvals={0: lam4 / 2, 2: d4 * math.sin(math.radians(40)), 3: 2 * lam4})

txt("P33-505", S, "White light falls normally on a diffraction grating. Which describes the first-order spectrum?",
    ["violet is diffracted through the largest angle", "violet is nearest the central maximum and red is furthest", "all colours appear at the same angle", "red is nearest the central maximum"], "B",
    ["violet has the shortest wavelength, so the smallest angle", None, "sin θ depends on wavelength", "red has the longest wavelength"],
    r"\(\sin\theta = n\lambda/d\): shorter wavelengths are diffracted less, so violet is nearest the centre.", diff=1)

th2 = math.degrees(math.asin(2 * math.sin(math.radians(12))))
num("P33-506", S, r"A grating gives a first-order maximum at \(12.0^\circ\). At what angle is the second-order maximum?",
    [6.0, 24.6, 38.6, 56.3], th2, 3, r"^\circ",
    ["halved the angle", None, "found the third order", "used 4 sin θ instead of 2 sin θ"],
    r"\(\sin\theta_2 = 2\sin\theta_1 = 2\sin 12.0^\circ = 0.416\), so \(\theta_2 = 24.6^\circ\). (Simply doubling the angle gives 24.0°, which is close but not exact: it is sin θ that doubles.)", diff=2,
    wrongvals={0: 6.0, 2: math.degrees(math.asin(3 * math.sin(math.radians(12)))), 3: math.degrees(math.asin(4 * math.sin(math.radians(12))))})

txt("P33-507", S, "Which is a use of diffraction gratings?",
    ["measuring the speed of light directly", "measuring the wavelengths of spectral lines", "polarising light", "focusing light like a lens"], "B",
    ["a grating gives angles, which give wavelength", None, "a grating doesn't polarise", "a grating spreads light rather than focusing it"],
    "Gratings give sharp, widely spaced maxima, so they are used in spectroscopy to measure wavelengths and identify elements.", kind="recall", diff=1)

txt("P33-508", S, "Monochromatic light passes through a single slit. Which describes the pattern on a screen?",
    ["equally spaced fringes of equal width and brightness", "a bright central fringe twice as wide as the others", "a dark central fringe with bright fringes either side", "a single bright spot the same width as the slit"], "B",
    ["that describes a double-slit pattern", None, "the centre is the brightest point", "light spreads out by diffraction"],
    "A single slit gives a wide, bright central maximum (twice the width of the others) with much dimmer side maxima.", diff=2)

d9 = 600e-9 / math.sin(math.radians(30))
num("P33-509", S, r"Light of wavelength \(600\text{ nm}\) falls normally on a grating, giving a first-order maximum at \(30^\circ\). How many lines per millimetre does the grating have?",
    [417, 833, 1667, 8.33e5], 1e-3 / d9, 3, r"\text{ mm}^{-1}",
    ["used the second order", None, "took sin θ as 1", "gave lines per metre"],
    r"\(d = \lambda/\sin\theta = 600 \times 10^{-9}/0.5 = 1.2 \times 10^{-6}\text{ m}\). Lines per mm \(= 10^{-3}/1.2 \times 10^{-6} = 833\).", diff=2,
    wrongvals={0: 1e-3 / (2 * d9), 2: 1e-3 / (d9 / 2), 3: 1 / d9})
PQ[-1]["why"][2] = "took sin θ as 1, so d = λ"
assert abs(1e-3 / 600e-9 - 1667) < 1

txt("P33-510", S, "Monochromatic light falls normally on a grating, and several orders are seen. The light is replaced by light of a longer wavelength. Which is correct?",
    ["The maxima move closer to the centre and more orders are seen.", "The maxima move further from the centre and fewer orders may be seen.", "The maxima do not move.", "The maxima move further from the centre and more orders are seen."], "B",
    ["longer wavelength gives larger angles", None, "sin θ ∝ λ", "the highest order is limited by d/λ, which falls"],
    r"\(\sin\theta = n\lambda/d\): longer \(\lambda\) gives larger angles, and the highest order \(n < d/\lambda\) may fall.", diff=2)

txt("P33-511", S, "Why can you hear someone talking around the edge of an open doorway when you can't see them?",
    ["The speed of sound is much smaller than the speed of light.", "Sound has a wavelength closer to the width of the doorway than light has.", "Sound waves can be diffracted by the doorway but light waves can't.", "Sound is reflected by the walls but light is absorbed."], "B",
    ["speed doesn't decide diffraction", None, "light does diffract, just very little here", "the walls reflect light too; the difference here is diffraction"],
    "Diffraction is significant when the gap is comparable to the wavelength. Sound wavelengths (around a metre) match a doorway; light's (about 500 nm) do not.", diff=1)

txt("P33-512", S, "White light, with wavelengths from 400 nm to 700 nm, falls normally on a grating. Which statement is correct?",
    ["The first- and second-order spectra overlap.", "The second- and third-order spectra overlap.", "No spectra overlap.", "Only the zero order contains all colours, so overlap is impossible."], "B",
    ["first order ends at sin θ ∝ 700, second starts at 800: no overlap", None, "second-order red (2 × 700 = 1400) is beyond third-order violet (3 × 400 = 1200)", "higher orders can overlap"],
    r"Compare \(n\lambda\): second-order red \(= 2 \times 700 = 1400\text{ nm}\), third-order violet \(= 3 \times 400 = 1200\text{ nm}\). Since \(1200 < 1400\), the third-order spectrum starts before the second has ended. First order (up to 700) and second (from 800) don't overlap.", diff=3)
assert 2 * 700 > 3 * 400 and 1 * 700 < 2 * 400

# ================================================================== 3.3.2.3 Refraction at a plane surface
S = "3.3.2.3"
num("P33-601", S, r"Light travels at \(2.0 \times 10^8\text{ m s}^{-1}\) in a glass. What is the refractive index of the glass?",
    [0.67, 1.5, 2.0, 6.0e16], c0 / 2.0e8, 2, "",
    ["inverted the ratio", None, "took n as the speed in units of 10⁸", "multiplied the speeds"],
    r"\(n = c/c_s = 3.00 \times 10^8 / 2.0 \times 10^8 = 1.5\).", diff=1,
    wrongvals={0: 2.0e8 / c0, 3: c0 * 2.0e8})

r2 = math.degrees(math.asin(math.sin(math.radians(40)) / 1.50))
num("P33-602", S, r"Light passes from air into glass of refractive index \(1.50\). The angle of incidence is \(40^\circ\). What is the angle of refraction?",
    [25.4, 26.7, 64.6, 74.6], r2, 3, r"^\circ",
    [None, "divided the angle by n", "measured from the surface instead of the normal", "multiplied sin i by n"],
    r"\(\sin r = \sin 40^\circ / 1.50 = 0.429\), so \(r = 25.4^\circ\).", diff=1,
    wrongvals={1: 40 / 1.5, 2: 90 - r2, 3: math.degrees(math.asin(1.5 * math.sin(math.radians(40))))})

thc = math.degrees(math.asin(1 / 1.52))
num("P33-603", S, r"What is the critical angle for light travelling from glass of refractive index \(1.52\) into air?",
    [0.658, 41.1, 48.9, 56.7], thc, 3, r"^\circ",
    ["forgot to take the inverse sine", None, "used cos⁻¹", "calculated tan⁻¹(1.52)"],
    r"\(\sin\theta_c = 1/1.52 = 0.658\), so \(\theta_c = 41.1^\circ\).", diff=1,
    wrongvals={0: 1 / 1.52, 2: math.degrees(math.acos(1 / 1.52)), 3: math.degrees(math.atan(1.52))})

thc4 = math.degrees(math.asin(1.46 / 1.48))
num("P33-604", S, r"An optical fibre has a core of refractive index \(1.48\) and cladding of refractive index \(1.46\). What is the critical angle at the core–cladding boundary?",
    [9.43, 42.5, 43.2, 80.6], thc4, 3, r"^\circ",
    ["gave 90° minus the critical angle", "used air instead of the cladding", "used cladding to air", None],
    r"\(\sin\theta_c = n_2/n_1 = 1.46/1.48 = 0.986\), so \(\theta_c = 80.6^\circ\).", diff=2,
    wrongvals={0: 90 - thc4, 1: math.degrees(math.asin(1 / 1.48)), 2: math.degrees(math.asin(1 / 1.46))})

rr = math.degrees(math.asin(1.50 * math.sin(math.radians(50)) / 1.33))
crit = math.degrees(math.asin(1.33 / 1.50))
assert 50 < crit
rd = D.refraction("glass, n = 1.50", "water, n = 1.33", 50, None, desc="Ray in glass (n = 1.50) meeting a boundary with water (n = 1.33) at 50° to the normal")
txt("P33-605", S, r"A ray of light in glass (refractive index \(1.50\)) meets a boundary with water (refractive index \(1.33\)) at an angle of incidence of \(50^\circ\).<br>" + rd + "<br>What happens to the ray?",
    [r"It refracts into the water at \(42.8^\circ\) to the normal.", r"It refracts into the water at \(59.8^\circ\) to the normal.", "It passes straight through without bending.", "It is totally internally reflected."], "B",
    ["bent the wrong way: going into a lower index it bends away from the normal", None, "the refractive indices differ, so it bends", f"the critical angle is {crit:.1f}°, which is more than 50°"],
    r"Critical angle \(= \sin^{-1}(1.33/1.50) = 62.5^\circ\), so it refracts. \(\sin r = 1.50\sin 50^\circ/1.33 = 0.864\), \(r = 59.8^\circ\).", diff=2)
assert abs(rr - 59.8) < 0.05 and abs(math.degrees(math.asin(1.33 * math.sin(math.radians(50)) / 1.5)) - 42.8) < 0.05

txt("P33-606", S, "Which conditions are needed for total internal reflection?",
    ["Light travels from a lower to a higher refractive index, at an angle of incidence greater than the critical angle.", "Light travels from a higher to a lower refractive index, at an angle of incidence greater than the critical angle.", "Light travels from a higher to a lower refractive index, at an angle of incidence less than the critical angle.", "The angle of incidence equals 90°."], "B",
    ["it must go from higher to lower index", None, "below the critical angle it refracts out", "at 90° the light doesn't reach the boundary in the usual sense"],
    "Total internal reflection needs light going towards a lower refractive index and an angle of incidence greater than the critical angle.", kind="recall", diff=1)

txt("P33-607", S, "What causes material dispersion in an optical fibre, and how can it be reduced?",
    ["Rays take different paths; use a narrower core.", "Different wavelengths travel at different speeds; use monochromatic light.", "Light is absorbed by the glass; use repeaters.", "Rays leak into the cladding; use cladding of higher refractive index."], "B",
    ["that is modal dispersion", None, "that is absorption, which reduces amplitude rather than broadening pulses", "cladding must have a lower index"],
    "The refractive index depends on wavelength, so different wavelengths travel at different speeds and a pulse spreads out. A monochromatic source reduces this.", diff=2)

txt("P33-608", S, "What causes modal dispersion in an optical fibre, and how can it be reduced?",
    ["Different wavelengths travel at different speeds; use monochromatic light.", "Rays entering at different angles take paths of different lengths; use a very narrow core.", "The cladding absorbs light; use a thicker cladding.", "Light is polarised by the fibre; use unpolarised light."], "B",
    ["that is material dispersion", None, "absorption doesn't broaden pulses", "polarisation is not the cause"],
    "Rays at different angles travel different distances, so they arrive at different times and the pulse broadens. A very narrow (monomode) core allows essentially one path.", diff=2)

t9 = 2000 * 1.5 / c0
num("P33-609", S, r"How long does light take to travel along \(2.0\text{ km}\) of optical fibre whose core has refractive index \(1.5\)? (Assume the light travels along the axis.)",
    [4.4e-6, 6.7e-6, 1.0e-5, 1.0e-2], t9, 2, U["s"],
    ["multiplied the speed by n", "used the speed of light in a vacuum", None, "used 2.0 m instead of 2.0 km"],
    r"Speed in the core \(= c/n = 2.0 \times 10^8\text{ m s}^{-1}\). \(t = 2000/2.0 \times 10^8 = 1.0 \times 10^{-5}\text{ s}\).", diff=2,
    wrongvals={0: 2000 / (1.5 * c0), 1: 2000 / c0})
PQ[-1]["why"][3] = "power-of-ten slip in the time (used km and ms wrongly)"

txt("P33-610", S, "What is the main effect of absorption in an optical fibre?",
    ["The pulses become broader.", "The amplitude of the signal falls.", "The frequency of the signal falls.", "Rays leave through the cladding."], "B",
    ["broadening is caused by dispersion", None, "frequency doesn't change", "that is loss from poor cladding, not absorption"],
    "Absorption transfers some of the signal's energy to the glass, so the amplitude falls along the fibre; repeaters or amplifiers are needed over long distances.", kind="recall", diff=1)

gb = D.glass_block(45, desc="Ray inside a glass block meeting the top surface (glass to air) at 45° to the normal")
txt("P33-611", S, r"A ray inside a glass block (refractive index \(1.50\)) meets the top surface at an angle of incidence of \(45^\circ\).<br>" + gb + "<br>What happens at the surface?",
    [r"It refracts into the air at \(28^\circ\) to the normal.", r"It refracts into the air at \(68^\circ\) to the normal.", "It travels along the surface.", "It is totally internally reflected."], "D",
    ["that calculation assumes light going from air into glass", "multiplied the angle by 1.5 instead of using sines", "that happens only at exactly the critical angle", None],
    r"Critical angle \(= \sin^{-1}(1/1.50) = 41.8^\circ\). \(45^\circ > 41.8^\circ\), so the ray is totally internally reflected.", diff=2)
assert 1.5 * math.sin(math.radians(45)) > 1

thc12 = math.degrees(math.asin(1.40 / 1.50)); r_in = 90 - thc12
acc = math.degrees(math.asin(1.50 * math.sin(math.radians(r_in))))
num("P33-612", S, r"A step-index fibre has a core of refractive index \(1.50\) and cladding of \(1.40\). A ray enters the flat end of the core from air. What is the largest angle of incidence at the end face for which the ray is totally internally reflected at the core–cladding boundary?",
    [21.0, 32.6, 69.0, 90.0], acc, 3, r"^\circ",
    ["this is the angle of refraction inside the core, not the angle in air", None, "this is the critical angle at the core–cladding boundary", "assumed every ray is trapped"],
    r"Critical angle \(= \sin^{-1}(1.40/1.50) = 69.0^\circ\). Inside the core the ray meets the end at \(90^\circ - 69.0^\circ = 21.0^\circ\). At the end face \(\sin i = 1.50\sin 21.0^\circ = 0.539\), so \(i = 32.6^\circ\).", diff=3,
    wrongvals={0: r_in, 2: thc12, 3: 90})
