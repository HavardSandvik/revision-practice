# 3.1.2 Amount of substance. Loaded by chem_questions.py.
# Relative atomic masses come from the booklet and aren't given in stems, as in AQA papers; R and L are given when needed.

# ================================================================== 3.1.2.1 Relative atomic mass and relative molecular mass
word("C312-01", "3.1.2.1", "Which is the definition of the relative atomic mass of an element?",
    ["the mean mass of an atom of the element relative to the mass of one atom of <sup>12</sup>C",
     "the mean mass of an atom of the element relative to 1/12 of the mass of one atom of <sup>12</sup>C",
     "the mass of an atom of the most common isotope relative to 1/12 of the mass of one atom of <sup>12</sup>C",
     "the mean mass of an atom of the element relative to 1/12 of the mass of one mole of <sup>12</sup>C"], "B",
    ["left out the 1/12: carbon-12 itself would then have a value of 1", None, "used one isotope instead of the mean over all the isotopes", "compared the mass of one atom with the mass of a mole of atoms"],
    "Relative atomic mass compares the mean mass of one atom, averaged over the isotopes, with 1/12 of the mass of one atom of <sup>12</sup>C.", kind="recall", diff=1)

# ================================================================== 3.1.2.2 The mole and the Avogadro constant
n = 0.0300
calc("C312-02", "3.1.2.2", f"How many chloride ions are there in 0.0300 mol of magnesium chloride?<br>{L_TEXT}",
    [(n * 2 * L, None), (n * L, "forgot that each formula unit has two chloride ions"), (n * 3 * L, "counted all the ions, not only the chloride ions"), (n / 2 * L, "divided by 2 instead of multiplying")],
    3, "", f"{ce('MgCl2')} has two chloride ions in each formula unit: 0.0300 × 2 = 0.0600 mol. Number = 0.0600 × 6.022 × 10<sup>23</sup> = 3.61 × 10<sup>22</sup>.", diff=1, std=True)

_s = {"SO2": 24.0, "He": 3.6, "CH4": 5.6, "O2": 16.0}
_at = {f: m / Mr(f) * sum(parse(f)[0].values()) for f, m in _s.items()}
_ml = {f: m / Mr(f) for f, m in _s.items()}
assert max(_at, key=_at.get) == "CH4" and max(_ml, key=_ml.get) == "He" and max(_s, key=_s.get) == "SO2" and sorted(_at.values())[-2] < 0.75 * _at["CH4"]
word("C312-03", "3.1.2.2", "Which sample contains the greatest number of atoms?",
    [f"24.0 g of {ce('SO2')}", "3.60 g of He", f"5.60 g of {ce('CH4')}", f"16.0 g of {ce('O2')}"], "C",
    ["chose the largest mass", "chose the largest amount in moles of particles, without counting the atoms in each", None, "used 16.0 instead of 32.0 for the relative molecular mass of oxygen"],
    f"Moles of atoms = (mass ÷ <i>M</i><sub>r</sub>) × atoms per molecule. {ce('SO2')}: 0.374 × 3 = 1.12. He: 0.900 × 1 = 0.900. {ce('CH4')}: 0.350 × 5 = 1.75. {ce('O2')}: 0.500 × 2 = 1.00.", diff=2)

calc("C312-04", "3.1.2.2", f"A 25.0 {CM3} sample of 2.00 {CONC} hydrochloric acid is made up to 250 {CM3} with distilled water.<br>What is the amount, in moles, of HCl in 20.0 {CM3} of the diluted solution?",
    [(0.025 * 2 * 20 / 250, None), (2 * 0.020, "used the original concentration"), (0.025 * 2, "gave the amount in the whole solution"), (0.025 * 2 * 20 / 275, f"added 250 {CM3} of water instead of making the total up to 250 {CM3}")],
    3, "mol", f"The concentration falls by a factor of 10 to 0.200 {CONC}. Amount = 0.200 × 20.0/1000 = 4.00 × 10<sup>−3</sup> mol.", diff=1, std=True)

