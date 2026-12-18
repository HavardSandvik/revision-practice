# 3.2 Particles and radiation. Loaded by physics_questions.py (shares num, txt, fmt, graph, U, PQ).
import diagrams as D
from fractions import Fraction as Fr

e_ = 1.60e-19; h_ = 6.63e-34; c_ = 3.00e8
me = 9.11e-31; mp = 1.673e-27; mn = 1.675e-27
MeV = 1.60e-13
hc = h_ * c_
EV = r"\text{ eV}"; MEV = r"\text{ MeV}"; HZ = r"\text{ Hz}"; CKG = r"\text{ C kg}^{-1}"
# rest energies from the data booklet, MeV
RE = {"e": 0.510999, "mu": 105.659, "pi+-": 139.576, "pi0": 134.972, "K+-": 493.821, "K0": 497.762, "p": 938.257, "n": 939.551}

# particle properties: LaTeX, charge Q, baryon number B, electron lepton number Le, muon lepton number Lm, strangeness S
P = {
    "e-": (r"e^-", -1, 0, 1, 0, 0), "e+": (r"e^+", 1, 0, -1, 0, 0),
    "ve": (r"\nu_e", 0, 0, 1, 0, 0), "vebar": (r"\bar{\nu}_e", 0, 0, -1, 0, 0),
    "mu-": (r"\mu^-", -1, 0, 0, 1, 0), "mu+": (r"\mu^+", 1, 0, 0, -1, 0),
    "vm": (r"\nu_\mu", 0, 0, 0, 1, 0), "vmbar": (r"\bar{\nu}_\mu", 0, 0, 0, -1, 0),
    "p": (r"p", 1, 1, 0, 0, 0), "pbar": (r"\bar{p}", -1, -1, 0, 0, 0),
    "n": (r"n", 0, 1, 0, 0, 0), "nbar": (r"\bar{n}", 0, -1, 0, 0, 0),
    "pi+": (r"\pi^+", 1, 0, 0, 0, 0), "pi-": (r"\pi^-", -1, 0, 0, 0, 0), "pi0": (r"\pi^0", 0, 0, 0, 0, 0),
    "K+": (r"K^+", 1, 0, 0, 0, 1), "K-": (r"K^-", -1, 0, 0, 0, -1), "K0": (r"K^0", 0, 0, 0, 0, 1), "K0bar": (r"\bar{K}^0", 0, 0, 0, 0, -1),
    "L0": (r"\Lambda^0", 0, 1, 0, 0, -1), "Sig-": (r"\Sigma^-", -1, 1, 0, 0, -1), "Sig+": (r"\Sigma^+", 1, 1, 0, 0, -1),
    "Xi0": (r"\Xi^0", 0, 1, 0, 0, -2), "Om-": (r"\Omega^-", -1, 1, 0, 0, -3), "gamma": (r"\gamma", 0, 0, 0, 0, 0),
}
QN = ["Q", "B", "Le", "Lm", "S"]

def tot(ps):
    return [sum(P[k][i + 1] for k in ps) for i in range(5)]

def cons(lhs, rhs):
    """Which quantum numbers are conserved: dict name -> bool."""
    a, b = tot(lhs), tot(rhs)
    return {QN[i]: a[i] == b[i] for i in range(5)}

def ok(lhs, rhs, strong=False):
    c = cons(lhs, rhs)
    return c["Q"] and c["B"] and c["Le"] and c["Lm"] and (c["S"] or not strong)

def rx(lhs, rhs):
    return r"\(" + " + ".join(P[k][0] for k in lhs) + r" \rightarrow " + " + ".join(P[k][0] for k in rhs) + r"\)"

# quarks: charge, baryon number, strangeness (antiquarks: name + "bar")
QK = {"u": (Fr(2, 3), Fr(1, 3), 0), "d": (Fr(-1, 3), Fr(1, 3), 0), "s": (Fr(-1, 3), Fr(1, 3), -1)}
def qn(qs):
    out = [Fr(0), Fr(0), Fr(0)]
    for q in qs:
        sgn = -1 if q.endswith("bar") else 1
        for i in range(3):
            out[i] += sgn * QK[q[0]][i]
    return tuple(out)
def qx(qs):
    return r"\(" + r"\,".join(r"\bar{" + q[0] + "}" if q.endswith("bar") else q for q in qs) + r"\)"
COMP = {"p": "u u d", "n": "u d d", "pbar": "ubar ubar dbar", "nbar": "ubar dbar dbar", "pi+": "u dbar", "pi-": "d ubar",
        "K+": "u sbar", "K-": "s ubar", "K0": "d sbar", "K0bar": "s dbar", "L0": "u d s", "Sig-": "d d s", "Sig+": "u u s",
        "Xi0": "u s s", "Om-": "s s s"}
for k, cpos in COMP.items():   # the quark table and the particle table agree
    Qq, Bq, Sq = qn(cpos.split())
    assert (Qq, Bq, Sq) == (P[k][1], P[k][2], P[k][5]), k

def nuc(A, Z, sym):
    return rf"{{}}^{{{A}}}_{{{Z}}}\text{{{sym}}}"

def nucmass(Z, N, electrons=0):
    return Z * mp + N * mn + electrons * me

def inject(svg, labels, zero_mid=False):
    """Add text labels to a D.mini_graph SVG (default size): labels = [(x, y, text)] in its 0–1 units."""
    Y = (lambda y: 60 - 50 * y) if zero_mid else (lambda y: 110 - 100 * y)
    t = "".join(f'<text x="{26 + 184 * x:.1f}" y="{Y(y):.1f}" class="tk">{s}</text>' for x, y, s in labels)
    d = " Labels: " + ", ".join(f"'{s}' at ({x:g}, {y:g})" for x, y, s in labels) + "."
    return svg.replace("</desc>", d + "</desc>").replace("</svg>", t + "</svg>")

def graph_opts(svgs):
    """Make the last question's options the given SVG figures (AQA would print four sketch graphs)."""
    PQ[-1]["options"] = svgs
    PQ[-1]["graph_options"] = True

H_LEVELS = [("n = ∞", 0.0), ("n = 4", -0.85), ("n = 3", -1.51), ("n = 2", -3.40), ("n = 1", -13.6)]
HL = {n: e for n, e in [(99, 0.0), (4, -0.85), (3, -1.51), (2, -3.40), (1, -13.6)]}

# ================================================================== 3.2.1.1 Constituents of the atom
S = "3.2.1.1"
txt("P32-101", S, r"How many neutrons are there in a nucleus of \(" + nuc(235, 92, "U") + r"\)?",
    ["92", "143", "235", "327"], "B",
    ["this is the proton number", None, "this is the nucleon number", "added the proton number to the nucleon number"],
    r"Neutrons \(= A - Z = 235 - 92 = 143\).", kind="recall", diff=1, ordered=True)

m_alpha = nucmass(2, 2)
num("P32-102", S, r"What is the specific charge of an \(\alpha\) particle?",
    [m_alpha / (2 * e_), e_ / m_alpha, 2 * e_ / m_alpha, 2 * e_ / (2 * mp)], 2 * e_ / m_alpha, 3, CKG,
    ["calculated mass ÷ charge", "used a charge of e instead of 2e", None, "included only the mass of the two protons"],
    r"An \(\alpha\) particle has charge \(2e = 3.20 \times 10^{-19}\text{ C}\) and mass \(2m_p + 2m_n = 6.70 \times 10^{-27}\text{ kg}\). Specific charge \(= Q/m = 4.78 \times 10^{7}\text{ C kg}^{-1}\).", diff=1,
    wrongvals={0: m_alpha / (2 * e_), 1: e_ / m_alpha, 3: 2 * e_ / (2 * mp)})

m_O = nucmass(8, 8, 10)
num("P32-103", S, r"What is the magnitude of the specific charge of the ion \(" + nuc(16, 8, "O") + r"^{2-}\)?",
    [e_ / m_O, 2 * e_ / m_O, 2 * e_ / (8 * mp), 8 * e_ / m_O], 2 * e_ / m_O, 3, CKG,
    ["used a charge of e instead of 2e", None, "used only the mass of the eight protons", "used the charge of the nucleus (8e)"],
    r"The ion has 8 protons, 8 neutrons and 10 electrons. Mass \(= 8m_p + 8m_n + 10m_e = 2.68 \times 10^{-26}\text{ kg}\); charge \(= 2e = 3.20 \times 10^{-19}\text{ C}\). Specific charge \(= 3.20 \times 10^{-19} / 2.68 \times 10^{-26} = 1.19 \times 10^{7}\text{ C kg}^{-1}\).", diff=2,
    wrongvals={0: e_ / m_O, 2: 2 * e_ / (8 * mp), 3: 8 * e_ / m_O})

# which has the greatest specific charge (magnitude)?
sc = {"H-": e_ / nucmass(1, 0, 2), "He2+": 2 * e_ / nucmass(2, 2), "Li+": e_ / nucmass(3, 4, 2), "H3": e_ / nucmass(1, 2)}
assert max(sc, key=sc.get) == "H-" and sc["H-"] > 1.9 * sc["He2+"]
txt("P32-104", S, "Which of these has the specific charge of greatest magnitude?",
    [r"a \({}^{1}_{1}\text{H}^-\) ion", r"a \({}^{3}_{1}\text{H}\) nucleus", r"a \({}^{4}_{2}\text{He}^{2+}\) ion", r"a \({}^{7}_{3}\text{Li}^{+}\) ion"], "A",
    [None, "charge e but three nucleons, so a third of the proton's value", "charge 2e but four nucleons: half the proton's value", "charge e and seven nucleons"],
    r"Specific charge \(\approx\) charge ÷ (number of nucleons × \(1.67 \times 10^{-27}\text{ kg}\)), as electrons add little mass. \({}^{1}_{1}\text{H}^-\): \(e\) per nucleon, about \(9.6 \times 10^7\text{ C kg}^{-1}\). \(\text{He}^{2+}\): \(2e/4\) nucleons, about \(4.8 \times 10^7\). \({}^{3}\text{H}\): \(e/3\), about \(3.2 \times 10^7\). \(\text{Li}^+\): \(e/7\), about \(1.4 \times 10^7\). The sign of the charge does not affect the magnitude.", diff=3)

txt("P32-105", S, "A nucleus of element X contains 26 protons and 30 neutrons. How is this nucleus written?",
    [r"\(" + nuc(56, 26, "X") + r"\)", r"\(" + nuc(30, 26, "X") + r"\)", r"\(" + nuc(26, 56, "X") + r"\)", r"\(" + nuc(56, 30, "X") + r"\)"], "A",
    [None, "wrote the neutron number on top instead of the nucleon number", "swapped the nucleon and proton numbers", "wrote the neutron number at the bottom instead of the proton number"],
    r"The nucleon number \(A = 26 + 30 = 56\) goes on top and the proton number \(Z = 26\) at the bottom: \(" + nuc(56, 26, "X") + r"\).", kind="recall", diff=1)

# copper-63 ion: how many electrons removed?
m_Cu = nucmass(29, 34)
scCu = 3.03e6
nrem = scCu * m_Cu / e_
assert abs(nrem - 2) < 0.02
txt("P32-106", S, r"A positive ion of \(" + nuc(63, 29, "Cu") + r"\) has a specific charge of \(3.03 \times 10^{6}\text{ C kg}^{-1}\). The mass of the electrons can be ignored. How many electrons have been removed from the atom?",
    ["1", "2", "3", "4"], "B",
    ["this would give about half the specific charge", None, "this would give 4.5 × 10⁶ C kg⁻¹", "this would give about twice the specific charge"],
    r"Mass of the ion \(\approx 29m_p + 34m_n = 1.05 \times 10^{-25}\text{ kg}\). Charge \(= 3.03 \times 10^6 \times 1.05 \times 10^{-25} = 3.2 \times 10^{-19}\text{ C} = 2e\), so 2 electrons were removed.", diff=2, ordered=True)

txt("P32-107", S, r"Carbon-14 is used to date objects made from wood. Which statement explains why the proportion of carbon-14 in the carbon of a wooden object tells us its age?",
    ["After the tree dies, its carbon-14 decays and is not replaced.",
     "After the tree dies, carbon-14 builds up in the wood.",
     "Carbon-14 has more protons, so it reacts and leaves the wood.",
     "After the tree dies, its carbon-12 slowly decays to carbon-14."], "A",
    [None, "carbon-14 is taken in while the tree is alive; after death it is not replaced", "isotopes of an element have the same number of protons and the same chemistry", "carbon-12 is stable"],
    r"Isotopes have the same proton number but different neutron numbers. While alive, a tree takes in carbon with the same \({}^{14}\text{C}:{}^{12}\text{C}\) ratio as the air. After death, \({}^{14}\text{C}\) decays and is not replaced, so a smaller ratio means an older object.", diff=2)

# nucleus with A = 14 and specific charge 4.1e7: proton number?
scs = {Z: Z * e_ / nucmass(Z, 14 - Z) for Z in (5, 6, 7, 8)}
assert min(scs, key=lambda Z: abs(scs[Z] - 4.1e7)) == 6 and abs(scs[6] - 4.1e7) < 0.01 * 4.1e7
txt("P32-108", S, r"A nucleus with nucleon number 14 has a specific charge of \(4.1 \times 10^{7}\text{ C kg}^{-1}\). What is its proton number?",
    ["6", "7", "8", "14"], "A",
    [None, "7 protons would give about 4.8 × 10⁷ C kg⁻¹", "8 protons would give about 5.5 × 10⁷ C kg⁻¹", "this is the nucleon number"],
    r"Mass \(\approx 14 \times 1.67 \times 10^{-27} = 2.34 \times 10^{-26}\text{ kg}\). Charge \(= 4.1 \times 10^7 \times 2.34 \times 10^{-26} = 9.6 \times 10^{-19}\text{ C} = 6e\). So \(Z = 6\) (carbon-14).", diff=2, ordered=True)

txt("P32-109", S, r"Which row gives the numbers of protons, neutrons and electrons in the ion \(" + nuc(19, 9, "F") + r"^-\)?",
    ["9, 10, 8", "9, 10, 10", "9, 19, 10", "10, 9, 10"], "B",
    ["a negative ion has gained an electron, not lost one", None, "19 is the nucleon number, not the neutron number", "swapped the proton and neutron numbers"],
    r"Protons \(= 9\). Neutrons \(= 19 - 9 = 10\). The neutral atom has 9 electrons; the \(-\) ion has gained one, so 10.", kind="recall", diff=1, ordered=True)

ratio_ea = (e_ / me) / (2 * e_ / m_alpha)
num("P32-110", S, r"What is the ratio \(\dfrac{\text{specific charge of an electron}}{\text{specific charge of an }\alpha\text{ particle}}\)?",
    [1 / ratio_ea, 2 * mp / (2 * me), ratio_ea, 2 * ratio_ea], ratio_ea, 3, "",
    ["inverted the ratio", "included only the mass of the two protons in the α particle", None, "gave the α particle a charge of e instead of 2e"],
    r"\(\dfrac{e/m_e}{2e/m_\alpha} = \dfrac{m_\alpha}{2m_e} = \dfrac{6.70 \times 10^{-27}}{2 \times 9.11 \times 10^{-31}} = 3.68 \times 10^{3}\).", diff=2,
    wrongvals={0: 1 / ratio_ea, 1: 2 * mp / (2 * me), 3: m_alpha / me})

txt("P32-111", S, "Two different isotopes of the same element are fully ionised. Which quantity is the same for both nuclei?",
    ["charge", "mass", "specific charge", "nucleon number"], "A",
    [None, "they have different numbers of neutrons, so different masses", "same charge but different masses, so different specific charges", "the neutron numbers differ, so the nucleon numbers differ"],
    "Isotopes have the same proton number, so the same nuclear charge, but different neutron numbers. The masses, nucleon numbers and specific charges differ.", diff=2)

num("P32-112", S, r"Natural lithium contains \(92.5\%\) lithium-7 (\(" + nuc(7, 3, "Li") + r"\)) and \(7.5\%\) lithium-6 (\(" + nuc(6, 3, "Li") + r"\)) by number of atoms. What is the mean number of neutrons per nucleus?",
    [0.075 * 4 + 0.925 * 3, 3.5, 0.925 * 4 + 0.075 * 3, 0.925 * 7 + 0.075 * 6], 0.925 * 4 + 0.075 * 3, 3, "",
    ["swapped the percentages", "took a simple average of 3 and 4", None, "calculated the mean nucleon number instead"],
    r"Lithium-7 has \(7 - 3 = 4\) neutrons and lithium-6 has 3. Mean \(= 0.925 \times 4 + 0.075 \times 3 = 3.93\).", diff=1,
    wrongvals={0: 0.075 * 4 + 0.925 * 3, 1: 3.5, 3: 0.925 * 7 + 0.075 * 6})

txt("P32-113", S, "Which particle has the greatest specific charge?",
    ["electron", "proton", "neutron", r"\(\alpha\) particle"], "A",
    [None, "same size of charge as the electron but about 1800 times the mass", "it has no charge, so its specific charge is zero", "twice the proton's charge but four times its mass"],
    r"The electron has charge \(e\) and the smallest mass: \(1.76 \times 10^{11}\text{ C kg}^{-1}\), against \(9.58 \times 10^{7}\text{ C kg}^{-1}\) for the proton.", kind="recall", diff=1)

r_Li = nucmass(3, 4) / nucmass(3, 3)
num("P32-114", S, r"What is the ratio \(\dfrac{\text{specific charge of a }" + nuc(6, 3, "Li") + r"\text{ nucleus}}{\text{specific charge of a }" + nuc(7, 3, "Li") + r"\text{ nucleus}}\)?",
    [1 / r_Li, 1.00, r_Li, 4 / 3], r_Li, 3, "",
    ["inverted the ratio", "assumed the same charge means the same specific charge", None, "took the ratio of the neutron numbers"],
    r"Both have charge \(3e\), so the ratio is the inverse ratio of their masses: \(\dfrac{3m_p + 4m_n}{3m_p + 3m_n} = 1.17\) (close to \(7/6\)).", diff=2,
    wrongvals={0: 1 / r_Li, 1: 1.0, 3: 4 / 3})

