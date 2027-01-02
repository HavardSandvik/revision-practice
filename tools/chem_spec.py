"""AQA A-level Chemistry (7405) topics for the Chemistry tab.

One tile per third-level heading of the specification (3.1.2 Amount of substance), which is how AQA, schools and topic
packs divide the course. Ids carry a "C" because Physics uses the same numbers; the app shows `code`, without the C.
Sections are split by year so the Year 12 / Year 13 filter works. PARTS lists the fourth-level headings, used to check
that a topic's questions cover all of it.
"""

SECTIONS = [
    ("C3.1a", "3.1", "Physical chemistry", 12, [
        ("3.1.1", "Atomic structure"),
        ("3.1.2", "Amount of substance"),
        ("3.1.3", "Bonding"),
        ("3.1.4", "Energetics"),
        ("3.1.5", "Kinetics"),
        ("3.1.6", "Chemical equilibria, Le Chatelier's principle and Kc"),
        ("3.1.7", "Oxidation, reduction and redox equations"),
    ]),
    ("C3.2a", "3.2", "Inorganic chemistry", 12, [
        ("3.2.1", "Periodicity"),
        ("3.2.2", "Group 2, the alkaline earth metals"),
        ("3.2.3", "Group 7(17), the halogens"),
    ]),
    ("C3.3a", "3.3", "Organic chemistry", 12, [
        ("3.3.1", "Introduction to organic chemistry"),
        ("3.3.2", "Alkanes"),
        ("3.3.3", "Halogenoalkanes"),
        ("3.3.4", "Alkenes"),
        ("3.3.5", "Alcohols"),
        ("3.3.6", "Organic analysis"),
    ]),
    ("C3.1b", "3.1", "Physical chemistry", 13, [
        ("3.1.8", "Thermodynamics"),
        ("3.1.9", "Rate equations"),
        ("3.1.10", "Equilibrium constant Kp for homogeneous systems"),
        ("3.1.11", "Electrode potentials and electrochemical cells"),
        ("3.1.12", "Acids and bases"),
    ]),
    ("C3.2b", "3.2", "Inorganic chemistry", 13, [
        ("3.2.4", "Properties of Period 3 elements and their oxides"),
        ("3.2.5", "Transition metals"),
        ("3.2.6", "Reactions of ions in aqueous solution"),
    ]),
    ("C3.3b", "3.3", "Organic chemistry", 13, [
        ("3.3.7", "Optical isomerism"),
        ("3.3.8", "Aldehydes and ketones"),
        ("3.3.9", "Carboxylic acids and derivatives"),
        ("3.3.10", "Aromatic chemistry"),
        ("3.3.11", "Amines"),
        ("3.3.12", "Polymers"),
        ("3.3.13", "Amino acids, proteins and DNA"),
        ("3.3.14", "Organic synthesis"),
        ("3.3.15", "Nuclear magnetic resonance spectroscopy"),
        ("3.3.16", "Chromatography"),
    ]),
]

# Fourth-level headings, added as each topic is written.
PARTS = {
    "3.1.2": {
        "3.1.2.1": "Relative atomic mass and relative molecular mass",
        "3.1.2.2": "The mole and the Avogadro constant",
        "3.1.2.3": "The ideal gas equation",
        "3.1.2.4": "Empirical and molecular formula",
        "3.1.2.5": "Balanced equations and associated calculations",
    },
}


def as_data():
    return [dict(id=sid, code=code, title=t, year=yr, option=False,
                 subs=[dict(id="C" + i, code=i, title=n) for i, n in subs])
            for sid, code, t, yr, subs in SECTIONS]


def titles():
    return {i: n for *_, subs in SECTIONS for i, n in subs}


def year(code):
    return next(yr for *_, yr, subs in SECTIONS if any(i == code for i, _ in subs))