# ================================================================== 3.1.2.3 The ideal gas equation
n, T, p = 0.250, 35 + 273, 98.0e3
calc("C312-05", "3.1.2.3", f"What volume, in {DM3}, is occupied by 0.250 mol of a gas at 35 °C and 98.0 kPa?<br>{R_TEXT}",
    [(n * R * T / p * 1000, None), (n * R * 35 / p * 1000, "left the temperature in °C"), (n * R * (273 - 35) / p * 1000, "subtracted 35 from 273 instead of adding"), (n * 24, f"used 24 {DM3} per mole, which applies only at room temperature and pressure")],
    3, DM3, f"<i>V</i> = <i>nRT</i>/<i>p</i> = 0.250 × 8.31 × 308 / 98 000 = 6.53 × 10<sup>−3</sup> m<sup>3</sup> = 6.53 {DM3}.", diff=2)

word("C312-06", "3.1.2.3", "A gas has density <i>ρ</i>, in kg m<sup>−3</sup>, at temperature <i>T</i>, in K, and pressure <i>p</i>, in Pa.<br>Which expression gives the relative molecular mass of the gas?",
    [r"\(\dfrac{\rho RT}{p}\)", r"\(\dfrac{1000\,\rho RT}{p}\)", r"\(\dfrac{\rho RT}{1000\,p}\)", r"\(\dfrac{1000\,p}{\rho RT}\)"], "B",
    ["this is the mass of one mole in kg, not in g", None, "divided by 1000 when changing kg to g, instead of multiplying", "inverted the expression"],
    r"\(pV = nRT\) and \(n = m/M\), so \(M = \dfrac{m}{V}\times\dfrac{RT}{p} = \dfrac{\rho RT}{p}\) in kg mol<sup>−1</sup>. Multiply by 1000 for g mol<sup>−1</sup>, which has the same value as the relative molecular mass.", diff=3)

T1, T2 = 27 + 273, 127 + 273
calc("C312-07", "3.1.2.3", "A flask with a small hole in it is full of air at 27 °C. The flask is heated to 127 °C, and the pressure inside stays equal to the constant atmospheric pressure.<br>What percentage of the air originally in the flask escapes?",
    [(100 * (1 - T1 / T2), None), (100 * (T2 / T1 - 1), "compared the increase in temperature with the starting temperature"), (100 * T1 / T2, "gave the percentage that stays in the flask"), (100 * (1 - 27 / 127), "used the temperatures in °C")],
    2, "%", "<i>p</i> and <i>V</i> are constant, so <i>n</i> ∝ 1/<i>T</i>. The fraction left = 300/400 = 0.75, so 25% of the air escapes.", diff=3, space=False)

# ================================================================== 3.1.2.4 Empirical and molecular formula
mV, mOx = 2.55, 4.55
_r = ((mOx - mV) / AR["O"]) / (mV / AR["V"]); assert abs(_r - 2.5) < 0.01 and abs(((mOx - mV) / 32.0) / (mV / AR["V"]) - 1.25) < 0.01
word("C312-08", "3.1.2.4", "A 2.55 g sample of vanadium reacts completely with oxygen to form 4.55 g of an oxide.<br>What is the empirical formula of the oxide?",
    [ce("VO2"), ce("VO3"), ce("V2O5"), ce("V4O5")], "C",
    ["rounded the ratio 1 : 2.5 down to 1 : 2", "rounded the ratio 1 : 2.5 up to 1 : 3", None, f"divided the mass of oxygen by 32.0, for {ce('O2')}, instead of 16.0"],
    f"Mass of oxygen = 4.55 − 2.55 = 2.00 g. V : O = 2.55/50.9 : 2.00/16.0 = 0.0501 : 0.125 = 1 : 2.5 = 2 : 5, so {ce('V2O5')}.", kind="calc", diff=2)

