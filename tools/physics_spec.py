"""AQA AS and A-level Physics (7407/7408) subject content, as data.

Section and sub-topic numbers and titles follow the AQA specification.
Run via tools/physics_questions.py, which writes physics-spec.js.
"""

SECTIONS = [
    ("3.1", "Measurements and their errors", 12, False, [
        ("3.1.1", "Use of SI units and their prefixes"),
        ("3.1.2", "Limitation of physical measurements"),
        ("3.1.3", "Estimation of physical quantities"),
    ]),
    ("3.2", "Particles and radiation", 12, False, [
        ("3.2.1.1", "Constituents of the atom"),
        ("3.2.1.2", "Stable and unstable nuclei"),
        ("3.2.1.3", "Particles, antiparticles and photons"),
        ("3.2.1.4", "Particle interactions"),
        ("3.2.1.5", "Classification of particles"),
        ("3.2.1.6", "Quarks and antiquarks"),
        ("3.2.1.7", "Applications of conservation laws"),
        ("3.2.2.1", "The photoelectric effect"),
        ("3.2.2.2", "Collisions of electrons with atoms"),
        ("3.2.2.3", "Energy levels and photon emission"),
        ("3.2.2.4", "Wave-particle duality"),
    ]),
    ("3.3", "Waves", 12, False, [
        ("3.3.1.1", "Progressive waves"),
        ("3.3.1.2", "Longitudinal and transverse waves"),
        ("3.3.1.3", "Superposition and stationary waves"),
        ("3.3.2.1", "Interference"),
        ("3.3.2.2", "Diffraction"),
        ("3.3.2.3", "Refraction at a plane surface"),
    ]),
    ("3.4", "Mechanics and materials", 12, False, [
        ("3.4.1.1", "Scalars and vectors"),
        ("3.4.1.2", "Moments"),
        ("3.4.1.3", "Motion along a straight line"),
        ("3.4.1.4", "Projectile motion"),
        ("3.4.1.5", "Newton's laws of motion"),
        ("3.4.1.6", "Momentum"),
        ("3.4.1.7", "Work, energy and power"),
        ("3.4.1.8", "Conservation of energy"),
        ("3.4.2.1", "Bulk properties of solids"),
        ("3.4.2.2", "The Young modulus"),
    ]),
    ("3.5", "Electricity", 12, False, [
        ("3.5.1.1", "Basics of electricity"),
        ("3.5.1.2", "Current–voltage characteristics"),
        ("3.5.1.3", "Resistivity"),
        ("3.5.1.4", "Circuits"),
        ("3.5.1.5", "Potential divider"),
        ("3.5.1.6", "Electromotive force and internal resistance"),
    ]),
    ("3.6", "Further mechanics and thermal physics", 13, False, [
        ("3.6.1.1", "Circular motion"),
        ("3.6.1.2", "Simple harmonic motion"),
        ("3.6.1.3", "Simple harmonic systems"),
        ("3.6.1.4", "Forced vibrations and resonance"),
        ("3.6.2.1", "Thermal energy transfer"),
        ("3.6.2.2", "Ideal gases"),
        ("3.6.2.3", "Molecular kinetic theory model"),
    ]),
    ("3.7", "Fields and their consequences", 13, False, [
        ("3.7.1", "Fields"),
        ("3.7.2.1", "Newton's law of gravitation"),
        ("3.7.2.2", "Gravitational field strength"),
        ("3.7.2.3", "Gravitational potential"),
        ("3.7.2.4", "Orbits of planets and satellites"),
        ("3.7.3.1", "Coulomb's law"),
        ("3.7.3.2", "Electric field strength"),
        ("3.7.3.3", "Electric potential"),
        ("3.7.4.1", "Capacitance"),
        ("3.7.4.2", "Parallel plate capacitor"),
        ("3.7.4.3", "Energy stored by a capacitor"),
        ("3.7.4.4", "Capacitor charge and discharge"),
        ("3.7.5.1", "Magnetic flux density"),
        ("3.7.5.2", "Moving charges in a magnetic field"),
        ("3.7.5.3", "Magnetic flux and flux linkage"),
        ("3.7.5.4", "Electromagnetic induction"),
        ("3.7.5.5", "Alternating currents"),
        ("3.7.5.6", "The operation of a transformer"),
    ]),
    ("3.8", "Nuclear physics", 13, False, [
        ("3.8.1.1", "Rutherford scattering"),
        ("3.8.1.2", "α, β and γ radiation"),
        ("3.8.1.3", "Radioactive decay"),
        ("3.8.1.4", "Nuclear instability"),
        ("3.8.1.5", "Nuclear radius"),
        ("3.8.1.6", "Mass and energy"),
        ("3.8.1.7", "Induced fission"),
        ("3.8.1.8", "Safety aspects"),
    ]),
    # Optional topics: students take one.
    ("3.9", "Astrophysics", 13, True, [
        ("3.9.1", "Telescopes"),
        ("3.9.2", "Classification of stars"),
        ("3.9.3", "Cosmology"),
    ]),
    ("3.10", "Medical physics", 13, True, [
        ("3.10.1", "Physics of the eye"),
        ("3.10.2", "Physics of the ear"),
        ("3.10.3", "Biological measurement"),
        ("3.10.4", "Non-ionising imaging"),
        ("3.10.5", "X-ray imaging"),
        ("3.10.6", "Radionuclide imaging and therapy"),
    ]),
    ("3.11", "Engineering physics", 13, True, [
        ("3.11.1", "Rotational dynamics"),
        ("3.11.2", "Thermodynamics and engines"),
    ]),
    ("3.12", "Turning points in physics", 13, True, [
        ("3.12.1.1", "Cathode rays"),
        ("3.12.1.2", "Thermionic emission of electrons"),
        ("3.12.1.3", "Specific charge of the electron"),
        ("3.12.1.4", "Principle of Millikan's determination of the electronic charge, e"),
        ("3.12.2.1", "Newton's corpuscular theory of light"),
        ("3.12.2.2", "Significance of Young's double slits experiment"),
        ("3.12.2.3", "Electromagnetic waves"),
        ("3.12.2.4", "The discovery of photoelectricity"),
        ("3.12.2.5", "Wave-particle duality"),
        ("3.12.2.6", "Electron microscopes"),
        ("3.12.3.1", "The Michelson-Morley experiment"),
        ("3.12.3.2", "Einstein's theory of special relativity"),
        ("3.12.3.3", "Time dilation"),
        ("3.12.3.4", "Length contraction"),
        ("3.12.3.5", "Mass and energy"),
    ]),
    ("3.13", "Electronics", 13, True, [
        ("3.13.1", "Discrete semiconductor devices"),
        ("3.13.2", "Analogue and digital signals"),
        ("3.13.3", "Analogue signal processing"),
        ("3.13.4", "Operational amplifier configurations"),
        ("3.13.5", "Digital signal processing"),
        ("3.13.6", "Data communication systems"),
    ]),
]


def as_data():
    return [dict(id=sid, title=t, year=yr, option=opt,
                 subs=[dict(id=i, title=n) for i, n in subs])
            for sid, t, yr, opt, subs in SECTIONS]


def leaf_ids():
    return {i for _, _, _, _, subs in SECTIONS for i, _ in subs}