num("P32-115", S, r"What is the charge of a nucleus of \(" + nuc(226, 88, "Ra") + r"\)?",
    [88 * e_, 138 * e_, 226 * e_, 88 / e_], 88 * e_, 3, r"\text{ C}",
    [None, "used the number of neutrons", "used the nucleon number", "divided by e instead of multiplying"],
    r"The nucleus has 88 protons: \(Q = 88 \times 1.60 \times 10^{-19} = 1.41 \times 10^{-17}\text{ C}\).", diff=1,
    wrongvals={1: 138 * e_, 2: 226 * e_, 3: 88 / e_})

# ratio of specific charges when Z doubles and A triples
txt("P32-116", S, r"Nucleus Y has twice the proton number and three times the nucleon number of nucleus X. Take the mass of each nucleus to be proportional to its nucleon number. What is \(\dfrac{\text{specific charge of Y}}{\text{specific charge of X}}\)?",
    [r"\(\dfrac{2}{3}\)", r"\(\dfrac{3}{2}\)", r"\(2\)", r"\(6\)"], "A",
    [None, "inverted the ratio", "ignored the change in mass", "multiplied the two factors instead of dividing"],
    r"Specific charge \(= Q/m\). \(Q\) is doubled and \(m\) is tripled, so the ratio is \(2/3\).", diff=2, ordered=True)

# ================================================================== 3.2.1.2 Stable and unstable nuclei
S = "3.2.1.2"
txt("P32-201", S, "Up to about what separation is the strong nuclear force between two nucleons attractive?",
    [r"\(3 \times 10^{-16}\text{ m}\)", r"\(3 \times 10^{-15}\text{ m}\)", r"\(3 \times 10^{-12}\text{ m}\)", r"\(3 \times 10^{-10}\text{ m}\)"], "B",
    ["0.3 fm: below 0.5 fm the force is repulsive", None, "1000 times too large: about the size of an atom's inner electron orbits", "about the size of an atom, far beyond the nucleus"],
    r"The strong force is attractive from about \(0.5\text{ fm}\) to about \(3\text{ fm} = 3 \times 10^{-15}\text{ m}\), and repulsive below about \(0.5\text{ fm}\).", kind="recall", diff=1, ordered=True)

txt("P32-202", S, r"A nucleus of \(" + nuc(238, 92, "U") + r"\) emits an \(\alpha\) particle. Which row gives the nucleon number and proton number of the nucleus formed?",
    ["234, 90", "234, 92", "236, 90", "238, 90"], "A",
    [None, "forgot that the two protons leave with the α particle", "took away only the two protons from the nucleon number", "took away only the protons and left the nucleon number unchanged"],
    r"An \(\alpha\) particle is \({}^{4}_{2}\text{He}\): \(A\) falls by 4 and \(Z\) by 2, giving \({}^{234}_{90}\text{Th}\).", kind="recall", diff=1, ordered=True)

txt("P32-203", S, r"A nucleus of \(" + nuc(14, 6, "C") + r"\) decays by \(\beta^-\) emission. Which nucleus is formed?",
    [r"\(" + nuc(14, 7, "N") + r"\)", r"\(" + nuc(14, 5, "B") + r"\)", r"\(" + nuc(13, 6, "C") + r"\)", r"\(" + nuc(10, 4, "Be") + r"\)"], "A",
    [None, "took β⁻ emission as lowering the proton number", "took β⁻ emission as losing a neutron", "this is the result of α emission"],
    r"In \(\beta^-\) decay a neutron becomes a proton: \(Z\) rises by 1 and \(A\) is unchanged. \({}^{14}_{6}\text{C} \rightarrow {}^{14}_{7}\text{N} + {}^{\;\,0}_{-1}\beta + \bar{\nu}_e\).", kind="recall", diff=1)

txt("P32-204", S, r"Why was the existence of the neutrino first proposed?",
    [r"\(\beta\) particles from one type of nucleus are emitted with a continuous range of kinetic energies, so another particle must carry away the rest of the energy.",
     r"\(\beta\) particles from one type of nucleus all have the same kinetic energy, which is less than the energy released.",
     r"Charge would not be conserved in \(\beta\) decay without a neutral particle.",
     r"Baryon number would not be conserved in \(\beta\) decay without another particle."], "A",
    [None, "if they all had the same energy there would be no need for another particle to share it", "charge is already conserved by the nucleus and the β particle; the neutrino is neutral", "the neutrino is a lepton, so has baryon number 0"],
    r"The energy released in each \(\beta\) decay of a given nuclide is fixed, but the \(\beta\) particles have a spread of kinetic energies up to a maximum. Energy is conserved only if another, undetected particle carries the rest: the (anti)neutrino.", diff=2)

# strong force against separation, repulsion positive; x = r / 4 fm
_sf = [(0.30, 0.95), (0.35, 0.7), (0.4, 0.42), (0.45, 0.2), (0.5, 0), (0.6, -0.35), (0.75, -0.65), (1.0, -0.8), (1.25, -0.72), (1.5, -0.55), (2.0, -0.3), (2.5, -0.12), (3.0, -0.03), (3.5, 0), (4.0, 0)]
_sf = [(r / 4, F) for r, F in _sf]
_opts = [D.mini_graph([_sf], "r", "F"),
         D.mini_graph([[(x, -y) for x, y in _sf]], "r", "F"),
         D.mini_graph([[(x / 40, min(0.95, 0.02 / (x / 40) ** 2)) for x in range(2, 41)]], "r", "F"),
         D.mini_graph([[(0, 0), (1, -0.9)]], "r", "F")]
txt("P32-205", S, r"Which graph shows how the strong nuclear force \(F\) between two nucleons varies with their separation \(r\), from \(0\) to about \(4\text{ fm}\)? A repulsive force is positive.",
    ["Repulsive at very small separations, attractive at larger separations, and close to zero beyond about 3 fm.",
     "Attractive at very small separations, repulsive at larger separations.",
     "Repulsive at all separations, decreasing with distance.",
     "Attractive at all separations, increasing with distance."], "A",
    [None, "the signs are the wrong way round", "this is the shape of the electrostatic force between two protons", "the strong force has a very short range; it does not keep increasing"],
    r"The strong force is repulsive below about \(0.5\text{ fm}\), which stops nucleons getting closer; attractive from about \(0.5\text{ fm}\) to \(3\text{ fm}\), which holds the nucleus together; and negligible beyond about \(3\text{ fm}\).", kind="graph", diff=2, ordered=True)
graph_opts(_opts)

txt("P32-206", S, r"Which row describes the strong nuclear force between two nucleons at separations of \(0.3\text{ fm}\) and \(1.5\text{ fm}\)?",
    ["0.3 fm: attractive; 1.5 fm: attractive", "0.3 fm: attractive; 1.5 fm: repulsive", "0.3 fm: repulsive; 1.5 fm: attractive", "0.3 fm: repulsive; 1.5 fm: negligible"], "C",
    ["below about 0.5 fm the strong force is repulsive", "the directions are swapped", None, "the strong force is strongly attractive at 1.5 fm; it becomes negligible beyond about 3 fm"],
    r"Repulsive below about \(0.5\text{ fm}\); attractive from about \(0.5\) to \(3\text{ fm}\).", diff=2, ordered=True)

txt("P32-207", S, r"A nucleus of \(" + nuc(232, 90, "Th") + r"\) emits an \(\alpha\) particle. The nucleus formed then emits two \(\beta^-\) particles, one after the other. What is the final nucleus?",
    [r"\(" + nuc(228, 90, "Th") + r"\)", r"\(" + nuc(228, 86, "Rn") + r"\)", r"\(" + nuc(228, 88, "Ra") + r"\)", r"\(" + nuc(226, 90, "Th") + r"\)"], "A",
    [None, "took each β⁻ emission as lowering the proton number by 1", "left out the two β⁻ decays", "took each β⁻ emission as lowering the nucleon number by 1"],
    r"\(\alpha\): \(A\) \(232 \rightarrow 228\), \(Z\) \(90 \rightarrow 88\). Each \(\beta^-\) raises \(Z\) by 1 with \(A\) unchanged: \(Z = 90\). Final nucleus \({}^{228}_{90}\text{Th}\), an isotope of the original element.", diff=2)

nA = (238 - 206) // 4; nB = 82 - (92 - 2 * nA)
assert (nA, nB) == (8, 6)
txt("P32-208", S, r"A nucleus of \(" + nuc(238, 92, "U") + r"\) decays through a series of \(\alpha\) and \(\beta^-\) emissions to \(" + nuc(206, 82, "Pb") + r"\). How many \(\alpha\) and \(\beta^-\) particles are emitted?",
    [r"6 \(\alpha\), 8 \(\beta^-\)", r"8 \(\alpha\), 6 \(\beta^-\)", r"8 \(\alpha\), 10 \(\beta^-\)", r"8 \(\alpha\), 0 \(\beta^-\)"], "B",
    ["swapped the two numbers", None, "took the fall in proton number (10) as the number of β⁻ decays", "found the α decays but missed that they lower Z to 76, not 82"],
    r"Only \(\alpha\) emission changes \(A\): \((238 - 206)/4 = 8\) \(\alpha\). These lower \(Z\) by 16, to 76. Each \(\beta^-\) raises \(Z\) by 1, so \(82 - 76 = 6\) \(\beta^-\).", diff=3, ordered=True)

txt("P32-209", S, r"Which equation correctly represents the \(\beta^-\) decay of strontium-90?",
    [r"\(" + nuc(90, 38, "Sr") + r" \rightarrow " + nuc(90, 39, "Y") + r" + {}^{\;\,0}_{-1}\beta + \bar{\nu}_e\)",
     r"\(" + nuc(90, 38, "Sr") + r" \rightarrow " + nuc(90, 39, "Y") + r" + {}^{\;\,0}_{-1}\beta + \nu_e\)",
     r"\(" + nuc(90, 38, "Sr") + r" \rightarrow " + nuc(90, 37, "Rb") + r" + {}^{\;\,0}_{-1}\beta + \bar{\nu}_e\)",
     r"\(" + nuc(90, 38, "Sr") + r" \rightarrow " + nuc(90, 39, "Y") + r" + {}^{0}_{1}\beta + \nu_e\)"], "A",
    [None, "lepton number: the electron (+1) must be balanced by an antineutrino (−1)", "the proton number rises in β⁻ decay", "the charges on the two sides do not balance"],
    r"In \(\beta^-\) decay \(Z\) rises by 1 and an electron and an electron antineutrino are emitted. Charge: \(38 = 39 - 1\). Lepton number: \(0 = 1 + (-1)\).", diff=2)

txt("P32-210", S, r"What is an \(\alpha\) particle?",
    ["two protons and two neutrons", "a helium atom", "two protons and two electrons", "a fast-moving electron from the nucleus"], "A",
    [None, "a helium atom has two electrons as well; the α particle has none", "it has neutrons, not electrons", "this is a β⁻ particle"],
    r"An \(\alpha\) particle is a helium nucleus, \({}^{4}_{2}\text{He}\): two protons and two neutrons.", kind="recall", diff=1)

txt("P32-211", S, r"What happens inside the nucleus during \(\beta^-\) decay?",
    ["A neutron changes into a proton.", "A proton changes into a neutron.", "An electron in the nucleus is ejected.", "An orbital electron is captured by the nucleus."], "A",
    [None, "this happens in β⁺ decay", "there are no electrons in the nucleus; the electron is created in the decay", "this is electron capture"],
    r"\(n \rightarrow p + e^- + \bar{\nu}_e\). The electron and antineutrino are created in the decay and leave the nucleus.", kind="recall", diff=1)

txt("P32-212", S, "Which statement about the strong nuclear force in a stable nucleus is correct?",
    ["It overcomes the electrostatic repulsion between the protons.", "It acts between protons but not between neutrons.", "It attracts the electrons to the nucleus.", "It has an infinite range, like the electrostatic force."], "A",
    [None, "it acts between all nucleons: p–p, p–n and n–n", "electrons are held by the electrostatic force; the strong force acts only on hadrons", "its range is only about 3 fm"],
    "Protons repel each other electrostatically. The strong force between nucleons is attractive over about 0.5–3 fm and is strong enough to hold the nucleus together.", diff=2)

# beta energy spectrum: endpoint 1.20 MeV
Qb = 1.20
_spec = [(E / 10, round(((E / 10 + 0.04) ** 0.5) * (Qb - E / 10) ** 2 / 0.62, 2)) for E in range(0, 13)]
assert _spec[-1] == (1.2, 0.0)
bg = graph([_spec], "kinetic energy / MeV", "number of β⁻ particles", 1.4, 1.0, [0, 0.2, 0.4, 0.6, 0.8, 1.0, 1.2, 1.4], [])
Eb = 0.45
num("P32-213", S, r"The graph shows the distribution of kinetic energies of the \(\beta^-\) particles emitted by a radioactive isotope.<br>" + bg + r"<br>One \(\beta^-\) particle is emitted with a kinetic energy of \(0.45\text{ MeV}\). The recoil energy of the nucleus is negligible. What is the energy of the antineutrino emitted in the same decay?",
    [Eb * MeV, (Qb - Eb) * MeV, Qb * MeV, (Qb + Eb) * MeV], (Qb - Eb) * MeV, 2, U["J"],
    ["gave the kinetic energy of the β⁻ particle", None, "gave the total energy released (the maximum kinetic energy)", "added the two energies"],
    r"The maximum kinetic energy, where the curve meets the axis, is \(1.20\text{ MeV}\): the energy released in each decay. The antineutrino takes \(1.20 - 0.45 = 0.75\text{ MeV} = 0.75 \times 1.60 \times 10^{-13} = 1.2 \times 10^{-13}\text{ J}\).", kind="graph", diff=3,
    wrongvals={0: Eb * MeV, 2: Qb * MeV, 3: (Qb + Eb) * MeV})

txt("P32-214", S, r"A nucleus X decays by emitting an \(\alpha\) particle. The nucleus formed then decays by \(\beta^-\) emission to a nucleus with 84 protons and 126 neutrons. What was X?",
    [r"\(" + nuc(214, 85, "X") + r"\)", r"\(" + nuc(214, 87, "X") + r"\)", r"\(" + nuc(214, 86, "X") + r"\)", r"\(" + nuc(210, 83, "X") + r"\)"], "A",
    [None, "took β⁻ emission as lowering the proton number", "reversed the α decay but forgot the β⁻ decay", "reversed the β⁻ decay but forgot the α decay"],
    r"The final nucleus is \({}^{210}_{84}\). Before the \(\beta^-\) decay: \({}^{210}_{83}\). Before the \(\alpha\) decay: \(A = 214\), \(Z = 85\).", diff=3, ordered=False)

txt("P32-215", S, r"A nucleus of \(" + nuc(137, 55, "Cs") + r"\) decays by \(\beta^-\) emission. Which row gives the numbers of protons and neutrons in the nucleus formed?",
    ["54 protons, 83 neutrons", "55 protons, 81 neutrons", "56 protons, 81 neutrons", "56 protons, 82 neutrons"], "C",
    ["this would be β⁺ decay", "the neutron becomes a proton, so the proton number rises", None, "the nucleon number stays 137, so one neutron is lost"],
    r"A neutron becomes a proton: protons \(55 + 1 = 56\), neutrons \(82 - 1 = 81\). \(A = 137\) is unchanged.", diff=2, ordered=True)

# ================================================================== 3.2.1.3 Particles, antiparticles and photons
S = "3.2.1.3"
lam1 = 450e-9
num("P32-301", S, r"What is the energy of a photon of blue light of wavelength \(450\text{ nm}\)?",
    [h_ / (c_ * lam1), h_ * c_ * lam1, hc / 450, hc / lam1], hc / lam1, 3, U["J"],
    ["divided by c instead of multiplying", "multiplied by the wavelength instead of dividing", "left the wavelength in nanometres", None],
    r"\(E = \dfrac{hc}{\lambda} = \dfrac{6.63 \times 10^{-34} \times 3.00 \times 10^{8}}{450 \times 10^{-9}} = 4.42 \times 10^{-19}\text{ J}\).", diff=1,
    wrongvals={0: h_ / (c_ * lam1), 1: hc * lam1, 2: hc / 450})

txt("P32-302", S, "Which row compares a positron with an electron?",
    ["same mass, same charge", "same mass, opposite charge", "different mass, opposite charge", "same mass, no charge"], "B",
    ["then it would be an electron", None, "a particle and its antiparticle have the same mass", "the positron has charge +e"],
    r"A particle and its antiparticle have the same mass and rest energy (\(0.510999\text{ MeV}\) for both) and opposite charge.", kind="recall", diff=1, ordered=True)

E_pp = 2 * RE["p"]
num("P32-303", S, r"A photon produces a proton–antiproton pair. What is the minimum energy of the photon?",
    [RE["p"] / 2, RE["p"], E_pp, 4 * RE["p"]], E_pp, 4, MEV,
    ["halved the rest energy of one proton", "allowed for only one particle", None, "doubled twice"],
    r"The photon must supply the rest energy of both particles: \(2 \times 938.257 = 1877\text{ MeV}\).", diff=1,
    wrongvals={0: RE["p"] / 2, 1: RE["p"], 3: 4 * RE["p"]})

E_ee = 2 * RE["e"] * MeV
num("P32-304", S, "What is the minimum frequency of a photon that can produce an electron–positron pair?",
    [E_ee / (h_ * 1e6), E_ee / 2 / h_, E_ee / h_, 2 * RE["e"] * 1e6 / h_], E_ee / h_, 3, HZ,
    ["converted MeV to J with 1.60 × 10⁻¹⁹ J instead of 1.60 × 10⁻¹³ J", "allowed for only one particle", None, "used the energy in eV without converting to J"],
    r"\(E = 2 \times 0.510999\text{ MeV} = 1.022 \times 1.60 \times 10^{-13} = 1.635 \times 10^{-13}\text{ J}\). \(f = E/h = 2.47 \times 10^{20}\text{ Hz}\).", diff=2,
    wrongvals={0: 2 * RE["e"] * e_ / h_, 1: E_ee / 2 / h_, 3: 2 * RE["e"] * 1e6 / h_})