_x = 7; m = 1.74; n = 0.01500 * 0.100 / 2 * 10; M = m / n
assert abs(Mr("Na2CO3.7H2O") - M) < 0.01
_w = lambda M_, salt: (M_ - salt) / Mr("H2O")
calc("C312-09", "3.1.2.5", f"A 1.74 g sample of hydrated sodium carbonate, {ce('Na2CO3')}·<i>x</i>{ce('H2O')}, is dissolved in water and made up to 250.0 {CM3}. A 25.0 {CM3} portion of this solution needs 15.00 {CM3} of 0.100 {CONC} hydrochloric acid for complete reaction.<br>{eq('Na2CO3 + 2 HCl -> 2 NaCl + H2O + CO2')}<br>What is the value of <i>x</i>?",
    [(round(_w(M, Mr("Na2CO3"))), None), (round(_w(m / (2 * n), Mr("Na2CO3"))), "used a 1 : 1 ratio of acid to carbonate"), (round(_w(M, 83.0)), f"used {ce('NaCO3')} instead of {ce('Na2CO3')} for the anhydrous salt"), (round(M / Mr("H2O")), "divided the whole relative formula mass by 18.0 without subtracting the salt")],
    1, "", f"HCl: 0.01500 × 0.100 = 1.50 × 10<sup>−3</sup> mol, so {ce('Na2CO3')} in 25.0 {CM3} = 7.50 × 10<sup>−4</sup> mol and in 250.0 {CM3} = 7.50 × 10<sup>−3</sup> mol. <i>M</i><sub>r</sub> = 1.74/0.00750 = 232. <i>x</i> = (232 − 106)/18.0 = 7.", diff=3)
# The options are whole numbers, one of which has two digits.
CQ[-1]["options"] = [str(int(v)) for v in sorted([round(_w(M, 106.0)), round(_w(m / (2 * n), 106.0)), round(_w(M, 83.0)), round(M / 18.0)])]

V0, O0, left, after = 15, 105, 75, 30
_x = (left - after) / V0; _y = (((O0 - after) / V0) - _x) * 4; assert (_x, _y) == (3, 8) and after / V0 == 2
word("C312-10", "3.1.2.4", f"A 15 {CM3} sample of a gaseous hydrocarbon is burned completely in 105 {CM3} of oxygen, an excess. After cooling to room temperature, 75 {CM3} of gas remain. Shaking this gas with aqueous sodium hydroxide reduces its volume to 30 {CM3}.<br>All gas volumes are measured at the same temperature and pressure. What is the molecular formula of the hydrocarbon?",
    [ce("C2H6"), ce("C3H4"), ce("C3H6"), ce("C3H8")], "D",
    [f"took the 30 {CM3} left at the end as the carbon dioxide, giving two carbon atoms, then assumed an alkane", f"found the oxygen used to form water correctly, but counted one water molecule for each {ce('O2')}", f"found three carbon atoms, then assumed the general formula C<sub><i>n</i></sub>H<sub>2<i>n</i></sub>", None],
    f"NaOH removes {ce('CO2')}: 75 − 30 = 45 {CM3}, so 45/15 = 3 C atoms. Oxygen used = 105 − 30 = 75 {CM3}, which is 5 {ce('O2')} per molecule: 3 form {ce('CO2')} and 2 form 4{ce('H2O')}, so 8 H atoms. {eq('C3H8 + 5 O2 -> 3 CO2 + 4 H2O')}", kind="calc", diff=3, ordered=True)

# ================================================================== 3.1.2.5 Balanced equations and associated calculations
tot = Mr("Fe2O3") + 3 * Mr("CO"); fe = 2 * AR["Fe"]
calc("C312-11", "3.1.2.5", f"Iron is extracted from iron(III) oxide in this reaction.<br>{eq('Fe2O3 + 3 CO -> 2 Fe + 3 CO2')}<br>What is the percentage atom economy for the production of iron?",
    [(100 * fe / tot, None), (100 * AR["Fe"] / tot, "counted one Fe instead of two"), (100 * fe / Mr("Fe2O3"), "left the carbon monoxide out of the total mass of reactants"), (100 * (tot - fe) / tot, "gave the percentage of waste")],
    3, "%", "Atom economy = (2 × 55.8)/(159.6 + 3 × 28.0) × 100 = 111.6/243.6 × 100 = 45.8%.", diff=1, space=False)

