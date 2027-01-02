"""Chemistry helpers that don't depend on any question: relative atomic masses as printed in the AQA data booklet,
formula parsing, relative molecular masses, balance checks, and HTML for formulae and equations.

Formulae are plain text: "H2SO4", "Ca(OH)2", "CuSO4.5H2O", "SO4^2-", "Fe^3+", with an optional state "(aq)".
"""
import re
from collections import Counter

# Symbol: (atomic number, name, Ar as printed). [n] = mass number of a radioactive element, as in the booklet.
ELEMENTS = {}
for _row in """H hydrogen 1.0|He helium 4.0|Li lithium 6.9|Be beryllium 9.0|B boron 10.8|C carbon 12.0|N nitrogen 14.0|O oxygen 16.0
F fluorine 19.0|Ne neon 20.2|Na sodium 23.0|Mg magnesium 24.3|Al aluminium 27.0|Si silicon 28.1|P phosphorus 31.0|S sulfur 32.1
Cl chlorine 35.5|Ar argon 39.9|K potassium 39.1|Ca calcium 40.1|Sc scandium 45.0|Ti titanium 47.9|V vanadium 50.9|Cr chromium 52.0
Mn manganese 54.9|Fe iron 55.8|Co cobalt 58.9|Ni nickel 58.7|Cu copper 63.5|Zn zinc 65.4|Ga gallium 69.7|Ge germanium 72.6
As arsenic 74.9|Se selenium 79.0|Br bromine 79.9|Kr krypton 83.8|Rb rubidium 85.5|Sr strontium 87.6|Y yttrium 88.9|Zr zirconium 91.2
Nb niobium 92.9|Mo molybdenum 96.0|Tc technetium [97]|Ru ruthenium 101.1|Rh rhodium 102.9|Pd palladium 106.4|Ag silver 107.9|Cd cadmium 112.4
In indium 114.8|Sn tin 118.7|Sb antimony 121.8|Te tellurium 127.6|I iodine 126.9|Xe xenon 131.3|Cs caesium 132.9|Ba barium 137.3
La lanthanum 138.9|Ce cerium 140.1|Pr praseodymium 140.9|Nd neodymium 144.2|Pm promethium [145]|Sm samarium 150.4|Eu europium 152.0|Gd gadolinium 157.3
Tb terbium 158.9|Dy dysprosium 162.5|Ho holmium 164.9|Er erbium 167.3|Tm thulium 168.9|Yb ytterbium 173.0|Lu lutetium 175.0|Hf hafnium 178.5
Ta tantalum 180.9|W tungsten 183.8|Re rhenium 186.2|Os osmium 190.2|Ir iridium 192.2|Pt platinum 195.1|Au gold 197.0|Hg mercury 200.6
Tl thallium 204.4|Pb lead 207.2|Bi bismuth 209.0|Po polonium [209]|At astatine [210]|Rn radon [222]|Fr francium [223]|Ra radium [226]
Ac actinium [227]|Th thorium 232.0|Pa protactinium 231.0|U uranium 238.0""".replace("\n", "|").split("|"):
    _s, _n, _a = _row.split()
    ELEMENTS[_s] = (len(ELEMENTS) + 1, _n, _a)
AR = {s: float(a) for s, (_, _, a) in ELEMENTS.items() if not a.startswith("[")}


def parse(formula):
    """(atom counts, charge) of a formula. Raises ValueError on anything it can't read."""
    f = re.sub(r"\((aq|s|l|g)\)$", "", formula.strip())
    charge = 0
    if "^" in f:
        f, c = f.split("^")
        m = re.fullmatch(r"(\d*)([+-])", c)
        if not m: raise ValueError(f"charge in {formula}")
        charge = int(m[1] or 1) * (1 if m[2] == "+" else -1)
    total = Counter()
    for part in f.split("."):
        m = re.match(r"(\d*)(.*)", part)
        k, body = int(m[1] or 1), m[2]
        stack = [Counter()]
        pos = 0
        for t in re.finditer(r"([A-Z][a-z]?)(\d*)|(\()|(\))(\d*)", body):
            if t.start() != pos: raise ValueError(f"can't read {formula}")
            pos = t.end()
            if t[1]:
                if t[1] not in ELEMENTS: raise ValueError(f"no element {t[1]} in {formula}")
                stack[-1][t[1]] += int(t[2] or 1)
            elif t[3]: stack.append(Counter())
            else:
                g = stack.pop()
                for e, n in g.items(): stack[-1][e] += n * int(t[5] or 1)
        if pos != len(body) or len(stack) != 1 or not body: raise ValueError(f"can't read {formula}")
        for e, n in stack[0].items(): total[e] += n * k
    return total, charge


def Mr(formula):
    """Relative molecular (or formula) mass from the booklet's relative atomic masses."""
    return round(sum(AR[e] * n for e, n in parse(formula)[0].items()), 1)


def _side(s):
    out = []
    for t in re.split(r"\s\+\s", s.strip()):
        m = re.fullmatch(r"(\d*)\s*(\S+)", t.strip())
        out.append((int(m[1] or 1), m[2]))
    return out


def is_balanced(eq):
    """True if atoms and charge balance in 'a A + b B -> c C'. 'e^-' is an electron."""
    tot = []
    for side in re.split(r"\s(?:->|<=>)\s", eq):
        atoms, q = Counter(), 0
        for k, sp in _side(side):
            if sp == "e^-": q -= k; continue
            a, c = parse(sp)
            for e, n in a.items(): atoms[e] += k * n
            q += k * c
        tot.append((dict(atoms), q))
    assert len(tot) == 2, eq
    return tot[0] == tot[1]