lam_e = hc / (RE["e"] * MeV)
num("P32-305", S, "An electron and a positron, both almost at rest, annihilate and produce two photons. What is the wavelength of each photon?",
    [hc / (2 * RE["e"] * MeV), lam_e, hc / (0.5 * RE["e"] * MeV), hc / (RE["e"] * e_ * 1e6 * 1e-6)], lam_e, 3, U["m"],
    ["gave all the energy to one photon", None, "split one rest energy between the two photons", "converted MeV to J with 1.60 × 10⁻¹⁹"],
    r"Each photon carries the rest energy of one particle: \(0.511\text{ MeV} = 8.18 \times 10^{-14}\text{ J}\). \(\lambda = hc/E = 1.989 \times 10^{-25}/8.18 \times 10^{-14} = 2.43 \times 10^{-12}\text{ m}\).", diff=2,
    wrongvals={0: hc / (2 * RE["e"] * MeV), 2: hc / (0.5 * RE["e"] * MeV), 3: hc / (RE["e"] * e_)})

Ek_p = 150.0
lam_pp = hc / ((RE["p"] + Ek_p) * MeV)
num("P32-306", S, r"A proton and an antiproton, each with kinetic energy \(150\text{ MeV}\), collide head-on and annihilate, producing two photons of equal energy. What is the wavelength of each photon?",
    [hc / (2 * (RE["p"] + Ek_p) * MeV), lam_pp, hc / ((RE["p"] + Ek_p / 2) * MeV), hc / (RE["p"] * MeV)], lam_pp, 3, U["m"],
    ["gave all the energy to one photon", None, "added the kinetic energy of only one particle", "left out the kinetic energy"],
    r"Total energy \(= 2 \times (938.257 + 150) = 2176.5\text{ MeV}\), shared equally: \(1088.3\text{ MeV} = 1.741 \times 10^{-10}\text{ J}\) each. \(\lambda = hc/E = 1.14 \times 10^{-15}\text{ m}\).", diff=3,
    wrongvals={0: hc / (2 * (RE["p"] + Ek_p) * MeV), 2: hc / ((RE["p"] + Ek_p / 2) * MeV), 3: hc / (RE["p"] * MeV)})

txt("P32-307", S, "In a PET scanner, a positron annihilates with an electron. Two gamma photons are produced, travelling in opposite directions. Why are two photons produced rather than one?",
    ["to conserve momentum", "to conserve charge", "to conserve lepton number", "because the electron and positron have opposite charges"], "A",
    [None, "photons have no charge; one photon would conserve charge equally well", "the electron and positron already have total lepton number 0", "opposite charges explain why they attract, not the number of photons"],
    "The electron and positron have almost zero total momentum. A single photon always carries momentum, so at least two photons moving in opposite directions are needed.", diff=2)

txt("P32-308", S, "Which row gives the charge and rest energy of an antiproton?",
    [r"\(+e\), \(938.257\text{ MeV}\)", r"\(-e\), \(938.257\text{ MeV}\)", r"\(-e\), \(-938.257\text{ MeV}\)", r"\(-e\), \(0.510999\text{ MeV}\)"], "B",
    ["this is the proton", None, "rest energy is never negative; an antiparticle has the same rest energy", "this is the rest energy of the electron"],
    "An antiparticle has the same rest energy as its particle and the opposite charge.", kind="recall", diff=1, ordered=True)

Ek_pair = 0.30
lam_pair = hc / ((2 * RE["e"] + 2 * Ek_pair) * MeV)
num("P32-309", S, r"A gamma photon produces an electron and a positron, each with kinetic energy \(0.30\text{ MeV}\). What was the wavelength of the photon?",
    [lam_pair, hc / ((2 * RE["e"] + Ek_pair) * MeV), hc / ((RE["e"] + 2 * Ek_pair) * MeV), hc / (2 * RE["e"] * MeV)], lam_pair, 3, U["m"],
    [None, "added the kinetic energy of only one particle", "included the rest energy of only one particle", "left out the kinetic energies"],
    r"\(E = 2 \times 0.511 + 2 \times 0.30 = 1.622\text{ MeV} = 2.595 \times 10^{-13}\text{ J}\). \(\lambda = hc/E = 7.66 \times 10^{-13}\text{ m}\).", diff=3,
    wrongvals={1: hc / ((2 * RE["e"] + Ek_pair) * MeV), 2: hc / ((RE["e"] + 2 * Ek_pair) * MeV), 3: hc / (2 * RE["e"] * MeV)})

lam310 = 4.0e-15
E310 = hc / lam310 / MeV
assert 2 * RE["pi+-"] < E310 < 2 * RE["K+-"] and abs(E310 - 310.8) < 0.5
txt("P32-310", S, r"A photon has a wavelength of \(4.0 \times 10^{-15}\text{ m}\). Which is the most massive particle–antiparticle pair it could produce?",
    [r"\(e^- e^+\)", r"\(\mu^- \mu^+\)", r"\(\pi^- \pi^+\)", r"\(K^- K^+\)"], "C",
    ["possible, but a more massive pair is also possible", "possible (211 MeV needed), but a more massive pair is also possible", None, "needs 988 MeV, more than the photon has"],
    r"\(E = hc/\lambda = 1.989 \times 10^{-25}/4.0 \times 10^{-15} = 4.97 \times 10^{-11}\text{ J} = 311\text{ MeV}\). A \(\pi^+\pi^-\) pair needs \(2 \times 139.576 = 279\text{ MeV}\); a kaon pair needs \(988\text{ MeV}\).", diff=3, ordered=True)

txt("P32-311", S, "What does the photon model of electromagnetic radiation state?",
    [r"Electromagnetic radiation is emitted and absorbed in packets, each of energy \(hf\).",
     r"Electromagnetic radiation is a continuous wave whose energy depends on its amplitude only.",
     r"Each photon has energy \(hf\), so a brighter beam of the same colour has photons of greater energy.",
     r"Photons are charged particles that travel at the speed of light."], "A",
    [None, "this is the wave model the photon model replaces", "brighter light of the same frequency has more photons, each with the same energy", "photons are uncharged"],
    r"Light is made of photons, each carrying energy \(E = hf = hc/\lambda\). Intensity depends on how many photons arrive per second.", kind="recall", diff=1)

num("P32-312", S, r"What is the ratio \(\dfrac{\text{energy of a photon of wavelength } 200\text{ nm}}{\text{energy of a photon of wavelength } 1000\text{ nm}}\)?",
    [0.04, 0.2, 5, 25], 1000 / 200, 2, "",
    ["squared the inverted ratio", "inverted the ratio: E is inversely proportional to λ", None, "squared the ratio"],
    r"\(E = hc/\lambda\), so \(E \propto 1/\lambda\): the ratio is \(1000/200 = 5\).", diff=1,
    wrongvals={0: (200 / 1000) ** 2, 1: 200 / 1000, 3: (1000 / 200) ** 2})

P_las, lam_las = 5.0e-3, 633e-9
Nph = P_las * lam_las / hc
num("P32-313", S, r"A laser emits light of wavelength \(633\text{ nm}\) with a power of \(5.0\text{ mW}\). How many photons does it emit per second?",
    [hc / lam_las / P_las, Nph, Nph * 1e3, Nph * 1e9], Nph, 3, r"\text{ s}^{-1}",
    ["divided the photon energy by the power", None, "used 5.0 W", "left the wavelength in nanometres"],
    r"Photon energy \(= hc/\lambda = 3.14 \times 10^{-19}\text{ J}\). Number per second \(= P/E = 5.0 \times 10^{-3}/3.14 \times 10^{-19} = 1.59 \times 10^{16}\text{ s}^{-1}\).", diff=2,
    wrongvals={0: hc / lam_las / P_las, 2: 5.0 * lam_las / hc, 3: P_las * 633 / hc})

f_mu = RE["mu"] * MeV / h_
num("P32-314", S, "A muon and an antimuon, both almost at rest, annihilate to produce the minimum number of photons. What is the frequency of each photon?",
    [RE["mu"] * MeV / 1e6 / h_, RE["e"] * MeV / h_, f_mu, 2 * f_mu], f_mu, 3, HZ,
    ["converted MeV to J with 1.60 × 10⁻¹⁹ J", "used the rest energy of the electron", None, "gave all the energy to a single photon"],
    r"Two photons are needed to conserve momentum. Each carries \(105.659\text{ MeV} = 1.69 \times 10^{-11}\text{ J}\). \(f = E/h = 2.55 \times 10^{22}\text{ Hz}\).", diff=2,
    wrongvals={0: RE["mu"] * e_ / h_, 1: RE["e"] * MeV / h_, 3: 2 * f_mu})

txt("P32-315", S, r"A particle X has charge \(+e\) and a rest energy of \(105.659\text{ MeV}\). What is the antiparticle of X?",
    [r"\(\mu^-\)", r"\(\mu^+\)", r"\(\pi^-\)", r"\(e^-\)"], "A",
    [None, "this is X itself", "the π meson has rest energy 139.576 MeV", "the electron has rest energy 0.510999 MeV"],
    r"\(105.659\text{ MeV}\) is the rest energy of the muon; with charge \(+e\), X is the antimuon \(\mu^+\). Its antiparticle is the muon \(\mu^-\).", diff=1)

# ================================================================== 3.2.1.4 Particle interactions
S = "3.2.1.4"
txt("P32-401", S, "What is the exchange particle of the electromagnetic interaction?",
    ["virtual photon", r"\(W^-\) boson", r"\(\pi\) meson", "neutrino"], "A",
    [None, "W bosons are exchanged in the weak interaction", "the pion is exchanged in the strong force between nucleons", "neutrinos are leptons, not exchange particles"],
    "Charged particles interact electromagnetically by exchanging virtual photons.", kind="recall", diff=1)

txt("P32-402", S, r"Which fundamental interaction is responsible for \(\beta\) decay?",
    ["weak", "strong", "electromagnetic", "gravitational"], "A",
    [None, "the strong interaction holds nucleons together but does not change quark type", "the electromagnetic interaction acts between charges but does not change a neutron into a proton", "gravity is far too weak to matter in the nucleus"],
    r"\(\beta\) decay changes one type of quark into another, which only the weak interaction can do. It is carried by \(W^\pm\) bosons.", kind="recall", diff=1)

fy403 = D.feynman(("p", "n"), (None, ("e+", "ve")), "X")
txt("P32-403", S, r"The diagram represents \(\beta^+\) decay. What is the exchange particle X?<br>" + fy403,
    [r"\(W^+\)", r"\(W^-\)", "virtual photon", r"\(\pi^+\)"], "A",
    [None, "the proton loses charge +e, so the exchange particle must carry +e", "β decay is a weak interaction, not electromagnetic", "pions are exchanged in the strong interaction"],
    r"\(p \rightarrow n + W^+\), then \(W^+ \rightarrow e^+ + \nu_e\). Charge is conserved at each vertex.", diff=2)

fy404 = D.feynman(("p", "X"), ("e-", "Y"), "W+")
txt("P32-404", S, r"The diagram represents electron capture. Which row identifies particles X and Y?<br>" + fy404,
    ["X: neutron, Y: electron neutrino", "X: neutron, Y: electron antineutrino", "X: neutron, Y: positron", "X: proton, Y: electron neutrino"], "A",
    [None, "lepton number: the electron (+1) must become a lepton with L = +1", "charge at the right vertex: e⁻ + W⁺ has charge 0", "the proton emits a W⁺, so it loses charge and becomes a neutron"],
    r"\(p + e^- \rightarrow n + \nu_e\). The proton emits a \(W^+\) and becomes a neutron; the \(W^+\) and the electron give an electron neutrino.", diff=2, ordered=True)

_fy = lambda l, r, x: D.feynman(l, r, x, w=250, h=180)
txt("P32-405", S, r"Which Feynman diagram represents \(\beta^-\) decay?",
    ["n → p with W⁻ producing e⁻ and electron antineutrino", "n → p with W⁺ producing e⁻ and electron antineutrino",
     "n → p with W⁻ producing e⁻ and electron neutrino", "p → n with W⁻ producing e⁻ and electron antineutrino"], "A",
    [None, "charge at the left vertex: n (0) → p (+1) needs a W⁻ to leave", "lepton number: the electron must be paired with an antineutrino", "in β⁻ decay a neutron becomes a proton"],
    r"\(n \rightarrow p + W^-\), \(W^- \rightarrow e^- + \bar{\nu}_e\). Charge: \(0 = +1 - 1\); lepton number at the right vertex: \(0 = 1 - 1\).", kind="graph", diff=2, ordered=True)
graph_opts([_fy(("n", "p"), (None, ("e-", "vebar")), "W-"), _fy(("n", "p"), (None, ("e-", "vebar")), "W+"),
            _fy(("n", "p"), (None, ("e-", "ve")), "W-"), _fy(("p", "n"), (None, ("e-", "vebar")), "W-")])

fy406 = D.feynman(("e-", "e-"), ("e-", "e-"), "X")
txt("P32-406", S, r"The diagram shows two electrons repelling each other. Which row identifies the interaction and the exchange particle X?<br>" + fy406,
    ["electromagnetic, virtual photon", r"electromagnetic, \(W^-\)", r"weak, \(W^-\)", r"strong, \(\pi\) meson"], "A",
    [None, "W bosons carry the weak interaction", "repulsion of like charges is electromagnetic", "electrons are leptons and do not feel the strong force"],
    "Like charges repel through the electromagnetic interaction, carried by virtual photons.", diff=1, ordered=True)

txt("P32-407", S, "Which row is correct?",
    ["interaction: electromagnetic; exchange particle: virtual photon; acts on: charged particles",
     "interaction: strong; exchange particle: W boson; acts on: hadrons only",
     "interaction: weak; exchange particle: virtual photon; acts on: leptons only",
     r"interaction: electromagnetic; exchange particle: \(\pi\) meson; acts on: charged particles"], "A",
    [None, "W bosons carry the weak interaction", "the weak interaction is carried by W bosons and acts on quarks as well as leptons", "the pion is exchanged in the strong force between nucleons"],
    r"Electromagnetic: virtual photons, between charged particles. Weak: \(W^\pm\), all particles. Strong: acts on hadrons only; the \(\pi\) meson is the exchange particle between nucleons.", diff=2, ordered=True)

txt("P32-408", S, r"Which statement about the \(W^-\) boson exchanged in \(\beta^-\) decay is correct?",
    ["It has a non-zero rest mass.", "It gives the weak interaction an infinite range.", "It is its own antiparticle.", "It changes a down quark into a strange quark."], "A",
    [None, "the weak interaction has a very short range; the infinite-range exchange particle is the photon", "its antiparticle is the W⁺", "in β⁻ decay a down quark becomes an up quark"],
    r"Unlike the photon, the \(W\) bosons have a large rest mass. In \(\beta^-\) decay, \(n \rightarrow p + W^-\).", diff=2)

txt("P32-409", S, "Which interactions does a neutrino NOT experience?",
    ["electromagnetic and strong", "weak only", "gravitational and weak", "weak and strong"], "A",
    [None, "the weak interaction is the only one (apart from gravity) a neutrino does feel", "neutrinos interact through the weak interaction", "neutrinos do interact weakly"],
    "Neutrinos are neutral leptons: no charge, so no electromagnetic interaction; leptons do not feel the strong interaction. They interact only through the weak interaction (and gravity).", diff=2)

txt("P32-410", S, "Which row gives the interaction responsible for each process?",
    ["muon decaying to an electron: weak; two protons repelling: electromagnetic",
     "muon decaying to an electron: electromagnetic; two protons repelling: electromagnetic",
     "muon decaying to an electron: weak; two protons repelling: strong",
     "muon decaying to an electron: strong; two protons repelling: weak"], "A",
    [None, "a change of particle type in a decay involving neutrinos is weak", "the strong force between protons is attractive; the repulsion is electromagnetic", "muons are leptons and do not feel the strong force"],
    r"\(\mu^- \rightarrow e^- + \bar{\nu}_e + \nu_\mu\) involves neutrinos and a change of lepton type: weak. Like charges repel electromagnetically.", diff=2, ordered=True)

fy412 = D.feynman(("e-", "ve"), ("p", "X"), "W-")
txt("P32-412", S, r"The diagram shows an interaction between an electron and a proton. What is particle X?<br>" + fy412,
    ["neutron", "proton", "electron", "positron"], "A",
    [None, "the proton absorbs a W⁻, so its charge changes", "baryon number: X must be a baryon", "baryon number: X must be a baryon"],
    r"\(e^- \rightarrow \nu_e + W^-\); \(p + W^- \rightarrow n\). Overall \(e^- + p \rightarrow \nu_e + n\).", diff=2)
PQ[-1]["why"][3] = "baryon number and charge: p (+1) + W⁻ (−1) has charge 0"

txt("P32-413", S, "Which is NOT one of the four fundamental interactions?",
    ["friction", "gravity", "weak nuclear", "strong nuclear"], "A",
    [None, "gravity is one of the four", "the weak interaction is one of the four", "the strong interaction is one of the four"],
    "The four fundamental interactions are gravity, electromagnetic, weak and strong. Friction is an electromagnetic effect between surfaces.", kind="recall", diff=1)

txt("P32-414", S, r"In \(\beta^-\) decay, the \(W^-\) boson produces an electron and one other particle. Which conservation law requires this particle to be an electron antineutrino rather than an electron neutrino?",
    ["conservation of lepton number", "conservation of charge", "conservation of baryon number", "conservation of energy"], "A",
    [None, "both neutrinos are neutral, so charge does not decide", "both neutrinos have baryon number 0", "energy does not distinguish a neutrino from an antineutrino"],
    r"The \(W^-\) has lepton number 0. The electron has \(L_e = +1\), so the other particle needs \(L_e = -1\): \(\bar{\nu}_e\).", diff=2)