sal, asp = Mr("C7H6O3"), Mr("C9H8O4"); m, y = 6.30, 0.70
calc("C312-12", "3.1.2.5", f"Aspirin, {ce('C9H8O4')}, is made from 2-hydroxybenzoic acid, {ce('C7H6O3')}, using an excess of ethanoic anhydride.<br>{eq('C7H6O3 + C4H6O3 -> C9H8O4 + C2H4O2')}<br>The percentage yield of aspirin is 70.0%.<br>What mass of 2-hydroxybenzoic acid is needed to make 6.30 g of aspirin?",
    [(m / y / asp * sal, None), (m * y / asp * sal, "multiplied by the yield instead of dividing"), (m / asp * sal, "ignored the percentage yield"), (m / y, "gave the mass of aspirin for 100% yield, without converting to the acid")],
    3, "g", f"At 100% yield the mass of aspirin would be 6.30/0.700 = 9.00 g, which is 9.00/180.0 = 0.0500 mol. The equation is 1 : 1, so mass of acid = 0.0500 × 138.0 = 6.90 g.", diff=2)

NH, O = 40, 60; used = NH * 5 / 4
calc("C312-13", "3.1.2.5", f"A mixture of 40 {CM3} of ammonia and 60 {CM3} of oxygen reacts as completely as possible. All the substances are gases at the temperature used.<br>{eq('4 NH3(g) + 5 O2(g) -> 4 NO(g) + 6 H2O(g)')}<br>What is the total volume of gas at the end, measured at the same temperature and pressure?",
    [(NH + NH * 1.5 + O - used, None), (NH + O - used, "left out the steam"), (NH + NH * 1.5, "left out the oxygen that remains"), (O * 10 / 5, "took oxygen as the limiting reagent")],
    3, CM3, f"40 {CM3} of {ce('NH3')} needs 40 × 5/4 = 50 {CM3} of {ce('O2')}, so ammonia is limiting and 10 {CM3} of {ce('O2')} is left. NO = 40 {CM3}, {ce('H2O')} = 60 {CM3}. Total = 40 + 60 + 10 = 110 {CM3}.", diff=2)
CQ[-1]["options"] = [o.replace("50.0", "50") for o in CQ[-1]["options"]]

p, V, T = 101e3, 30.0e-3, 298; n = p * V / (R * T)
calc("C312-14", "3.1.2.5", f"Potassium superoxide, {ce('KO2')}, is used in breathing apparatus to produce oxygen.<br>{eq('4 KO2(s) + 2 H2O(g) -> 4 KOH(s) + 3 O2(g)')}<br>What mass of {ce('KO2')} is needed to produce 30.0 {DM3} of oxygen at 298 K and 101 kPa?<br>{R_TEXT}",
    [(n * 4 / 3 * Mr("KO2"), None), (n * Mr("KO2"), "used a 1 : 1 ratio"), (n * 3 / 4 * Mr("KO2"), "inverted the ratio"), (n * 4 / 3 * Mr("O2"), f"multiplied by the relative molecular mass of {ce('O2')} instead of {ce('KO2')}")],
    3, "g", f"<i>n</i>({ce('O2')}) = <i>pV</i>/<i>RT</i> = 101 000 × 0.0300/(8.31 × 298) = 1.22 mol. <i>n</i>({ce('KO2')}) = 1.22 × 4/3 = 1.63 mol. Mass = 1.63 × 71.1 = 116 g.", diff=2)