def ce(formula):
    """HTML for a formula: subscripts, charge as a superscript, state symbol."""
    m = re.fullmatch(r"(.*?)(?:\^(\d*[+-]))?(\((?:aq|s|l|g)\))?", formula)
    if formula != "e^-": parse(formula)
    body = re.sub(r"(?<=[A-Za-z)])(\d+)", r"<sub>\1</sub>", m[1]).replace(".", "·")
    return body + (f"<sup>{m[2].replace('-', '−')}</sup>" if m[2] else "") + (m[3] or "")


def eq(equation, balanced=True):
    """HTML for an equation, after checking that it balances (balanced=False for a deliberately wrong option)."""
    assert is_balanced(equation) == balanced, f"balance check failed (expected {balanced}): {equation}"
    l, arrow, r = re.split(r"\s(->|<=>)\s", equation)
    show = lambda side: " + ".join((f"{k}" if k > 1 else "") + ce(sp) for k, sp in _side(side))
    return f'<span class="chem">{show(l)} {"→" if arrow == "->" else "⇌"} {show(r)}</span>'


def booklet_html():
    """The data booklet panel: periodic table and the infrared and NMR tables."""
    grid = {}
    for s, (z, n, a) in ELEMENTS.items():
        if z == 1: r, c = 1, 1
        elif z == 2: r, c = 1, 18
        elif z <= 10: r, c = 2, z - 2 if z <= 4 else z + 8
        elif z <= 18: r, c = 3, z - 10 if z <= 12 else z
        elif z <= 36: r, c = 4, z - 18
        elif z <= 54: r, c = 5, z - 36
        elif 57 < z <= 71: r, c = 9, z - 54
        elif z <= 57: r, c = 6, z - 54
        elif z <= 86: r, c = 6, z - 68
        elif z <= 89: r, c = 7, z - 86
        else: r, c = 10, z - 86
        grid[(r, c)] = (s, z, n, a)
    cells = "".join(f'<div class="el" style="grid-row:{r};grid-column:{c}" title="{n}"><i>{a}</i><b>{s}</b><i>{z}</i></div>' for (r, c), (s, z, n, a) in grid.items())
    tab = lambda rows, h: '<table class="bk">' + f"<tr><th>{h[0]}</th><th>{h[1]}</th></tr>" + "".join(f"<tr><td>{x}</td><td>{y}</td></tr>" for x, y in rows) + "</table>"
    ir = [("N–H (amines)", "3300–3500"), ("O–H (alcohols)", "3230–3550"), ("C–H", "2850–3300"), ("O–H (acids)", "2500–3000"), ("C≡N", "2220–2260"),
          ("C=O", "1680–1750"), ("C=C", "1620–1680"), ("C–O", "1000–1300"), ("C–C", "750–1100")]
    hn = [("RO<b>H</b>", "0.5–5.0"), ("RC<b>H</b><sub>3</sub>", "0.7–1.2"), ("RN<b>H</b><sub>2</sub>", "1.0–4.5"), ("R<sub>2</sub>C<b>H</b><sub>2</sub>", "1.2–1.4"),
          ("R<sub>3</sub>C<b>H</b>", "1.4–1.6"), ("R–CO–C<b>H</b> (next to C=O)", "2.1–2.6"), ("R–O–C<b>H</b>", "3.1–3.9"), ("RC<b>H</b><sub>2</sub>Cl or Br", "3.1–4.2"),
          ("R–CO–O–C<b>H</b> (ester)", "3.7–4.1"), ("C=C–<b>H</b>", "4.5–6.0"), ("RC<b>H</b>O (aldehyde)", "9.0–10.0"), ("RCOO<b>H</b> (acid)", "10.0–12.0")]
    cn = [("C–C", "5–40"), ("R–<b>C</b>–Cl or Br", "10–70"), ("R–CO–<b>C</b> (next to C=O)", "20–50"), ("R–<b>C</b>–N", "25–60"), ("<b>C</b>–O (alcohols, ethers, esters)", "50–90"),
          ("<b>C</b>=<b>C</b>", "90–150"), ("R–<b>C</b>≡N", "110–125"), ("aromatic ring", "110–160"), ("R–<b>C</b>=O (esters or acids)", "160–185"), ("R–<b>C</b>=O (aldehydes or ketones)", "190–220")]
    return (f'<h3>Periodic table</h3><p class="bk-note">Each box: relative atomic mass, symbol, atomic number. Swipe sideways to see it all.</p><div class="ptwrap"><div class="ptable">{cells}</div></div>'
            "<h3>Table A: infrared absorption</h3>" + tab(ir, ("Bond", "Wavenumber / cm<sup>−1</sup>"))
            + "<h3>Table B: <sup>1</sup>H NMR chemical shift</h3>" + tab(hn, ("Type of proton", "δ / ppm"))
            + "<h3>Table C: <sup>13</sup>C NMR chemical shift</h3>" + tab(cn, ("Type of carbon", "δ / ppm"))
            + '<p class="bk-note">The AQA chemistry booklet has no constants or equations. A question gives the gas constant or the Avogadro constant when it is needed, but pV = nRT and the rest have to be learnt. '
            'The exam booklet also shows some biological molecules: <a href="https://www.aqa.org.uk/files/fHDU1dLPgDwvQhfFoKj0p7/71f0cfb9e5da98a1b8a9ac350fd18823c937cd5c.pdf" target="_blank" rel="noopener">AQA booklet (PDF)</a>.</p>')