fy415 = D.feynman(("n", "p"), ("ve", "e-"), "W-")
txt("P32-415", S, r"Which statement is true for both \(\beta^+\) decay and electron capture?",
    ["A proton changes into a neutron.", "A positron is emitted.", "An electron antineutrino is emitted.", r"The exchange particle is a \(W^-\)."], "A",
    [None, "only in β⁺ decay; in electron capture an electron is absorbed", "both emit an electron neutrino, not an antineutrino", "in β⁺ decay p → n + W⁺, so the exchange particle carries +e"],
    r"\(\beta^+\): \(p \rightarrow n + e^+ + \nu_e\). Electron capture: \(p + e^- \rightarrow n + \nu_e\). In both a proton becomes a neutron by the weak interaction and an electron neutrino is emitted.", diff=2)
assert ok(["p"], ["n", "e+", "ve"]) and ok(["p", "e-"], ["n", "ve"])

# ================================================================== 3.2.1.5 Classification of particles
S = "3.2.1.5"
txt("P32-501", S, "Which particle is a lepton?",
    ["muon", "proton", r"\(\pi\) meson", "kaon"], "A",
    [None, "the proton is a baryon", "pions are mesons", "kaons are mesons"],
    "Leptons: electron, muon, their neutrinos and their antiparticles. They do not feel the strong interaction.", kind="recall", diff=1)

txt("P32-502", S, "Which particle is a meson?",
    ["kaon", "neutron", "muon", "antiproton"], "A",
    [None, "the neutron is a baryon", "the muon is a lepton", "the antiproton is an antibaryon"],
    "Mesons are hadrons with baryon number 0: pions and kaons.", kind="recall", diff=1)

txt("P32-503", S, "What is the baryon number of an antineutron?",
    [r"\(-1\)", r"\(0\)", r"\(+\tfrac{1}{3}\)", r"\(+1\)"], "A",
    [None, "it is neutral, but baryon number is not charge", "this is the baryon number of a quark", "this is the neutron's baryon number"],
    "Antibaryons have baryon number −1.", kind="recall", diff=1, ordered=True)

txt("P32-504", S, "Which is the only stable baryon, into which all other baryons eventually decay?",
    ["proton", "neutron", "antineutron", r"\(\Lambda^0\)"], "A",
    [None, "a free neutron decays (n → p + e⁻ + antineutrino)", "a free antineutron decays too, to an antiproton", "the Λ⁰ is a strange baryon that decays by the weak interaction"],
    "The proton is the only stable baryon. A free neutron decays to a proton.", kind="recall", diff=1)

txt("P32-505", S, r"Which equation correctly represents the decay of a muon \(\mu^-\)?",
    [rx(["mu-"], ["e-", "vebar", "vm"]), rx(["mu-"], ["e-", "ve", "vmbar"]), rx(["mu-"], ["e-", "vebar", "vmbar"]), rx(["mu-"], ["e+", "vebar", "vm"])], "A",
    [None, "electron and muon lepton numbers both change by 2", "muon lepton number goes from +1 to −1", "charge goes from −1 to +1"],
    r"\(\mu^-\): \(L_\mu = 1\), \(L_e = 0\). Products: \(e^-\) (\(L_e = 1\)), \(\bar{\nu}_e\) (\(L_e = -1\)), \(\nu_\mu\) (\(L_\mu = 1\)). Both lepton numbers and charge are conserved.", diff=3)
assert ok(["mu-"], ["e-", "vebar", "vm"]) and not any(ok(["mu-"], r) for r in (["e-", "ve", "vmbar"], ["e-", "vebar", "vmbar"], ["e+", "vebar", "vm"]))

txt("P32-506", S, "Strange particles are produced in one type of interaction and decay through another. Which row is correct?",
    ["produced: strong; decay: weak", "produced: weak; decay: strong", "produced: strong; decay: strong", "produced: electromagnetic; decay: weak"], "A",
    [None, "the other way round", "strangeness changes when they decay, which the strong interaction cannot do", "strange particles are made in pairs through the strong interaction"],
    "Strangeness is conserved in strong interactions, so strange particles are produced in pairs by the strong interaction. They decay through the weak interaction, which can change strangeness.", kind="recall", diff=2, ordered=True)

txt("P32-507", S, r"Which row gives the electron lepton number \(L_e\) and muon lepton number \(L_\mu\) of a muon antineutrino \(\bar{\nu}_\mu\)?",
    [r"\(L_e = 0\), \(L_\mu = -1\)", r"\(L_e = 0\), \(L_\mu = +1\)", r"\(L_e = -1\), \(L_\mu = -1\)", r"\(L_e = -1\), \(L_\mu = 0\)"], "A",
    [None, "antileptons have lepton number −1", "a muon-type particle has no electron lepton number", "this is the electron antineutrino"],
    r"\(\bar{\nu}_\mu\) is a muon-type antilepton: \(L_\mu = -1\), \(L_e = 0\).", kind="recall", diff=2, ordered=True)

txt("P32-508", S, "Which particle is the exchange particle of the strong nuclear force between nucleons?",
    [r"\(\pi\) meson", "kaon", r"\(W^+\) boson", "virtual photon"], "A",
    [None, "kaons are strange particles that decay into pions", "W bosons carry the weak interaction", "virtual photons carry the electromagnetic interaction"],
    "The pion is the exchange particle of the strong nuclear force between nucleons.", kind="recall", diff=1)

_list509 = ["p", "n", "e-", "mu-", "pi+", "K0", "ve"]
nh = sum(1 for k in _list509 if k in COMP)
assert nh == 4
txt("P32-509", S, r"How many of these particles are hadrons?<br>\(p\quad n\quad e^-\quad \mu^-\quad \pi^+\quad K^0\quad \nu_e\)",
    ["2", "3", "4", "5"], "C",
    ["counted only the baryons", "missed one of the mesons", None, "counted the muon as a hadron"],
    r"Hadrons feel the strong interaction: the baryons \(p, n\) and the mesons \(\pi^+, K^0\). The others are leptons.", diff=2, ordered=True)

txt("P32-510", S, r"The decay \(" + rx(["mu-"], ["e-", "gamma"])[2:-2] + r"\) has never been observed. Which conservation laws would it break?",
    ["muon lepton number and electron lepton number", "charge and baryon number", "baryon number and strangeness", "charge and strangeness"], "A",
    [None, "charge is −1 on both sides and baryon number 0 on both sides", "baryon number and strangeness are 0 on both sides", "charge is −1 on both sides and no strange particles are involved"],
    r"The total lepton number is 1 on both sides, but the two kinds are conserved separately: \(L_\mu\) goes from 1 to 0 and \(L_e\) from 0 to 1, so muon and electron lepton numbers are not conserved.", diff=2)
_c = cons(["mu-"], ["e-", "gamma"]); assert _c["Q"] and _c["B"] and _c["S"] and not _c["Lm"]

_d511 = [(["K+"], ["pi+", "pi0"]), (["K+"], ["mu+", "vmbar"]), (["p"], ["pi+", "pi0"]), (["pi-"], ["mu-", "vm"])]
assert [ok(*r) for r in _d511] == [True, False, False, False]
txt("P32-511", S, "Which decay is possible?",
    [rx(*r) for r in _d511], "A",
    [None, "muon lepton number goes from 0 to −2", "baryon number goes from 1 to 0", "muon lepton number goes from 0 to +2"],
    r"\(K^+ \rightarrow \pi^+ + \pi^0\): charge \(+1 = +1 + 0\), baryon number \(0\), lepton numbers \(0\). Strangeness changes from \(+1\) to \(0\), which the weak interaction allows.", diff=3)

txt("P32-512", S, r"What is the strangeness of a \(K^-\) meson?",
    [r"\(-1\)", r"\(0\)", r"\(+1\)", r"\(+2\)"], "A",
    [None, "kaons are strange particles", r"this is the strangeness of the \(K^+\)", "a kaon contains only one strange quark or antiquark"],
    r"\(K^- = s\bar{u}\); the strange quark has \(S = -1\).", kind="recall", diff=2, ordered=True)

_r513 = (["pi-", "p"], ["K0", "L0"])
assert ok(*_r513, strong=True) and not ok(["pi-", "p"], ["K0", "n"], strong=True) and not ok(["pi-", "p"], ["K0", "K0bar"]) and not ok(["pi-", "p"], ["K0", "pi0"])
txt("P32-513", S, r"In the strong interaction \(\pi^- + p \rightarrow K^0 + X\), what is X?",
    [r"\(\Lambda^0\) (quarks \(uds\))", r"\(n\)", r"\(\bar{K}^0\)", r"\(\pi^0\)"], "A",
    [None, "strangeness would go from 0 to +1, which the strong interaction does not allow", "baryon number would go from 1 to 0", "baryon number would go from 1 to 0"],
    r"Before: \(Q = 0\), \(B = 1\), \(S = 0\). \(K^0\) has \(Q = 0\), \(B = 0\), \(S = +1\). So X has \(Q = 0\), \(B = 1\), \(S = -1\): the \(\Lambda^0\).", diff=3)

txt("P32-514", S, "Which particle is its own antiparticle?",
    [r"\(\pi^0\)", r"\(K^0\)", "neutron", "electron neutrino"], "A",
    [None, r"its antiparticle is the \(\bar{K}^0\), with strangeness −1", "the antineutron has baryon number −1", "the electron antineutrino has lepton number −1"],
    r"The \(\pi^0\) is its own antiparticle. The other neutral particles have antiparticles with opposite baryon number, lepton number or strangeness.", diff=2)

txt("P32-515", S, r"A \(K^0\) meson decays into \(\pi^+ + \pi^-\). Which row gives the change in strangeness and the interaction?",
    [r"change in strangeness \(-1\); weak", r"change in strangeness \(0\); strong", r"change in strangeness \(-1\); strong", r"change in strangeness \(+1\); weak"], "A",
    [None, "the kaon is strange and the pions are not, so strangeness changes", "the strong interaction conserves strangeness", r"\(K^0\) has \(S = +1\); the pions have 0, so the change is −1"],
    r"\(K^0\) (\(S = +1\)) \(\rightarrow\) two pions (\(S = 0\)): \(\Delta S = -1\). Strangeness can change only in the weak interaction.", diff=2, ordered=True)

txt("P32-516", S, "Which quantity is NOT conserved in every particle interaction?",
    ["strangeness", "baryon number", "electron lepton number", "charge"], "A",
    [None, "baryon number is always conserved", "lepton numbers are always conserved", "charge is always conserved"],
    "Charge, baryon number and lepton numbers are always conserved. Strangeness is conserved in strong interactions but can change by ±1 in weak interactions.", kind="recall", diff=2)

_r517 = (["p", "p"], ["p", "n", "pi+"])
assert ok(*_r517, strong=True) and not ok(["p", "p"], ["p", "n", "e+"]) and not ok(["p", "p"], ["p", "n", "K+"], strong=True) and not ok(["p", "p"], ["p", "n", "p"])
txt("P32-517", S, r"Two protons collide: \(p + p \rightarrow p + n + X\). The interaction is strong. What is X?",
    [r"\(\pi^+\)", r"\(e^+\)", r"\(K^+\)", r"\(p\)"], "A",
    [None, "lepton number would go from 0 to −1", "strangeness would change in a strong interaction", "baryon number would go from 2 to 3"],
    r"Charge: \(2 = 1 + 0 + Q_X\), so \(Q_X = +1\). Baryon number: \(2 = 2 + B_X\), so \(B_X = 0\). With \(L = 0\) and \(S = 0\), X is a \(\pi^+\).", diff=2)

# ================================================================== 3.2.1.6 Quarks and antiquarks
S = "3.2.1.6"
txt("P32-601", S, "What is the quark composition of a proton?",
    [qx("u u d".split()), qx("u d d".split()), qx("u u s".split()), qx("u dbar".split())], "A",
    [None, "this is the neutron", "this contains a strange quark (charge +1 but strangeness −1)", r"this is the \(\pi^+\) meson"],
    r"Proton \(= uud\): charge \(\tfrac23 + \tfrac23 - \tfrac13 = +1\).", kind="recall", diff=1)

txt("P32-602", S, "What is the charge of a strange quark?",
    [r"\(-\tfrac{2}{3}e\)", r"\(-\tfrac{1}{3}e\)", r"\(+\tfrac{1}{3}e\)", r"\(+\tfrac{2}{3}e\)"], "B",
    ["this is the anti-up quark", None, "this is the strange antiquark", "this is the up quark"],
    r"\(s\): charge \(-\tfrac13 e\), baryon number \(+\tfrac13\), strangeness \(-1\).", kind="recall", diff=1, ordered=True)

txt("P32-603", S, r"What is the quark composition of a \(\pi^+\) meson?",
    [qx("u dbar".split()), qx("ubar d".split()), qx("u sbar".split()), qx("u d".split())], "A",
    [None, r"this is the \(\pi^-\)", r"this is the \(K^+\)", "a meson is a quark–antiquark pair, and this has charge +1/3"],
    r"\(u\bar{d}\): charge \(\tfrac23 + \tfrac13 = +1\), strangeness 0.", kind="recall", diff=1)
assert qn(["u", "dbar"]) == (1, 0, 0)

txt("P32-604", S, r"What is the quark composition of a \(K^0\) meson?",
    [qx("d sbar".split()), qx("s dbar".split()), qx("u sbar".split()), qx("d s".split())], "A",
    [None, r"this has strangeness −1: it is the \(\bar{K}^0\)", r"this has charge +1: it is the \(K^+\)", "a meson is a quark and an antiquark; ds has charge −2/3"],
    r"\(K^0\) has strangeness \(+1\), so contains \(\bar{s}\). Charge 0 needs a \(d\): \(d\bar{s}\).", diff=2)

txt("P32-605", S, r"What quark change happens in \(\beta^-\) decay?",
    [r"\(d \rightarrow u\)", r"\(u \rightarrow d\)", r"\(d \rightarrow s\)", r"\(s \rightarrow u\)"], "A",
    [None, "this happens in β⁺ decay", "β decay does not involve strange quarks", "a neutron contains no strange quark"],
    r"A neutron (\(udd\)) becomes a proton (\(uud\)): one \(d\) becomes a \(u\), emitting a \(W^-\).", kind="recall", diff=1)

txt("P32-606", S, r"Which row describes \(\beta^+\) decay?",
    [r"quark change \(u \rightarrow d\); leptons emitted \(e^+\) and \(\nu_e\)", r"quark change \(d \rightarrow u\); leptons emitted \(e^+\) and \(\nu_e\)",
     r"quark change \(u \rightarrow d\); leptons emitted \(e^+\) and \(\bar{\nu}_e\)", r"quark change \(u \rightarrow d\); leptons emitted \(e^-\) and \(\bar{\nu}_e\)"], "A",
    [None, "d → u happens in β⁻ decay", "lepton number: the positron (−1) needs a neutrino (+1)", "these are the leptons from β⁻ decay"],
    r"A proton (\(uud\)) becomes a neutron (\(udd\)): \(u \rightarrow d\). \(p \rightarrow n + e^+ + \nu_e\).", diff=2, ordered=True)
assert ok(["p"], ["n", "e+", "ve"])

txt("P32-607", S, "Which quark combination is NOT possible for a hadron?",
    [qx("sbar ubar".split()), qx("u sbar".split()), qx("d d s".split()), qx("ubar ubar dbar".split())], "A",
    [None, r"this is the \(K^+\) meson", "three quarks: a baryon (charge −1)", "three antiquarks: the antiproton"],
    r"Hadrons are three quarks (baryons), three antiquarks (antibaryons) or a quark–antiquark pair (mesons). \(\bar{s}\bar{u}\) is two antiquarks, with charge \(-\tfrac13 e\), which is not a whole number.", diff=2)
assert qn(["sbar", "ubar"])[0] == Fr(-1, 3)

txt("P32-608", S, r"A hadron has charge \(-1\), baryon number \(0\) and strangeness \(-1\). What is its quark composition?",
    [qx("s ubar".split()), qx("u sbar".split()), qx("d ubar".split()), qx("d d s".split())], "A",
    [None, "this has charge +1 and strangeness +1", "this has strangeness 0", "this has baryon number 1"],
    r"Baryon number 0: a meson, quark + antiquark. \(S = -1\): one \(s\). Charge \(-1\): \(-\tfrac13 + (-\tfrac23)\), so \(\bar{u}\). \(s\bar{u}\) is the \(K^-\).", diff=2)
assert qn(["s", "ubar"]) == (-1, 0, -1)

txt("P32-609", S, r"A baryon has strangeness \(-2\) and charge \(0\). What is its quark composition?",
    [qx("u s s".split()), qx("d s s".split()), qx("u d s".split()), qx("ubar sbar sbar".split())], "A",
    [None, "this has charge −1", "this has strangeness −1", "antiquarks: an antibaryon with strangeness +2"],
    r"Strangeness \(-2\): two \(s\) quarks, charge \(-\tfrac23\). Charge 0 needs a third quark of \(+\tfrac23\): \(u\). So \(uss\).", diff=3)
assert qn(["u", "s", "s"]) == (0, 1, -2) and qn(["d", "s", "s"])[0] == -1

nu = 3 * 2 + 4 * 1
txt("P32-610", S, r"How many up quarks are there in a nucleus of \(" + nuc(7, 3, "Li") + r"\)?",
    ["7", "10", "11", "21"], "B",
    ["counted one up quark per nucleon", None, "counted the down quarks", "counted all the quarks"],
    r"3 protons (\(uud\)) give 6 up quarks; 4 neutrons (\(udd\)) give 4. Total 10.", diff=2, ordered=True)
assert nu == 10

txt("P32-611", S, "What is the quark composition of an antiproton?",
    [qx("ubar ubar dbar".split()), qx("u u d".split()), qx("ubar dbar dbar".split()), qx("u ubar d".split())], "A",
    [None, "this is the proton", "this is the antineutron", "a mixture of quarks and antiquarks like this is not a baryon"],
    r"Replace each quark of the proton (\(uud\)) by its antiquark: \(\bar{u}\bar{u}\bar{d}\), charge \(-1\).", kind="recall", diff=1)