na, nb = 0.0500 * 0.300, 0.0280 * 0.200; f = Mr("CaCO3") * 100 / 1.00
calc("C312-15", "3.1.2.5", f"A 1.00 g indigestion tablet contains calcium carbonate. The tablet is added to 50.0 {CM3} of 0.300 {CONC} hydrochloric acid, an excess. The acid left over needs 28.0 {CM3} of 0.200 {CONC} sodium hydroxide solution for neutralisation. Nothing else in the tablet reacts.<br>{eq('CaCO3 + 2 HCl -> CaCl2 + H2O + CO2')}<br>What is the percentage by mass of calcium carbonate in the tablet?",
    [((na - nb) / 2 * f, None), ((na - nb) * f, "used a 1 : 1 ratio of acid to carbonate"), (nb / 2 * f, "used the acid left over instead of the acid that reacted"), (nb * f, "used the acid left over, and a 1 : 1 ratio")],
    3, "%", f"HCl added = 0.0150 mol; HCl left = 0.00560 mol; HCl reacted = 0.00940 mol. {ce('CaCO3')} = 0.00470 mol, with mass 0.00470 × 100.1 = 0.470 g, which is 47.0% of 1.00 g.", diff=3, space=False)

_M = 44.0 / 0.298 - 60.0; assert abs(_M - AR["Sr"]) < 0.15
word("C312-16", "3.1.2.5", f"A Group 2 carbonate, MCO<sub>3</sub>, loses 29.8% of its mass when it decomposes completely.<br>MCO<sub>3</sub>(s) → MO(s) + {ce('CO2')}(g)<br>What is the metal M?",
    ["magnesium", "calcium", "strontium", "barium"], "C",
    ["subtracted the mass of the carbonate ion twice", "used 28.0, for CO, as the relative molecular mass of the gas", None, "took the relative formula mass of the carbonate as the relative atomic mass of M"],
    f"The mass lost is {ce('CO2')}: 44.0 is 29.8% of <i>M</i><sub>r</sub>, so <i>M</i><sub>r</sub> = 44.0/0.298 = 147.7. <i>A</i><sub>r</sub> of M = 147.7 − 60.0 = 87.7, which is strontium.", kind="calc", diff=2, ordered=True)

word("C312-17", "3.1.2.5", f"Aqueous barium hydroxide, {ce('Ba(OH)2')}, is exactly neutralised by dilute sulfuric acid, {ce('H2SO4')}, and a white precipitate forms.<br>Which ionic equation represents the overall reaction?",
    [eq("H^+ + OH^- -> H2O"), eq("Ba^2+ + SO4^2- -> BaSO4"), eq("Ba^2+ + OH^- + H^+ + SO4^2- -> BaSO4 + H2O"), eq("Ba^2+ + 2 OH^- + 2 H^+ + SO4^2- -> BaSO4 + 2 H2O")], "D",
    ["left out the formation of the precipitate", "left out the neutralisation", f"used one hydroxide ion and one hydrogen ion, but {ce('Ba(OH)2')} and {ce('H2SO4')} each supply two", None],
    f"Both products, {ce('BaSO4')}(s) and {ce('H2O')}(l), form from ions, so there are no spectator ions: all four ions appear in the ionic equation.", diff=2, ordered=True)

# C312-18 dropped (too close to a real AQA question); replaced by C312-26. Don't reuse the id.
calc("C312-19", "3.1.2.5", f"Each reading of a burette has an uncertainty of ±0.05 {CM3}.<br>What is the smallest titre that has a percentage uncertainty of no more than 0.40%?",
    [(0.10 / 0.0040, None), (0.05 / 0.0040, "counted one burette reading instead of two"), (0.20 / 0.0040, f"took each reading's ±0.05 {CM3} as an uncertainty of 0.10 {CM3}, then doubled it"), (0.10 / 0.040, "converted 0.40% to 0.040 instead of 0.0040")],
    3, CM3, f"A titre is the difference between two readings, so its uncertainty is 2 × 0.05 = 0.10 {CM3}. 0.10/titre × 100 = 0.40, so the titre = 25.0 {CM3}.", kind="practical", diff=2)