txt("P32-612", S, "Which particle contains a strange quark (not an antiquark)?",
    [r"\(K^-\)", r"\(K^+\)", r"\(\pi^-\)", "neutron"], "A",
    [None, r"\(K^+ = u\bar{s}\) contains a strange antiquark", r"\(\pi^- = d\bar{u}\)", "the neutron is udd"],
    r"\(K^- = s\bar{u}\), \(K^+ = u\bar{s}\).", diff=2)

txt("P32-613", S, r"In \(\beta^-\) decay one quark changes into another. What is the change in the charge of that quark?",
    [r"\(-1e\)", r"\(+\tfrac{1}{3}e\)", r"\(+\tfrac{2}{3}e\)", r"\(+1e\)"], "D",
    ["this is the change in β⁺ decay (u → d)", "subtracted the sizes of the charges, 2/3 − 1/3", "gave the charge of the up quark, not the change", None],
    r"\(d \rightarrow u\): charge \(-\tfrac13 e \rightarrow +\tfrac23 e\), a change of \(+1e\). The \(W^-\) carries away \(-1e\), so charge is conserved.", diff=2, ordered=True)

txt("P32-614", S, r"What is the charge of a particle with quark composition \(uus\)?",
    [r"\(-1\)", r"\(0\)", r"\(+1\)", r"\(+2\)"], "C",
    ["took the up quark charge as −1/3", "took the strange quark charge as −4/3", None, "took the strange quark charge as +2/3"],
    r"\(\tfrac23 + \tfrac23 - \tfrac13 = +1\).", diff=1, ordered=True)
assert qn(["u", "u", "s"])[0] == 1

txt("P32-615", S, r"Which particle has an antiparticle with charge \(+1\) and strangeness \(+1\)?",
    [r"\(K^-\)", r"\(K^+\)", r"\(\pi^-\)", "antiproton"], "A",
    [None, r"this particle itself has charge +1 and S = +1; its antiparticle is the \(K^-\)", r"the \(\pi^+\) has strangeness 0", "the proton has strangeness 0"],
    r"The antiparticle of \(K^- (s\bar{u})\) is \(K^+ (u\bar{s})\): charge \(+1\), strangeness \(+1\).", diff=3)

# K- + p -> Om- + K+ + K0 : Omega strangeness
_r616 = (["K-", "p"], ["Om-", "K+", "K0"])
assert ok(*_r616, strong=True)
txt("P32-616", S, r"The \(\Omega^-\) was discovered in the strong interaction \(K^- + p \rightarrow \Omega^- + K^+ + K^0\). The \(\Omega^-\) is a baryon. What is its quark composition?",
    [qx("s s s".split()), qx("d d s".split()), qx("d s s".split()), qx("sbar sbar sbar".split())], "A",
    [None, "strangeness −1: total strangeness would not be conserved", "strangeness −2: total strangeness would not be conserved", "antiquarks: this would be an antibaryon with charge +1"],
    r"Strangeness before: \(-1 + 0 = -1\). After: \(S_\Omega + 1 + 1\). So \(S_\Omega = -3\): three \(s\) quarks. Check the charge: \(3 \times (-\tfrac13) = -1\).", diff=3)

# ================================================================== 3.2.1.7 Applications of conservation laws
S = "3.2.1.7"
_r = (["e-", "p"], ["n", "vebar"]); _c = cons(*_r)
assert _c["Q"] and _c["B"] and not _c["Le"]
txt("P32-701", S, r"The interaction \(" + rx(*_r)[2:-2] + r"\) does not happen. Which conservation law does it break?",
    ["lepton number", "charge", "baryon number", "strangeness"], "A",
    [None, "charge is 0 on both sides", "baryon number is 1 on both sides", "no strange particles are involved"],
    r"\(L_e\): \(+1 + 0\) before, \(0 + (-1)\) after. The allowed interaction produces a neutrino: \(e^- + p \rightarrow n + \nu_e\).", diff=1)

_opts702 = ["e-", "e+", "mu-", "vebar"]
assert [ok(["ve", "n"], ["p", k]) for k in _opts702] == [True, False, False, False]
txt("P32-702", S, r"In the interaction \(\nu_e + n \rightarrow p + X\), what is X?",
    [r"\(" + P[k][0] + r"\)" for k in _opts702], "A",
    [None, "charge: 0 before, +2 after", "electron and muon lepton numbers would not be conserved", "charge: 0 before, +1 after"],
    r"Charge: \(0 = +1 + Q_X\), so \(Q_X = -1\). \(L_e\): \(1 = 0 + L_X\), so X is an electron-type lepton with \(L_e = +1\): \(e^-\).", diff=2)

_d703 = [(["pi-", "p"], ["n", "pi0"]), (["p", "p"], ["p", "pi+"]), (["K-", "p"], ["n", "pi0"]), (["pi+", "n"], ["p", "pi-"])]
assert [ok(*r, strong=True) for r in _d703] == [True, False, False, False]
txt("P32-703", S, "Which interaction can take place through the strong interaction?",
    [rx(*r) for r in _d703], "A",
    [None, "baryon number: 2 before, 1 after", "strangeness: −1 before, 0 after, which a strong interaction cannot do", "charge: +1 before, 0 after"],
    r"\(\pi^- + p \rightarrow n + \pi^0\): charge \(0 = 0\), baryon number \(1 = 1\), lepton numbers and strangeness 0 on both sides.", diff=2)

_opts704 = ["vm", "vmbar", "ve", "pi0"]
assert [ok(["K+"], ["mu+", k]) for k in _opts704] == [True, False, False, False]
txt("P32-704", S, r"A kaon decays: \(K^+ \rightarrow \mu^+ + X\). What is X?",
    [r"\(" + P[k][0] + r"\)" for k in _opts704], "A",
    [None, "muon lepton number: 0 before, −2 after", "electron and muon lepton numbers would both change", "muon lepton number: 0 before, −1 after"],
    r"\(L_\mu\): \(0 = -1 + L_X\), so \(L_X = +1\) and X is neutral: \(\nu_\mu\).", diff=2)

_r = (["pi-", "p"], ["K0", "n"]); _c = cons(*_r)
assert _c["Q"] and _c["B"] and not _c["S"]
txt("P32-705", S, r"For the proposed strong interaction \(" + rx(*_r)[2:-2] + r"\), which row shows whether charge, baryon number and strangeness are conserved?",
    ["charge: yes; baryon number: yes; strangeness: no", "charge: yes; baryon number: no; strangeness: yes", "charge: no; baryon number: yes; strangeness: no", "charge: yes; baryon number: yes; strangeness: yes"], "A",
    [None, "baryon number is 1 on both sides", "charge is 0 on both sides", r"\(K^0\) has strangeness +1"],
    r"Charge \(0 = 0\); baryon number \(1 = 1\); strangeness \(0 \ne +1\). So it cannot happen through the strong interaction.", diff=2, ordered=True)

_opts706 = ["pi-", "pi0", "e-", "mu+"]
assert [ok(["L0"], ["p", k]) for k in _opts706] == [True, False, False, False]
txt("P32-706", S, r"The \(\Lambda^0\) baryon (quarks \(uds\)) decays by the weak interaction: \(\Lambda^0 \rightarrow p + X\). What is X?",
    [r"\(" + P[k][0] + r"\)" for k in _opts706], "A",
    [None, "charge: 0 before, +1 after", "lepton number: 0 before, +1 after", "charge and lepton number are not conserved"],
    r"Charge: \(0 = +1 + Q_X\), so \(Q_X = -1\). Baryon number \(1 = 1 + B_X\), so \(B_X = 0\). With no leptons before, X is the \(\pi^-\). (Strangeness changes by +1, which the weak interaction allows.)", diff=2)

Ek707 = RE["K0"] - 2 * RE["pi+-"]
num("P32-707", S, r"A \(K^0\) meson at rest decays into a \(\pi^+\) and a \(\pi^-\). What is the total kinetic energy of the two pions?",
    [Ek707, RE["K0"] - 2 * RE["pi0"], RE["K0"] - RE["pi+-"], RE["K0"]], Ek707, 4, MEV,
    [None, "used the rest energy of the π⁰", "subtracted the rest energy of only one pion", "forgot to subtract the rest energies of the pions"],
    r"Energy is conserved: \(497.762 - 2 \times 139.576 = 218.6\text{ MeV}\).", diff=2,
    wrongvals={1: RE["K0"] - 2 * RE["pi0"], 2: RE["K0"] - RE["pi+-"], 3: RE["K0"]})

_opts708 = ["e+", "e-", "pi+", "ve"]
assert [ok(["vebar", "p"], ["n", k]) for k in _opts708] == [True, False, False, False]
_r = (["mu+"], ["e+", "vebar", "vm"]); _c = cons(*_r)
assert _c["Q"] and not _c["Le"] and not _c["Lm"]
txt("P32-709", S, r"For the proposed decay \(" + rx(*_r)[2:-2] + r"\), which row shows whether charge, electron lepton number and muon lepton number are conserved?",
    [r"charge: yes; \(L_e\): no; \(L_\mu\): no", r"charge: yes; \(L_e\): yes; \(L_\mu\): no", r"charge: yes; \(L_e\): no; \(L_\mu\): yes", r"charge: yes; \(L_e\): yes; \(L_\mu\): yes"], "A",
    [None, r"\(e^+\) and \(\bar{\nu}_e\) both have \(L_e = -1\), giving −2", r"\(\mu^+\) has \(L_\mu = -1\) but \(\nu_\mu\) has +1", "both lepton numbers change"],
    r"Charge: \(+1 = +1\). \(L_e\): \(0\) before, \(-1 - 1 = -2\) after. \(L_\mu\): \(-1\) before, \(+1\) after. The real decay is \(\mu^+ \rightarrow e^+ + \nu_e + \bar{\nu}_\mu\).", diff=2, ordered=True)
assert ok(["mu+"], ["e+", "ve", "vmbar"])

_opts710 = ["K+", "pi+", "K-", "e+"]
assert [ok(["p", "p"], ["p", "L0", k], strong=True) for k in _opts710] == [True, False, False, False]
txt("P32-710", S, r"In the strong interaction \(p + p \rightarrow p + \Lambda^0 + X\), the \(\Lambda^0\) has quarks \(uds\). What is X?",
    [r"\(" + P[k][0] + r"\)" for k in _opts710], "A",
    [None, "strangeness: 0 before, −1 after", "charge and strangeness are not conserved", "lepton number and strangeness are not conserved"],
    r"Charge: \(2 = 1 + 0 + Q_X\). Baryon number: \(2 = 1 + 1 + B_X\), so a meson. Strangeness: \(0 = 0 - 1 + S_X\), so \(S_X = +1\). X is the \(K^+ (u\bar{s})\).", diff=3)

_d711 = [(["p", "pi-"], ["pi0", "pi0"]), (["p", "pi-"], ["n", "pi0"]), (["p", "pbar"], ["pi+", "pi-"]), (["n"], ["p", "e-", "vebar"])]
assert [cons(*r)["B"] for r in _d711] == [False, True, True, True] and all(ok(*r) for r in _d711[1:])
txt("P32-711", S, "Which interaction does NOT conserve baryon number?",
    [rx(*r) for r in _d711], "A",
    [None, "baryon number 1 on both sides", "baryon number 1 − 1 = 0 on both sides", "baryon number 1 on both sides"],
    r"\(p + \pi^-\) has \(B = 1\); two pions have \(B = 0\).", diff=1)

_opts712 = ["K0", "K0bar", "pi0", "K+"]
_opts713 = ["mu+", "e+", "mu-", "pi+"]
assert [ok(["vmbar", "p"], ["n", k]) for k in _opts713] == [True, False, False, False]
txt("P32-713", S, r"A muon antineutrino interacts with a proton: \(\bar{\nu}_\mu + p \rightarrow n + X\). What is X?",
    [r"\(" + P[k][0] + r"\)" for k in _opts713], "A",
    [None, "muon and electron lepton numbers would not be conserved", "charge: +1 before, −1 after", "lepton number: −1 before, 0 after"],
    r"Charge: \(+1 = 0 + Q_X\). \(L_\mu\): \(-1 = 0 + L_X\). X is the antimuon \(\mu^+\).", diff=2)

_d714 = [(["K-"], ["mu-", "vmbar"]), (["K-"], ["mu-", "vm"]), (["K-"], ["e-", "ve"]), (["K-"], ["pi-", "pi+"])]
assert [ok(*r) for r in _d714] == [True, False, False, False]
_d714 = [(["K+"], ["pi+", "pi0", "pi0", "pi0"]), (["K+"], ["pi+", "pi+", "pi-"]), (["K+"], ["mu+", "vm"]), (["K+"], ["pi+", "pi0"])]
_m = {"pi+": RE["pi+-"], "pi-": RE["pi+-"], "pi0": RE["pi0"], "mu+": RE["mu"], "vm": 0}
assert all(ok(*r) for r in _d714)
assert [sum(_m[k] for k in r[1]) < RE["K+-"] for r in _d714] == [False, True, True, True]
txt("P32-714", S, r"A \(K^+\) meson at rest decays. Which decay is impossible?",
    [rx(*r) for r in _d714], "A",
    [None, "charge, baryon number and lepton numbers are conserved, and the pions' rest energy (419 MeV) is less than 494 MeV", "charge and muon lepton number are conserved, and there is plenty of energy", "charge is conserved and the rest energies (275 MeV) are less than 494 MeV"],
    r"All four conserve charge, baryon number and lepton numbers. But four pions need \(139.576 + 3 \times 134.972 = 544.5\text{ MeV}\), more than the \(493.8\text{ MeV}\) rest energy of the \(K^+\), so energy cannot be conserved.", diff=3)

_d715 = [(["gamma"], ["e-", "e+"]), (["gamma"], ["e-", "mu+"]), (["gamma"], ["p", "nbar"]), (["gamma"], ["pi+", "mu-"])]
assert [ok(*r) for r in _d715] == [True, False, False, False]
txt("P32-715", S, "A high-energy photon passes close to a nucleus and produces two particles. Which pair could it produce?",
    [rx(*r)[2:-2].split(r"\rightarrow")[1].join([r"\(", r"\)"]).replace(r"\( ", r"\(") for r in _d715], "A",
    [None, "electron and muon lepton numbers would each change", "charge: 0 before, +1 after", "lepton number: 0 before, +1 after"],
    r"The photon has zero charge, baryon number and lepton numbers, so it produces a particle and its antiparticle: \(e^- + e^+\).", diff=2)

_r716 = (["K-", "p"], ["Sig-", "pi+"])
assert ok(*_r716, strong=True) and not ok(["K-", "p"], ["Sig+", "pi+"]) 
txt("P32-716", S, r"In the strong interaction \(K^- + p \rightarrow X + \pi^+\), X is a baryon. What is its quark composition?",
    [qx("d d s".split()), qx("u u s".split()), qx("d s s".split()), qx("u d d".split())], "A",
    [None, "this has charge +1, so charge would not be conserved", "this has strangeness −2", "this has strangeness 0, but the strong interaction conserves strangeness (−1)"],
    r"Charge: \(-1 + 1 = Q_X + 1\), so \(Q_X = -1\). Strangeness: \(-1 + 0 = S_X + 0\), so \(S_X = -1\): one \(s\) quark. The other two must give charge \(-\tfrac23\): \(dd\). So \(dds\).", diff=3)
assert qn(["d", "d", "s"]) == (-1, 1, -1)

# ================================================================== 3.2.2.1 The photoelectric effect
S = "3.2.2.1"
phi801 = 4.3 * e_
f0_801 = phi801 / h_
num("P32-801", S, r"A metal has a work function of \(4.3\text{ eV}\). What is its threshold frequency?",
    [4.3e-19 / h_, f0_801, 4.3 * e_ * 1.60 / h_, 4.3e-18 / h_], f0_801, 3, HZ,
    ["took 1 eV as 1.0 × 10⁻¹⁹ J", None, "multiplied by 1.60 twice", "took 4.3 eV as 4.3 × 10⁻¹⁸ J"],
    r"\(\phi = 4.3 \times 1.60 \times 10^{-19} = 6.88 \times 10^{-19}\text{ J}\). \(f_0 = \phi/h = 6.88 \times 10^{-19}/6.63 \times 10^{-34} = 1.04 \times 10^{15}\text{ Hz}\).", diff=1,
    wrongvals={0: 4.3e-19 / h_, 2: 4.3 * e_ * 1.60 / h_, 3: 4.3e-18 / h_})

txt("P32-802", S, "What is meant by the threshold frequency of a metal surface?",
    ["the minimum frequency of electromagnetic radiation that can release electrons from the surface",
     "the frequency at which electrons are released with the greatest kinetic energy",
     "the minimum intensity of radiation that can release electrons from the surface",
     "the frequency of the radiation emitted when an electron leaves the surface"], "A",
    [None, "higher frequencies give faster electrons; there is no maximum", "intensity does not decide whether electrons are released", "electrons absorb photons; they do not emit them when they leave"],
    r"Below the threshold frequency \(f_0 = \phi/h\), no photoelectrons are emitted however intense the radiation.", kind="recall", diff=1)

lam803, phi803 = 250e-9, 3.2
Ek803 = hc / lam803 - phi803 * e_
num("P32-803", S, r"Ultraviolet radiation of wavelength \(250\text{ nm}\) falls on a metal with work function \(3.2\text{ eV}\). What is the maximum kinetic energy of the photoelectrons?",
    [Ek803, hc / lam803 - phi803 * 1e-19, hc / lam803, hc / lam803 + phi803 * e_], Ek803, 3, U["J"],
    [None, "converted the work function with 10⁻¹⁹ instead of 1.60 × 10⁻¹⁹", "gave the photon energy", "added the work function"],
    r"\(hf = hc/\lambda = 7.96 \times 10^{-19}\text{ J}\). \(\phi = 3.2 \times 1.60 \times 10^{-19} = 5.12 \times 10^{-19}\text{ J}\). \(E_{k(\max)} = 7.96 - 5.12 = 2.84 \times 10^{-19}\text{ J}\).", diff=2,
    wrongvals={1: hc / lam803 - phi803 * 1e-19, 2: hc / lam803, 3: hc / lam803 + phi803 * e_})

lam804, phi804 = 200e-9, 4.7
Vs804 = (hc / lam804 / e_) - phi804
num("P32-804", S, r"Light of wavelength \(200\text{ nm}\) falls on a metal with work function \(4.7\text{ eV}\). What is the stopping potential?",
    [Vs804, phi804, hc / lam804 / e_, hc / lam804 / e_ + phi804], Vs804, 2, r"\text{ V}",
    [None, "gave the work function as the stopping potential", "gave the photon energy in eV", "added the work function"],
    r"Photon energy \(= hc/\lambda = 9.95 \times 10^{-19}\text{ J} = 6.2\text{ eV}\). \(eV_s = E_{k(\max)} = 6.2 - 4.7 = 1.5\text{ eV}\), so \(V_s = 1.5\text{ V}\).", diff=2,
    wrongvals={1: phi804, 2: hc / lam804 / e_, 3: hc / lam804 / e_ + phi804})

ekf = graph([[(5, 0), (15, 6.63)]], "frequency / 10¹⁴ Hz", "Ek(max) / 10⁻¹⁹ J", 16, 8, [0, 5, 10, 15], [0, 2, 4, 6, 8])
num("P32-805", S, r"The graph shows how the maximum kinetic energy of photoelectrons from metal X varies with the frequency of the radiation.<br>" + ekf + r"<br>Metal Y has a work function 1.5 times that of X. What is the threshold frequency of Y?",
    [5.0e14 / 1.5, 5.0e14, 7.5e14, 1.0e15], 1.5 * 5.0e14, 2, HZ,
    ["divided by 1.5 instead of multiplying", "gave the threshold frequency of X", None, "doubled the threshold frequency"],
    r"The threshold frequency of X is the intercept, \(5.0 \times 10^{14}\text{ Hz}\). \(f_0 = \phi/h\), so \(f_0 \propto \phi\): \(1.5 \times 5.0 \times 10^{14} = 7.5 \times 10^{14}\text{ Hz}\).", kind="graph", diff=2,
    wrongvals={0: 5.0e14 / 1.5, 1: 5.0e14, 3: 1.0e15})

_X = [(0.3, 0), (0.9, 0.8)]
_g806 = [inject(D.mini_graph([_X, Y], "f", "Ek", zero_mid=False), [(0.92, 0.8, "X"), (yl[0], yl[1], "Y")]) for Y, yl in
         [([(0.5, 0), (0.95, 0.6)], (0.965, 0.55)), ([(0.5, 0), (0.8, 0.8)], (0.73, 0.83)), ([(0.15, 0), (0.75, 0.8)], (0.68, 0.83)), ([(0.3, 0), (0.95, 0.43)], (0.965, 0.4))]]
txt("P32-806", S, r"Metal Y has a greater work function than metal X. Which graph shows how the maximum kinetic energy \(E_k\) of the photoelectrons varies with frequency \(f\) for both metals?",
    ["two parallel lines, Y starting at a higher frequency", "Y starts at a higher frequency and is steeper", "two parallel lines, Y starting at a lower frequency", "both start at the same frequency, Y less steep"], "A",
    [None, "the gradient of both lines is h, so they are parallel", "a larger work function means a larger threshold frequency", "the gradient is h for every metal, and the threshold frequencies differ"],
    r"\(E_{k(\max)} = hf - \phi\): the gradient is \(h\) for every metal, and the intercept on the frequency axis is \(\phi/h\). A larger work function shifts the line to higher frequency.", kind="graph", diff=2, ordered=True)
graph_opts(_g806)

txt("P32-807", S, "The intensity of the light falling on a metal surface is doubled without changing its frequency. Photoelectrons were already being emitted. Which row describes the effect?",
    ["number emitted per second: doubles; maximum kinetic energy: unchanged", "number emitted per second: unchanged; maximum kinetic energy: doubles",
     "number emitted per second: doubles; maximum kinetic energy: doubles", "number emitted per second: unchanged; maximum kinetic energy: unchanged"], "A",
    [None, "the energy of each photon depends only on frequency", "each photon still has the same energy hf", "twice as many photons arrive per second, so more electrons are released"],
    r"Doubling the intensity doubles the number of photons per second, each with the same energy \(hf\). Each electron absorbs one photon, so \(E_{k(\max)} = hf - \phi\) is unchanged.", diff=1, ordered=True)

txt("P32-808", S, "Why are no photoelectrons emitted when the frequency of the radiation is below the threshold frequency, however intense the radiation?",
    ["Each electron absorbs the energy of one photon, and one photon has less energy than the work function.",
     "The electrons absorb energy too slowly at low frequency, so they need longer to escape.",
     "Low-frequency radiation is reflected by the metal.",
     "The work function of the metal increases when the frequency is low."], "A",
    [None, "with the wave model, electrons would eventually escape; they never do", "absorption is not the issue; each photon has too little energy", "the work function is a property of the metal and does not depend on the radiation"],
    r"Energy is transferred one photon to one electron. If \(hf < \phi\), no single photon can free an electron, and more intense radiation only means more such photons.", diff=2)

lam809, Vs809 = 400e-9, 0.80
phi809 = hc / lam809 / e_ - Vs809
num("P32-809", S, r"Light of wavelength \(400\text{ nm}\) falls on a metal surface. The stopping potential is \(0.80\text{ V}\). What is the work function of the metal?",
    [Vs809, phi809, hc / lam809 / e_, hc / lam809 / e_ + Vs809], phi809, 3, EV,
    ["gave the stopping potential in eV", None, "gave the photon energy", "added the stopping potential"],
    r"Photon energy \(= hc/\lambda = 4.97 \times 10^{-19}\text{ J} = 3.11\text{ eV}\). \(E_{k(\max)} = eV_s = 0.80\text{ eV}\). \(\phi = 3.11 - 0.80 = 2.31\text{ eV}\).", diff=2,
    wrongvals={0: Vs809, 2: hc / lam809 / e_, 3: hc / lam809 / e_ + Vs809})

lam810, phi810 = 300e-9, 2.3
Ek810 = hc / lam810 - phi810 * e_
v810 = (2 * Ek810 / me) ** 0.5
num("P32-810", S, r"Light of wavelength \(300\text{ nm}\) falls on a metal with work function \(2.3\text{ eV}\). What is the maximum speed of the photoelectrons?",
    [(2 * Ek810 / mp) ** 0.5, (Ek810 / me) ** 0.5, v810, (2 * hc / lam810 / me) ** 0.5], v810, 3, U["ms"],
    ["used the mass of a proton", "left out the factor 2 in ½mv²", None, "used the photon energy, forgetting the work function"],
    r"\(hf = 6.63 \times 10^{-19}\text{ J}\); \(\phi = 3.68 \times 10^{-19}\text{ J}\); \(E_{k(\max)} = 2.95 \times 10^{-19}\text{ J}\). \(v = \sqrt{2E_k/m_e} = \sqrt{2 \times 2.95 \times 10^{-19}/9.11 \times 10^{-31}} = 8.05 \times 10^{5}\text{ m s}^{-1}\).", diff=3,
    wrongvals={0: (2 * Ek810 / mp) ** 0.5, 1: (Ek810 / me) ** 0.5, 3: (2 * hc / lam810 / me) ** 0.5})

v811, Eph811 = 6.0e5, 5.0
Ek811 = 0.5 * me * v811 ** 2 / e_
phi811 = Eph811 - Ek811
num("P32-811", S, r"Photons of energy \(5.0\text{ eV}\) release electrons from a metal surface. The fastest electrons have a speed of \(6.0 \times 10^{5}\text{ m s}^{-1}\). What is the work function of the metal?",
    [Eph811 - 2 * Ek811, phi811, Eph811, Eph811 + Ek811], phi811, 2, EV,
    ["used mv² instead of ½mv²", None, "ignored the kinetic energy of the electrons", "added the kinetic energy"],
    r"\(E_{k(\max)} = \tfrac12 m_e v^2 = 0.5 \times 9.11 \times 10^{-31} \times (6.0 \times 10^5)^2 = 1.64 \times 10^{-19}\text{ J} = 1.0\text{ eV}\). \(\phi = 5.0 - 1.0 = 4.0\text{ eV}\).", diff=2,
    wrongvals={0: Eph811 - 2 * Ek811, 2: Eph811, 3: Eph811 + Ek811})

txt("P32-812", S, "Which change would increase the maximum kinetic energy of the photoelectrons emitted from a metal surface?",
    ["increasing the frequency of the radiation", "increasing the intensity of the radiation", "using a metal with a greater work function", "increasing the area of the surface that is lit"], "A",
    [None, "intensity changes the number of electrons, not their maximum energy", "this would reduce the maximum kinetic energy", "this changes the number of electrons, not their energy"],
    r"\(E_{k(\max)} = hf - \phi\): it rises with frequency and falls with work function.", diff=1)

f813, Vs813 = 6.0e14, 0.50
f0_813 = f813 - e_ * Vs813 / h_
num("P32-813", S, r"Radiation of frequency \(6.0 \times 10^{14}\text{ Hz}\) falls on a metal. The stopping potential is \(0.50\text{ V}\). What is the threshold frequency of the metal?",
    [e_ * Vs813 / h_, f0_813, f813, f813 + e_ * Vs813 / h_], f0_813, 3, HZ,
    ["gave the frequency equivalent of the stopping potential", None, "gave the frequency of the radiation", "added instead of subtracting"],
    r"\(hf_0 = \phi = hf - eV_s\), so \(f_0 = f - eV_s/h = 6.0 \times 10^{14} - \dfrac{1.60 \times 10^{-19} \times 0.50}{6.63 \times 10^{-34}} = 6.0 \times 10^{14} - 1.21 \times 10^{14} = 4.79 \times 10^{14}\text{ Hz}\).", diff=3,
    wrongvals={0: e_ * Vs813 / h_, 2: f813, 3: f813 + e_ * Vs813 / h_})

num("P32-814", S, r"Photons of energy \(4.5\text{ eV}\) fall on a metal with work function \(2.3\text{ eV}\). What is the maximum kinetic energy of the photoelectrons?",
    [4.5 - 2.3, 2.3, 4.5, 4.5 + 2.3], 4.5 - 2.3, 2, EV,
    [None, "gave the work function", "gave the photon energy", "added the work function"],
    r"\(E_{k(\max)} = hf - \phi = 4.5 - 2.3 = 2.2\text{ eV}\).", diff=1,
    wrongvals={1: 2.3, 2: 4.5, 3: 4.5 + 2.3})

num("P32-815", S, r"The stopping potential \(V_s\) is measured for several frequencies \(f\) of light falling on a metal. What is the gradient of the graph of \(V_s\) against \(f\)?",
    [h_ * e_, h_, h_ / e_, e_ / h_], h_ / e_, 3, r"\text{ V s}",
    ["multiplied h by e", "gave the gradient of the graph of Ek(max) against f", None, "inverted the gradient"],
    r"\(eV_s = hf - \phi\), so \(V_s = \dfrac{h}{e}f - \dfrac{\phi}{e}\). Gradient \(= h/e = 6.63 \times 10^{-34}/1.60 \times 10^{-19} = 4.14 \times 10^{-15}\text{ V s}\).", diff=3,
    wrongvals={0: h_ * e_, 1: h_, 3: e_ / h_})

txt("P32-816", S, "Light of a single frequency releases photoelectrons with a range of kinetic energies, up to a maximum. Why do they not all have the maximum kinetic energy?",
    ["Electrons from below the surface lose energy before they escape.", "The photons have a range of energies.", "Some electrons absorb more than one photon.", "The work function varies from electron to electron in the same way as the photon energy."], "A",
    [None, "light of a single frequency has photons of one energy", "each electron absorbs one photon", "the work function is the minimum energy to free an electron from the surface"],
    r"Electrons at the surface need only \(\phi\) and leave with \(hf - \phi\). Electrons deeper in the metal use some energy reaching the surface, so leave with less.", diff=2)

ekf817 = graph([[(4, 0), (14, 6.63)]], "frequency / 10¹⁴ Hz", "Ek(max) / 10⁻¹⁹ J", 16, 8, [0, 2, 4, 6, 8, 10, 12, 14, 16], [0, 2, 4, 6, 8])
f0X, f0Y, f817 = 4.0e14, 6.0e14, 1.0e15
Vs817 = h_ * (f817 - f0Y) / e_
num("P32-817", S, r"The graph shows how the maximum kinetic energy of photoelectrons from metal X varies with frequency.<br>" + ekf817 + r"<br>Metal Y has a threshold frequency \(2.0 \times 10^{14}\text{ Hz}\) higher than that of X. Radiation of frequency \(1.0 \times 10^{15}\text{ Hz}\) falls on Y. What is the stopping potential?",
    [Vs817, h_ * (f817 - f0X) / e_, h_ * (f817 - 2.0e14) / e_, h_ * f817 / e_], Vs817, 3, r"\text{ V}",
    [None, "used the threshold frequency of X", "used 2.0 × 10¹⁴ Hz as the threshold frequency of Y", "ignored the work function"],
    r"From the graph, \(f_0\) for X is \(4.0 \times 10^{14}\text{ Hz}\), so for Y it is \(6.0 \times 10^{14}\text{ Hz}\). \(eV_s = h(f - f_0) = 6.63 \times 10^{-34} \times 4.0 \times 10^{14} = 2.65 \times 10^{-19}\text{ J}\), so \(V_s = 1.66\text{ V}\).", kind="graph", diff=3,
    wrongvals={1: h_ * (f817 - f0X) / e_, 2: h_ * (f817 - 2.0e14) / e_, 3: h_ * f817 / e_})

# ================================================================== 3.2.2.2 Collisions of electrons with atoms
S = "3.2.2.2"
txt("P32-901", S, "What is meant by ionisation of an atom?",
    ["the removal of an electron from the atom", "the movement of an electron to a higher energy level", "the emission of a photon by the atom", "the addition of a neutron to the nucleus"], "A",
    [None, "this is excitation", "this happens when an excited atom de-excites", "this changes the isotope, not the charge of the atom"],
    "An atom is ionised when one of its electrons gains enough energy to leave it completely; the atom becomes a positive ion.", kind="recall", diff=1)

txt("P32-902", S, "Which is equal to one electronvolt?",
    [r"\(1.60 \times 10^{-19}\text{ J}\)", r"\(1.60 \times 10^{-19}\text{ C}\)", r"\(1.60 \times 10^{-19}\text{ V}\)", r"\(6.25 \times 10^{18}\text{ J}\)"], "A",
    [None, "this is the charge of the electron, not an energy", "the electronvolt is a unit of energy, not potential difference", "inverted the conversion"],
    r"1 eV is the energy transferred when an electron moves through a potential difference of 1 V: \(1.60 \times 10^{-19}\text{ C} \times 1\text{ V} = 1.60 \times 10^{-19}\text{ J}\).", kind="recall", diff=1)

LV = [("ionisation", 0.0), ("n = 4", -1.6), ("n = 3", -3.7), ("n = 2", -5.5), ("ground", -10.4)]
lv903 = D.energy_levels(LV, fmt="{:.1f}")
Ein903 = 6.2
num("P32-903", S, r"The diagram shows some energy levels of an atom.<br>" + lv903 + r"<br>An electron with kinetic energy \(6.2\text{ eV}\) collides with the atom, which is in its ground state. What is the minimum kinetic energy the electron can have after the collision?",
    [Ein903 - 5.5, Ein903 - (10.4 - 5.5), 10.4 - 5.5, Ein903], Ein903 - (10.4 - 5.5), 2, EV,
    ["subtracted the value of the n = 2 level instead of the energy gap", None, "gave the energy absorbed by the atom", "the electron can lose energy: 6.2 eV is enough to excite the atom"],
    r"Excitation to \(n = 2\) needs \(10.4 - 5.5 = 4.9\text{ eV}\); to \(n = 3\) needs \(6.7\text{ eV}\), more than the electron has. The most it can lose is \(4.9\text{ eV}\), leaving \(6.2 - 4.9 = 1.3\text{ eV}\).", kind="graph", diff=2,
    wrongvals={0: Ein903 - 5.5, 2: 4.9, 3: Ein903})

txt("P32-905", S, "Which sequence describes how a fluorescent tube produces light?",
    ["electrons accelerated by the pd → collisions excite mercury atoms → mercury atoms emit UV photons → coating absorbs UV and emits visible light",
     "mercury atoms emit electrons → electrons hit the coating → coating emits UV photons → UV photons excite mercury atoms",
     "electrons accelerated by the pd → collisions ionise the coating → coating emits UV photons → mercury atoms emit visible light",
     "UV photons from the electrodes → excite mercury atoms → mercury atoms emit visible light → coating reflects it"], "A",
    [None, "the order is reversed: electrons excite mercury, which emits UV", "the electrons collide with mercury atoms in the gas, not the coating", "the electrodes release electrons, not photons"],
    "Free electrons accelerated by the high pd collide with mercury atoms and excite them. The atoms de-excite, emitting UV photons. The coating absorbs these and emits visible light.", diff=2)

E906 = 12.5
lv_h = D.energy_levels(H_LEVELS)
_reach = [n for n in (2, 3, 4) if HL[n] - HL[1] <= E906]
_lines = {(a, b) for a in _reach for b in [1] + _reach if HL[b] < HL[a]}
assert _reach == [2, 3] and len(_lines) == 3
txt("P32-906", S, r"The diagram shows some energy levels of a hydrogen atom.<br>" + lv_h + r"<br>Electrons with kinetic energy \(12.5\text{ eV}\) collide with hydrogen atoms in the ground state. How many different photon energies could the atoms then emit?",
    ["1", "2", "3", "6"], "C",
    ["the atoms can be excited to n = 3, not only n = 2", "counted only the transitions to the ground state", None, "excitation to n = 4 needs 12.75 eV, more than 12.5 eV"],
    r"\(n = 2\) needs \(10.2\text{ eV}\) and \(n = 3\) needs \(12.09\text{ eV}\); \(n = 4\) needs \(12.75\text{ eV}\), too much. From \(n = 3\) and \(n = 2\): \(3 \rightarrow 1\), \(3 \rightarrow 2\) and \(2 \rightarrow 1\): three photon energies.", kind="graph", diff=3, ordered=True)