_t = [23.15, 22.40, 22.75, 22.50]
calc("C312-20", "3.1.2.5", "The table shows the results of a titration." + table([["Titre / " + CM3] + [f"{t:.2f}" for t in _t]], ["", "Rough", "1", "2", "3"]) + "Which mean titre should be used in the calculation?",
    [((_t[1] + _t[3]) / 2, None), (sum(_t[1:]) / 3, "included titre 2, which isn't concordant with the others"), (sum(_t[2:]) / 2, "averaged the last two titres, which aren't concordant"), (sum(_t) / 4, "included the rough titre and titre 2")],
    4, CM3, f"Only concordant titres (within 0.10 {CM3} of each other) are used: 22.40 and 22.50. Mean = 22.45 {CM3}.", kind="practical", diff=1, step=0.05)

# ------------------------------------------------------------------ added after the first review, to cover what the set missed
M = 1.65 / 0.0125; assert abs(Mr("C6H12O3") - M) < 0.01 and abs(Mr("C7H16O2") - M) < 0.01
for _e, _pc in (("C", 54.5), ("H", 9.1), ("O", 36.4)): assert abs(100 * AR[_e] * parse("C2H4O")[0][_e] / Mr("C2H4O") - _pc) < 0.06
assert abs((54.5 / 12) / (36.4 / 32) - 4) < 0.02
word("C312-21", "3.1.2.4", "A compound contains 54.5% carbon, 9.1% hydrogen and 36.4% oxygen by mass. A 0.0125 mol sample of the compound has a mass of 1.65 g.<br>What is the molecular formula of the compound?",
    [ce("C2H4O"), ce("C4H8O"), ce("C6H12O3"), ce("C7H16O2")], "C",
    ["gave the empirical formula", f"divided the percentage of oxygen by 32.0, for {ce('O2')}, and didn't use the relative molecular mass", None, "has the right relative molecular mass, but not the right percentages"],
    f"C : H : O = 54.5/12.0 : 9.1/1.0 : 36.4/16.0 = 4.54 : 9.1 : 2.28 = 2 : 4 : 1, so the empirical formula is {ce('C2H4O')} (44.0). <i>M</i><sub>r</sub> = 1.65/0.0125 = 132 = 3 × 44.0, so the molecular formula is {ce('C6H12O3')}.", kind="calc", diff=2, ordered=False)

nMg, nAcid = 1.20 / AR["Mg"], 0.0500 * 1.50; assert nAcid / 2 < nMg
v = lambda k: k * R * 298 / 100e3 * 1e6
calc("C312-22", "3.1.2.5", f"A 1.20 g sample of magnesium is added to 50.0 {CM3} of 1.50 {CONC} hydrochloric acid.<br>{eq('Mg(s) + 2 HCl(aq) -> MgCl2(aq) + H2(g)')}<br>What is the maximum volume of hydrogen, in {CM3}, that can form at 298 K and 100 kPa?<br>{R_TEXT}",
    [(v(nAcid / 2), None), (v(nMg), "took magnesium as the limiting reagent"), (v(nAcid), "used a 1 : 1 ratio of acid to hydrogen"), (v(nMg / 2), "took magnesium as the limiting reagent, and halved the amount")],
    3, CM3, f"Mg = 1.20/24.3 = 0.0494 mol and HCl = 0.0750 mol. 0.0494 mol of Mg would need 0.0988 mol of HCl, so the acid is limiting. {ce('H2')} = 0.0750/2 = 0.0375 mol. <i>V</i> = <i>nRT</i>/<i>p</i> = 0.0375 × 8.31 × 298/100 000 = 9.29 × 10<sup>−4</sup> m<sup>3</sup> = 929 {CM3}.", diff=3)