LV907 = [("ionisation", 0.0), ("n = 3", -1.4), ("n = 2", -3.2), ("ground", -8.6)]
lv907 = D.energy_levels(LV907, fmt="{:.1f}")
num("P32-907", S, r"The diagram shows the energy levels of an atom.<br>" + lv907 + r"<br>What is the ionisation energy of the atom in its ground state?",
    [1.4 * e_, 3.2 * e_, (8.6 - 3.2) * e_, 8.6 * e_], 8.6 * e_, 3, U["J"],
    ["used the n = 3 level", "used the n = 2 level", "gave the energy needed to excite the atom to n = 2", None],
    r"Ionisation takes the electron from \(-8.6\text{ eV}\) to \(0\): \(8.6 \times 1.60 \times 10^{-19} = 1.38 \times 10^{-18}\text{ J}\).", kind="graph", diff=1,
    wrongvals={0: 1.4 * e_, 1: 3.2 * e_, 2: (8.6 - 3.2) * e_})

v908 = 2.0e6
Ek908 = 0.5 * me * v908 ** 2
Eaf = Ek908 - (HL[2] - HL[1]) * e_
v908b = (2 * Eaf / me) ** 0.5
assert 10.2 < Ek908 / e_ < 12.09
num("P32-908", S, r"An electron moving at \(2.0 \times 10^{6}\text{ m s}^{-1}\) collides with a hydrogen atom in its ground state (\(-13.6\text{ eV}\)) and excites it to the \(n = 2\) level (\(-3.40\text{ eV}\)). What is the speed of the electron after the collision?",
    [v908 * (1 - 10.2 * e_ / Ek908), (Eaf / me) ** 0.5, v908b, (2 * (Ek908 - 3.40 * e_) / me) ** 0.5], v908b, 3, U["ms"],
    ["reduced the speed in proportion to the energy lost", "left out the factor 2 when finding the speed", None, "subtracted the value of the n = 2 level instead of the energy gap"],
    r"\(E_k = \tfrac12 m v^2 = 1.822 \times 10^{-18}\text{ J}\). It loses \(13.6 - 3.40 = 10.2\text{ eV} = 1.632 \times 10^{-18}\text{ J}\), leaving \(1.90 \times 10^{-19}\text{ J}\). \(v = \sqrt{2E_k/m_e} = 6.46 \times 10^{5}\text{ m s}^{-1}\).", diff=3,
    wrongvals={1: (Eaf / me) ** 0.5, 3: (2 * (Ek908 - 3.40 * e_) / me) ** 0.5, 0: v908 * (1 - 10.2 * e_ / Ek908)})

txt("P32-909", S, "What is meant by excitation of an atom?",
    ["An electron in the atom moves to a higher energy level.", "An electron is removed from the atom.", "The atom emits a photon.", "The nucleus of the atom absorbs energy."], "A",
    [None, "this is ionisation", "this happens when an excited atom returns to a lower level", "excitation involves the electrons, not the nucleus"],
    "In excitation an electron absorbs exactly the energy difference between two levels and moves to the higher one. The atom stays neutral.", kind="recall", diff=1)

txt("P32-910", S, r"An electron with kinetic energy \(11.0\text{ eV}\) and a photon of energy \(11.0\text{ eV}\) each meet a hydrogen atom in its ground state. The energy levels are \(-13.6\), \(-3.40\), \(-1.51\) and \(-0.85\text{ eV}\). Which row shows whether each can excite the atom?",
    ["electron: yes; photon: no", "electron: no; photon: yes", "electron: yes; photon: yes", "electron: no; photon: no"], "A",
    [None, "the other way round", "a photon is absorbed only if its energy exactly equals a transition energy", "an electron can give up part of its energy (10.2 eV) and keep the rest"],
    r"The transitions from the ground state need \(10.2\), \(12.09\) or \(12.75\text{ eV}\). A photon must match one exactly, so the \(11.0\text{ eV}\) photon is not absorbed. The electron can give \(10.2\text{ eV}\) and keep \(0.8\text{ eV}\).", diff=3, ordered=True)

num("P32-911", S, r"Electrons are accelerated from rest through a potential difference \(V\) and then collide with hydrogen atoms in the ground state (\(-13.6\text{ eV}\)). The first excited level is \(-3.40\text{ eV}\). What is the minimum value of \(V\) needed to ionise the atoms?",
    [3.40, 10.2, 13.6, 17.0], 13.6, 3, r"\text{ V}",
    ["used the n = 2 level", "this is the excitation energy to n = 2, not ionisation", None, "added the two level values"],
    r"Ionisation from the ground state needs \(13.6\text{ eV}\). An electron accelerated through \(V\) gains \(eV\), so \(V = 13.6\text{ V}\).", diff=1,
    wrongvals={0: 3.40, 1: 13.6 - 3.40, 3: 13.6 + 3.40})

Ek912, Ei912 = 3.2e-18, 9.0
num("P32-912", S, r"An electron with kinetic energy \(3.2 \times 10^{-18}\text{ J}\) collides with an atom and ionises it. The ionisation energy of the atom is \(9.0\text{ eV}\). What is the total kinetic energy of the two free electrons after the collision?",
    [Ei912 * e_, Ek912 - Ei912 * e_, Ek912, Ek912 + Ei912 * e_], Ek912 - Ei912 * e_, 2, U["J"],
    ["gave the ionisation energy", None, "forgot the energy used to ionise the atom", "added the ionisation energy"],
    r"\(9.0\text{ eV} = 1.44 \times 10^{-18}\text{ J}\). Total kinetic energy after \(= 3.2 \times 10^{-18} - 1.44 \times 10^{-18} = 1.8 \times 10^{-18}\text{ J}\), shared between the two electrons.", diff=3,
    wrongvals={0: Ei912 * e_, 2: Ek912, 3: Ek912 + Ei912 * e_})

E914_in, E914_out = 8.0, 3.1
num("P32-914", S, r"An electron is accelerated from rest through a potential difference of \(8.0\text{ V}\). It collides with an atom and excites it, and leaves with kinetic energy \(3.1\text{ eV}\). How much energy did the atom absorb?",
    [E914_out * e_, (E914_in - E914_out) * e_, E914_in * e_, (E914_in + E914_out) * e_], (E914_in - E914_out) * e_, 3, U["J"],
    ["gave the kinetic energy after the collision", None, "gave the kinetic energy before the collision", "added the two energies"],
    r"The electron gains \(8.0\text{ eV}\) and keeps \(3.1\text{ eV}\), so the atom absorbs \(4.9\text{ eV} = 4.9 \times 1.60 \times 10^{-19} = 7.84 \times 10^{-19}\text{ J}\).", diff=2,
    wrongvals={0: E914_out * e_, 2: E914_in * e_, 3: (E914_in + E914_out) * e_})

txt("P32-915", S, "The coating in a fluorescent tube absorbs ultraviolet photons and emits visible photons. Why do the visible photons have less energy?",
    ["The excited atoms of the coating return to the ground state in several smaller steps.", "The coating absorbs some of the energy of each visible photon after it is emitted.",
     "The visible photons travel more slowly through the coating.", "The coating atoms are ionised, and the electrons lose energy when they are recaptured."], "A",
    [None, "a photon's energy is fixed by the transition that emits it", "photon energy depends on frequency, not on speed", "the coating atoms are excited, not ionised"],
    r"A UV photon excites a coating atom by a large energy gap. The atom de-excites through intermediate levels, so each photon emitted carries only part of that energy: lower frequency, visible light.", diff=2)

txt("P32-916", S, r"An electron with kinetic energy \(4.0\text{ eV}\) collides with a hydrogen atom in its ground state. The first excited level is \(10.2\text{ eV}\) above the ground state. What happens?",
    ["The collision is elastic; the electron keeps almost all its kinetic energy.", "The atom absorbs 4.0 eV and is partly excited.", "The atom is excited and the electron is captured.", "The atom absorbs all 4.0 eV and is ionised."], "A",
    [None, "energy levels are discrete: the atom cannot absorb part of a transition energy", "4.0 eV is less than the 10.2 eV needed to excite the atom", "ionisation needs 13.6 eV"],
    r"The atom can absorb energy only in amounts that match a transition. The smallest is \(10.2\text{ eV}\), so the electron bounces off with its kinetic energy unchanged (apart from a tiny recoil).", diff=2)

E917 = 13.0
_after = [E917 - (HL[n] - HL[1]) for n in (2, 3, 4)]
assert all(x > 0 for x in _after) and E917 < 13.6 - 0.54
txt("P32-917", S, r"An electron with kinetic energy \(13.0\text{ eV}\) collides with a hydrogen atom in its ground state. The levels are \(n = 1\): \(-13.6\text{ eV}\); \(n = 2\): \(-3.40\text{ eV}\); \(n = 3\): \(-1.51\text{ eV}\); \(n = 4\): \(-0.85\text{ eV}\). Which is NOT a possible kinetic energy of the electron after the collision?",
    [r"\(0.25\text{ eV}\)", r"\(0.91\text{ eV}\)", r"\(2.8\text{ eV}\)", r"\(11.5\text{ eV}\)"], "D",
    ["possible: 13.0 − 12.75 after exciting to n = 4", "possible: 13.0 − 12.09 after exciting to n = 3", "possible: 13.0 − 10.2 after exciting to n = 2", None],
    r"The electron can give the atom \(10.2\), \(12.09\) or \(12.75\text{ eV}\) (or nothing), leaving \(2.8\), \(0.91\), \(0.25\) or \(13.0\text{ eV}\). \(11.5\text{ eV}\) would mean the atom absorbed \(1.5\text{ eV}\), the value of the \(n = 3\) level, which is not a transition from the ground state.", diff=3, ordered=True)

# ================================================================== 3.2.2.3 Energy levels and photon emission
S = "3.2.2.3"
E1001 = (HL[2] - HL[1]) * e_
num("P32-1001", S, r"An electron in a hydrogen atom moves from the \(n = 2\) level (\(-3.40\text{ eV}\)) to the ground state (\(-13.6\text{ eV}\)). What is the energy of the photon emitted?",
    [3.40 * e_, E1001, 13.6 * e_, (13.6 + 3.40) * e_], E1001, 3, U["J"],
    ["used the value of the n = 2 level", None, "used the value of the ground state", "added the two level values"],
    r"\(\Delta E = -3.40 - (-13.6) = 10.2\text{ eV} = 10.2 \times 1.60 \times 10^{-19} = 1.63 \times 10^{-18}\text{ J}\).", diff=1,
    wrongvals={0: 3.40 * e_, 2: 13.6 * e_, 3: (13.6 + 3.40) * e_})

lam1002 = hc / ((HL[3] - HL[2]) * e_)
num("P32-1002", S, r"The diagram shows some energy levels of a hydrogen atom.<br>" + lv_h + r"<br>What is the wavelength of the photon emitted when an electron moves from the \(n = 3\) level to the \(n = 2\) level?",
    [hc / ((HL[3] - HL[1]) * e_), hc / ((1.51 + 3.40) * e_), lam1002, hc / (1.51 * e_)], lam1002, 3, U["m"],
    ["used the transition from n = 3 to n = 1", "added the two level values", None, "used the value of the n = 3 level only"],
    r"\(\Delta E = 3.40 - 1.51 = 1.89\text{ eV} = 3.02 \times 10^{-19}\text{ J}\). \(\lambda = hc/\Delta E = 1.989 \times 10^{-25}/3.02 \times 10^{-19} = 6.58 \times 10^{-7}\text{ m}\) (red light).", kind="graph", diff=2,
    wrongvals={0: hc / ((HL[3] - HL[1]) * e_), 1: hc / ((1.51 + 3.40) * e_), 3: hc / (1.51 * e_)})

txt("P32-1003", S, "Light from a hot filament passes through a cool gas, and the spectrum shows dark lines. Why?",
    ["The gas atoms absorb photons that match transitions between their levels.",
     "The gas atoms absorb only photons that can ionise them.",
     "The hot filament does not emit light of those wavelengths.",
     "The gas atoms emit photons that cancel light of those wavelengths."], "A",
    [None, "the dark lines are at particular energies, matching transitions between levels; ionisation absorbs a continuous range", "the filament gives a continuous spectrum", "photons do not cancel; the atoms absorb and re-emit in all directions"],
    "Each dark line is a photon energy that matches a transition between two energy levels of the gas atoms. Line spectra show that the energy levels are discrete.", diff=2)

txt("P32-1004", S, r"Hydrogen atoms are excited to the \(n = 4\) level. How many different wavelengths of light can be emitted as the atoms return to the ground state?",
    ["3", "4", "6", "10"], "C",
    ["counted only one route down (4 → 3 → 2 → 1)", "counted the levels instead of the transitions", None, "included transitions from n = 5"],
    r"Any pair of the four levels gives a line: \(4\to3, 4\to2, 4\to1, 3\to2, 3\to1, 2\to1\): six.", diff=2, ordered=True)

lv1005 = D.energy_levels(H_LEVELS, arrows=[("n = 3", "n = 2", "A"), ("n = 4", "n = 3", "B"), ("n = 1", "n = 2", "C"), ("n = 4", "n = 1", "D")], to_scale=False)
txt("P32-1005", S, r"The diagram shows some energy levels of a hydrogen atom and four transitions A to D.<br>" + lv1005 + r"<br>Which transition emits the photon of longest wavelength?",
    ["A", "B", "C", "D"], "B",
    ["a longer wavelength than C or D, but B has a smaller energy gap", None, "this arrow points upwards: the atom absorbs a photon", "this is the largest energy gap, so the shortest wavelength"],
    r"\(\lambda = hc/\Delta E\): the longest wavelength comes from the smallest energy gap that emits a photon. B (\(n = 4 \rightarrow 3\)) has \(\Delta E = 0.66\text{ eV}\).", kind="graph", diff=2, ordered=True)

lam1006 = 486e-9
E1006 = hc / lam1006 / e_
assert abs((HL[4] - HL[2]) - E1006) < 0.02 and abs((HL[3] - HL[2]) - E1006) > 0.5
txt("P32-1006", S, r"A hydrogen atom in the \(n = 2\) level absorbs a photon of wavelength \(486\text{ nm}\). The levels are \(n = 1\): \(-13.6\text{ eV}\); \(n = 2\): \(-3.40\text{ eV}\); \(n = 3\): \(-1.51\text{ eV}\); \(n = 4\): \(-0.85\text{ eV}\). Which level does the electron move to?",
    [r"\(n = 3\)", r"\(n = 4\)", r"\(n = 5\)", "it is ionised"], "B",
    ["n = 2 → 3 needs 1.89 eV", None, "n = 2 → 5 needs more energy than 2.55 eV", "ionisation from n = 2 needs 3.40 eV"],
    r"\(E = hc/\lambda = 1.989 \times 10^{-25}/486 \times 10^{-9} = 4.09 \times 10^{-19}\text{ J} = 2.56\text{ eV}\). This matches the gap from \(n = 2\) to \(n = 4\): \(-0.85 - (-3.40) = 2.55\text{ eV}\).", diff=3, ordered=True)

LV1008 = [("ionisation", 0.0), ("level 2", -2.6), ("ground", -7.0)]
f1008 = (7.0 - 2.6) * e_ / h_
num("P32-1008", S, r"An atom has an excited level at \(-2.6\text{ eV}\) and a ground state at \(-7.0\text{ eV}\). What is the frequency of the photon emitted when the electron moves from the excited level to the ground state?",
    [2.6 * e_ / h_, f1008, 7.0 * e_ / h_, (7.0 + 2.6) * e_ / h_], f1008, 3, HZ,
    ["used the value of the excited level", None, "used the value of the ground state", "added the two level values"],
    r"\(\Delta E = 7.0 - 2.6 = 4.4\text{ eV} = 7.04 \times 10^{-19}\text{ J}\). \(f = \Delta E/h = 1.06 \times 10^{15}\text{ Hz}\).", diff=2,
    wrongvals={0: 2.6 * e_ / h_, 2: 7.0 * e_ / h_, 3: (7.0 + 2.6) * e_ / h_})

l1, l2 = 656e-9, 122e-9
l3 = 1 / (1 / l1 + 1 / l2)
num("P32-1009", S, r"An atom has three energy levels. Transitions between them give three spectral lines. Two of the lines have wavelengths \(656\text{ nm}\) and \(122\text{ nm}\), and the third line has the shortest wavelength of the three. What is its wavelength?",
    [l3, 1 / (1 / l2 - 1 / l1), l1 - l2, l1 + l2], l3, 3, U["m"],
    [None, "subtracted the photon energies instead of adding", "subtracted the wavelengths", "added the wavelengths"],
    r"The shortest wavelength has the largest energy, the sum of the other two: \(\dfrac{hc}{\lambda_3} = \dfrac{hc}{\lambda_1} + \dfrac{hc}{\lambda_2}\). \(\dfrac{1}{\lambda_3} = \dfrac{1}{656} + \dfrac{1}{122}\), so \(\lambda_3 = 103\text{ nm}\).", diff=3,
    wrongvals={1: 1 / (1 / l2 - 1 / l1), 2: l1 - l2, 3: l1 + l2})

f1010 = 1.51 * e_ / h_
num("P32-1010", S, r"A hydrogen atom is in the \(n = 3\) level (\(-1.51\text{ eV}\)). What is the minimum frequency of a photon that can ionise it?",
    [f1010, 3.40 * e_ / h_, (13.6 - 1.51) * e_ / h_, 13.6 * e_ / h_], f1010, 3, HZ,
    [None, "used the n = 2 level", "used the energy gap from n = 3 to the ground state", "used the ionisation energy from the ground state"],
    r"The electron needs \(1.51\text{ eV} = 2.42 \times 10^{-19}\text{ J}\) to reach \(0\). \(f = E/h = 3.64 \times 10^{14}\text{ Hz}\).", diff=2,
    wrongvals={1: 3.40 * e_ / h_, 2: (13.6 - 1.51) * e_ / h_, 3: 13.6 * e_ / h_})

txt("P32-1011", S, "An electron in an atom moves from a higher energy level to a lower one. What happens?",
    ["A photon is emitted with energy equal to the difference between the two levels.", "A photon is emitted with energy equal to the energy of the higher level.",
     "A photon is absorbed with energy equal to the difference between the two levels.", "The atom is ionised."], "A",
    [None, "the photon energy is the difference between the levels", "absorption moves the electron up, not down", "ionisation removes the electron from the atom"],
    r"\(hf = E_1 - E_2\).", kind="recall", diff=1)

_vis = {(a, b): hc / ((HL[a] - HL[b]) * e_) for a, b in [(3, 2), (2, 1), (4, 3), (4, 1)]}
assert [400e-9 < _vis[k] < 700e-9 for k in _vis] == [True, False, False, False]
txt("P32-1012", S, r"Which transition in a hydrogen atom emits a photon of visible light (wavelength \(400\)–\(700\text{ nm}\))? The levels are \(n = 1\): \(-13.6\text{ eV}\); \(n = 2\): \(-3.40\text{ eV}\); \(n = 3\): \(-1.51\text{ eV}\); \(n = 4\): \(-0.85\text{ eV}\).",
    [r"\(n = 3 \rightarrow n = 2\)", r"\(n = 2 \rightarrow n = 1\)", r"\(n = 4 \rightarrow n = 3\)", r"\(n = 4 \rightarrow n = 1\)"], "A",
    [None, "10.2 eV gives 122 nm: ultraviolet", "0.66 eV gives about 1900 nm: infrared", "12.75 eV gives 97 nm: ultraviolet"],
    r"Visible photons have energies from \(hc/700\text{ nm} = 1.8\text{ eV}\) to \(hc/400\text{ nm} = 3.1\text{ eV}\). Only \(3 \rightarrow 2\) (\(1.89\text{ eV}\), \(658\text{ nm}\)) falls in this range.", diff=3)

txt("P32-1013", S, "Why are the energy levels of an atom given negative values?",
    ["Energy must be supplied to free a bound electron, and a free electron is given zero energy.",
     "Electrons are negatively charged, so the energy of every level is negative.",
     "Energy is released when an electron moves up a level, so the levels lie below zero.",
     "The nucleus is given zero energy, and the electrons are bound below it."], "A",
    [None, "the sign of the energy is not the sign of the charge", "energy must be absorbed to move up a level", "zero is the energy of a free electron at rest, not of the nucleus"],
    "A free electron at rest far from the atom is defined to have zero energy. A bound electron needs energy to reach zero, so its energy is negative.", diff=2)

lam1014 = 589e-9
num("P32-1014", S, r"Sodium vapour emits light of wavelength \(589\text{ nm}\). What is the energy difference between the two levels involved?",
    [hc / lam1014 * e_, hc / lam1014, hc / lam1014 / e_, hc / 5.89e-9 / e_], hc / lam1014 / e_, 3, EV,
    ["multiplied by e instead of dividing", "gave the energy in J, not eV", None, "took 589 nm as 5.89 × 10⁻⁹ m"],
    r"\(\Delta E = hc/\lambda = 1.989 \times 10^{-25}/589 \times 10^{-9} = 3.38 \times 10^{-19}\text{ J}\). In eV: \(3.38 \times 10^{-19}/1.60 \times 10^{-19} = 2.11\text{ eV}\).", diff=1,
    wrongvals={0: hc / lam1014 * e_, 1: hc / lam1014, 3: hc / 5.89e-9 / e_})

txt("P32-1015", S, r"A single hydrogen atom is excited to the \(n = 4\) level. What is the greatest number of photons it can emit as it returns to the ground state?",
    ["1", "3", "4", "6"], "B",
    ["this is the least: a single jump from n = 4 to n = 1", None, "counted the levels, not the jumps", "this is the number of different lines a large number of atoms can produce"],
    r"One atom emits one photon per jump. The most jumps is \(4 \rightarrow 3 \rightarrow 2 \rightarrow 1\): three photons.", diff=3, ordered=True)

LV1016 = [("level 3", -1.0), ("level 2", -2.0), ("ground", -5.0)]
txt("P32-1016", S, r"An atom has energy levels at \(-1.0\text{ eV}\), \(-2.0\text{ eV}\) and \(-5.0\text{ eV}\) (ground state). A beam of photons, all of energy \(3.0\text{ eV}\), passes through a gas of these atoms in the ground state. Which photon energies can the gas then emit?",
    ["3.0 eV only", "1.0 eV and 3.0 eV", "1.0 eV, 3.0 eV and 4.0 eV", "4.0 eV only"], "A",
    [None, "no atom reaches the −1.0 eV level, so the 1.0 eV line is not produced", "a 3.0 eV photon cannot lift an electron to −1.0 eV (needs 4.0 eV)", "4.0 eV photons are not absorbed"],
    r"Only a \(3.0\text{ eV}\) photon matches a transition from the ground state: \(-5.0 \rightarrow -2.0\text{ eV}\). The excited atoms return directly: \(3.0\text{ eV}\) photons only.", diff=2, ordered=True)

# ================================================================== 3.2.2.4 Wave-particle duality
S = "3.2.2.4"
v1101 = 3.0e6
num("P32-1101", S, r"What is the de Broglie wavelength of an electron moving at \(3.0 \times 10^{6}\text{ m s}^{-1}\)?",
    [h_ / (mp * v1101), h_ / (me * v1101), h_ / me, me * v1101 / h_], h_ / (me * v1101), 3, U["m"],
    ["used the mass of a proton", None, "left out the speed", "inverted the formula"],
    r"\(\lambda = \dfrac{h}{mv} = \dfrac{6.63 \times 10^{-34}}{9.11 \times 10^{-31} \times 3.0 \times 10^{6}} = 2.43 \times 10^{-10}\text{ m}\).", diff=1,
    wrongvals={0: h_ / (mp * v1101), 2: h_ / me, 3: me * v1101 / h_})

txt("P32-1102", S, "Which observation shows that electrons have wave properties?",
    ["electron diffraction", "the photoelectric effect", "line spectra", r"\(\beta^-\) decay"], "A",
    [None, "this shows that light behaves as particles", "this shows that energy levels are discrete", "this shows electrons can be created in the nucleus"],
    "A beam of electrons passing through a thin crystal (such as graphite) gives a diffraction pattern of rings, which only waves can produce.", kind="recall", diff=1)

txt("P32-1103", S, "Which observation shows that electromagnetic radiation has a particle nature?",
    ["the photoelectric effect", "the diffraction of light", "the interference of light", "the polarisation of light"], "A",
    [None, "diffraction is a wave property", "interference is a wave property", "polarisation shows light is a transverse wave"],
    "The threshold frequency and the instant emission of photoelectrons can be explained only if light arrives as photons of energy hf.", kind="recall", diff=1)

r1104 = me / mp
r1104 = mp / m_alpha
num("P32-1104", S, r"An \(\alpha\) particle and a proton move at the same speed. What is \(\dfrac{\text{de Broglie wavelength of the }\alpha\text{ particle}}{\text{de Broglie wavelength of the proton}}\)?",
    [r1104, r1104 ** 0.5, 1.0, 1 / r1104], r1104, 3, "",
    [None, "took the square root, as for equal kinetic energies", "same speed does not mean same momentum", "inverted the ratio"],
    r"\(\lambda = h/mv\): at the same speed \(\lambda \propto 1/m\). Ratio \(= m_p/m_\alpha = 1.673 \times 10^{-27}/6.696 \times 10^{-27} = 0.250\).", diff=2,
    wrongvals={1: r1104 ** 0.5, 2: 1.0, 3: 1 / r1104})

V1105 = 150
Ek1105 = e_ * V1105
lam1105 = h_ / (2 * me * Ek1105) ** 0.5
num("P32-1105", S, r"An electron is accelerated from rest through a potential difference of \(150\text{ V}\). What is its de Broglie wavelength?",
    [h_ / (2 * me * V1105) ** 0.5, lam1105, h_ / (me * Ek1105) ** 0.5, hc / Ek1105], lam1105, 3, U["m"],
    ["took the kinetic energy as 150 J instead of 150 eV", None, "used Ek = mv² instead of ½mv²", "used the photon formula E = hc/λ"],
    r"\(E_k = eV = 2.40 \times 10^{-17}\text{ J}\). \(p = mv = \sqrt{2m_eE_k} = 6.61 \times 10^{-24}\text{ kg m s}^{-1}\). \(\lambda = h/p = 1.00 \times 10^{-10}\text{ m}\).", diff=3,
    wrongvals={0: h_ / (2 * me * V1105) ** 0.5, 2: h_ / (me * Ek1105) ** 0.5, 3: hc / Ek1105})

txt("P32-1106", S, "In an electron diffraction tube, the electrons are made to travel faster. Which row describes the change?",
    ["de Broglie wavelength: decreases; diffraction rings: closer to the centre", "de Broglie wavelength: decreases; diffraction rings: further from the centre",
     "de Broglie wavelength: increases; diffraction rings: further from the centre", "de Broglie wavelength: increases; diffraction rings: closer to the centre"], "A",
    [None, "a shorter wavelength diffracts less", "faster electrons have more momentum, so a shorter wavelength", "faster electrons have a shorter wavelength"],
    r"\(\lambda = h/mv\) decreases as \(v\) increases, so the electrons diffract through smaller angles and the rings shrink.", diff=2, ordered=True)

lam1107 = 0.15e-9
v1107 = h_ / (me * lam1107)
num("P32-1107", S, r"At what speed does an electron have a de Broglie wavelength of \(0.15\text{ nm}\)?",
    [h_ / (me * 0.15), h_ / (mp * lam1107), v1107, (2 * hc / lam1107 / me) ** 0.5], v1107, 3, U["ms"],
    ["left the wavelength in nanometres", "used the mass of a proton", None, "treated it as a photon: found E = hc/λ and set it equal to ½mv²"],
    r"\(v = \dfrac{h}{m\lambda} = \dfrac{6.63 \times 10^{-34}}{9.11 \times 10^{-31} \times 1.5 \times 10^{-10}} = 4.85 \times 10^{6}\text{ m s}^{-1}\).", diff=2,
    wrongvals={0: h_ / (me * 0.15), 1: h_ / (mp * lam1107), 3: (2 * hc / lam1107 / me) ** 0.5})

r1108 = (mp / me) ** 0.5
num("P32-1108", S, r"An electron and a proton have the same kinetic energy. What is \(\dfrac{\text{de Broglie wavelength of the electron}}{\text{de Broglie wavelength of the proton}}\)?",
    [1 / r1108, 1.0, r1108, mp / me], r1108, 3, "",
    ["inverted the ratio", "assumed equal kinetic energies give equal wavelengths", None, "used the ratio for equal speeds"],
    r"\(\lambda = h/p\) and \(p = \sqrt{2mE_k}\). With equal \(E_k\), \(\lambda \propto 1/\sqrt{m}\): ratio \(= \sqrt{m_p/m_e} = \sqrt{1.673 \times 10^{-27}/9.11 \times 10^{-31}} = 42.9\).", diff=3,
    wrongvals={0: 1 / r1108, 1: 1.0, 3: mp / me})

txt("P32-1109", S, "Why is a thin layer of graphite used to show electron diffraction?",
    ["The spacing of its atoms is similar to the de Broglie wavelength of the electrons.", "Graphite is a good conductor, so it can carry the electron beam.", "Graphite atoms absorb electrons of only one wavelength.", "The gaps between its atoms are much larger than the electron wavelength."], "A",
    [None, "conduction does not produce a diffraction pattern", "diffraction is not absorption", "diffraction is most noticeable when the gap is similar to the wavelength"],
    r"Electrons accelerated through a few kV have \(\lambda \approx 10^{-11}\)–\(10^{-10}\text{ m}\), similar to the spacing of atoms in graphite, so they diffract noticeably.", diff=2)

txt("P32-1111", S, r"A ball of mass \(0.16\text{ kg}\) is thrown at \(40\text{ m s}^{-1}\). Why is no diffraction of the ball observed when it passes through a gap?",
    ["Its de Broglie wavelength is far smaller than any gap.", "Only charged particles have a de Broglie wavelength.", "Its de Broglie wavelength is far larger than any gap.", "Only particles moving near the speed of light diffract."], "A",
    [None, "neutrons, atoms and molecules all show diffraction", "λ = h/mv is tiny for a large mass", "every moving object has a de Broglie wavelength, and slow neutrons diffract"],
    r"\(\lambda = h/mv = 6.63 \times 10^{-34}/(0.16 \times 40) = 1.0 \times 10^{-34}\text{ m}\), many orders of magnitude smaller than any gap, so diffraction cannot be seen.", diff=2)

v1112 = 2200
num("P32-1112", S, r"Neutrons from a reactor are slowed to a speed of \(2200\text{ m s}^{-1}\). What is their de Broglie wavelength?",
    [h_ / (mn * v1112 ** 2), h_ / (mn * v1112), h_ / (me * v1112), hc / (0.5 * mn * v1112 ** 2)], h_ / (mn * v1112), 3, U["m"],
    ["squared the speed", None, "used the mass of an electron", "treated the neutron as a photon: λ = hc/Ek"],
    r"\(\lambda = \dfrac{h}{m_nv} = \dfrac{6.63 \times 10^{-34}}{1.675 \times 10^{-27} \times 2200} = 1.80 \times 10^{-10}\text{ m}\), similar to atomic spacings, so these neutrons diffract from crystals.", diff=1,
    wrongvals={0: h_ / (mn * v1112 ** 2), 2: h_ / (me * v1112), 3: hc / (0.5 * mn * v1112 ** 2)})

txt("P32-1113", S, r"Electrons accelerated from rest through a potential difference \(V\) have de Broglie wavelength \(\lambda\). What potential difference gives a de Broglie wavelength of \(\lambda/2\)?",
    [r"\(\sqrt{2}\,V\)", r"\(2V\)", r"\(4V\)", r"\(8V\)"], "C",
    ["took λ as proportional to 1/V²", "took λ as inversely proportional to V", None, "cubed the factor"],
    r"\(\lambda = h/\sqrt{2meV}\), so \(\lambda \propto 1/\sqrt{V}\). Halving \(\lambda\) needs \(V\) four times larger.", diff=3, ordered=True)

lam1114 = 1.0e-10
Eph1114 = hc / lam1114
Ek1114 = (h_ / lam1114) ** 2 / (2 * me)
r1114 = Eph1114 / Ek1114
num("P32-1114", S, r"A photon and an electron both have a wavelength of \(1.0 \times 10^{-10}\text{ m}\). What is \(\dfrac{\text{energy of the photon}}{\text{kinetic energy of the electron}}\)?",
    [1 / r1114, 1.0, r1114 / 2, r1114], r1114, 3, "",
    ["inverted the ratio", "assumed the same wavelength means the same energy", "used Ek = p²/m instead of p²/2m", None],
    r"Photon: \(E = hc/\lambda = 1.99 \times 10^{-15}\text{ J}\). Electron: \(p = h/\lambda = 6.63 \times 10^{-24}\text{ kg m s}^{-1}\), \(E_k = p^2/2m_e = 2.41 \times 10^{-17}\text{ J}\). Ratio \(= 82.4\).", diff=3,
    wrongvals={0: 1 / r1114, 1: 1.0, 2: Eph1114 / (2 * Ek1114)})

txt("P32-1115", S, "Which statement about the de Broglie wavelength of a particle is correct?",
    ["It is inversely proportional to the particle's momentum.", "It is directly proportional to the particle's speed.", "It does not depend on the particle's mass.", "It is equal to hc/E, where E is the particle's kinetic energy."], "A",
    [None, "a faster particle has a shorter wavelength", "a heavier particle at the same speed has a shorter wavelength", "this applies to photons, not to particles with mass"],
    r"\(\lambda = h/p = h/mv\).", kind="recall", diff=1)

txt("P32-1116", S, "De Broglie's hypothesis that particles have a wavelength became accepted. What was the main reason?",
    ["Experiments confirmed the wavelengths it predicted.", "It was published in a respected journal.", "It explained the photoelectric effect.", "It was proposed by a famous physicist."], "A",
    [None, "publication allows checking, but acceptance came from experimental confirmation", "the photoelectric effect concerns light; de Broglie's idea concerns matter", "reputation does not validate an idea; experiments do"],
    r"New ideas are accepted when independent experiments confirm their predictions. Electron diffraction experiments matched the wavelength \(h/mv\).", kind="recall", diff=1)

# ------------------------------------------------------------------ answer letters
# Spread the keys over A–D within each sub-topic and avoid runs. Numeric questions, number-ordered options, figure options
# and options named by a figure's labels keep their order; the others have their key swapped into place here and are then
# marked ordered, so the section-wide balancing in physics_questions.py leaves them alone.
_FIXED = {"P32-613", "P32-917", "P32-101", "P32-106", "P32-108", "P32-116", "P32-201", "P32-503", "P32-509", "P32-512", "P32-602", "P32-610",
          "P32-614", "P32-906", "P32-1004", "P32-1005", "P32-1006", "P32-1015", "P32-1113"}
def _balance_32():
    from collections import Counter
    subs = {}
    for q in PQ:
        if q["id"].startswith("P32-"):
            subs.setdefault(q["spec"][0], []).append(q)
    for items in subs.values():
        fixed = lambda q: q.get("numeric") or q.get("graph_options") or q["id"] in _FIXED
        cnt = Counter(q["answer"] for q in items if fixed(q))
        prev = None
        for k, q in enumerate(items):
            if not fixed(q):
                nxt = items[k + 1]["answer"] if k + 1 < len(items) and fixed(items[k + 1]) else None
                t = min((L for L in range(4) if L not in (prev, nxt)), key=lambda L: (cnt[L], (L - k) % 4))
                a = q["answer"]
                for f in ("options", "why"):
                    q[f][t], q[f][a] = q[f][a], q[f][t]
                q["answer"] = t; q["ordered"] = True; cnt[t] += 1
            prev = q["answer"]
_balance_32()