_full = eq("2 Ca3(PO4)2 + 6 SiO2 + 10 C -> 6 CaSiO3 + 10 CO + P4")
_o = parse("Ca3(PO4)2")[0]["O"]
calc("C312-23", "3.1.2.5", f"Phosphorus is made by heating calcium phosphate with silicon dioxide and carbon. The equation below is not balanced.<br>{ce('Ca3(PO4)2')} + {ce('SiO2')} + C → {ce('CaSiO3')} + CO + {ce('P4')}<br>How many moles of CO form for each mole of {ce('P4')}?",
    [(10, None), (5, f"balanced the equation for one {ce('Ca3(PO4)2')}, which gives only half a {ce('P4')}"), (_o, f"counted the oxygen atoms in one {ce('Ca3(PO4)2')}"), (2 * _o, f"assumed that all the oxygen in the phosphate becomes CO, and forgot the oxygen in {ce('CaSiO3')}")],
    2, "", f"{ce('P4')} needs 2{ce('Ca3(PO4)2')}. The six Ca atoms form 6{ce('CaSiO3')}, so 6{ce('SiO2')} are needed. Oxygen: 16 + 12 = 18 + 10, so 10CO. {_full}", diff=3)
CQ[-1]["options"] = [str(v) for v in (5, _o, 10, 2 * _o)]; assert [5, _o, 10, 2 * _o] == [5, 8, 10, 16]

c = 1.48 / Mr("Ca(OH)2"); t = lambda conc, k: conc * 25.0 * k / 0.0500
calc("C312-24", "3.1.2.5", f"A solution of calcium hydroxide contains 1.48 g dm<sup>−3</sup> of {ce('Ca(OH)2')}.<br>What volume of 0.0500 {CONC} hydrochloric acid neutralises 25.0 {CM3} of this solution?",
    [(t(c, 2), None), (t(c, 1), f"used a 1 : 1 ratio of acid to {ce('Ca(OH)2')}"), (t(c, 0.5), "inverted the 1 : 2 ratio"), (t(1.48 / 57.1, 2), "used 57.1 as the relative formula mass, counting only one OH")],
    3, CM3, f"Concentration of {ce('Ca(OH)2')} = 1.48/74.1 = 0.01997 {CONC}. Amount in 25.0 {CM3} = 4.99 × 10<sup>−4</sup> mol, which needs 2 × 4.99 × 10<sup>−4</sup> = 9.99 × 10<sup>−4</sup> mol of HCl. Volume = 9.99 × 10<sup>−4</sup>/0.0500 = 0.0200 {DM3} = 20.0 {CM3}.", diff=2)
assert abs(parse("CaOH")[0]["O"] * 17 + 40.1 - 57.1) < 1e-9

ae, y = 0.450, 0.800
calc("C312-25", "3.1.2.5", "A product is made with an atom economy of 45.0% and a percentage yield of 80.0%. The reactants are mixed in exactly the ratio shown by the equation.<br>For each 1.00 kg of product collected, what mass of the reactants is not collected as product?",
    [(1 / (ae * y) - 1, None), (1 / ae - 1, "ignored the percentage yield"), (1 / y - 1, "ignored the atom economy"), (1 / (ae * y), "gave the total mass of reactants")],
    3, "kg", "Only 0.450 × 0.800 = 0.360 of the mass of reactants becomes product collected. Reactants needed = 1.00/0.360 = 2.78 kg, so 2.78 − 1.00 = 1.78 kg is not collected as product.", diff=3)

word("C312-26", "3.1.2.5", f"A student dissolves a weighed solid in distilled water in a beaker, and transfers the solution to a volumetric flask to make 250 {CM3} of a standard solution.<br>Which mistake makes the concentration of the solution lower than the calculated value?",
    ["The beaker is not rinsed into the flask after the solution is transferred.", "The flask is still wet with distilled water when the solution is transferred.",
     "The flask is filled until the top of the meniscus is level with the line.", "The solution is still warm when it is made up to the line, and then cools."], "A",
    [None, "water is added to the flask anyway, so this makes no difference", "the volume is less than 250 cm<sup>3</sup>, so the concentration is too high", "the solution contracts as it cools, so its volume is too small and its concentration too high"],
    "Some of the dissolved solid stays in the beaker, so the flask contains less solute than calculated. Rinsing the beaker and adding the washings to the flask avoids this.", kind="practical", diff=2)
