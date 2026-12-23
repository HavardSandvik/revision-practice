# Calibration notes: how AQA writes its multiple-choice questions

## Checker validation on 36 real AQA 3.4 MCQs (keys from AQA mark schemes via PMT)
- Solver A (plain solve): 36/36 correct. Low confidence only on V14 (take-off speed estimate).
- Solver B (examiner, ambiguity hunt): 35/36. Wrong on V14 (estimate), and flagged it as ambiguous.
  Also raised weak alternative readings on V15 (displacement vs horizontal distance) and V34 (stiffness estimate).
- Conclusion: blind checkers are reliable on calculation and conceptual items. Estimation items are the
  weak spot: keep estimate options ≥ factor 10 apart, and state assumptions.

## AQA style observations (Paper 1/2 MCQ, 3.4)
- Always 4 options A–D, numeric options in ascending order, g = 9.81.
- Mostly 1–3 steps; ~1 min each. Mix: calculations (~55%), concepts/statements (~25%), graphs (~10%),
  estimates and units (~10%).
- "Which row" two-part answers common (e.g. magnitude + direction, before/after).
- Distractors: missing factor 2 or ½, sin/cos swap, squared vs not, sign/direction, unit prefix slips,
  using g or not (scale reading), forgetting rebound adds momentum change.
- Third-law pairs, couples, vectors vs scalars, base units recur.

## Round 2 calibration (3.1, 3.3, 3.5), Dec 2026
- Checker validation on 40 real AQA questions (17 electricity, 20 waves, 3 units): 40/40 and 40/40.
- AQA style: electrons-passing (e = 1.60e-19), power/pd ratios, resistivity with volume/area given, emf/internal resistance,
  potential dividers with LDR/thermistor, superconductivity facts, Kirchhoff as conservation of charge; waves: harmonics
  with tension scaling, phase/path difference in rad, pulse length, laser wave counting, gratings (orders, max number),
  single-slit width/brightness, fibre cladding and modal dispersion, Young's fringes with "ten fringes" counting.
- Units: prefix ordering, base units rows. Estimation: options a factor of 10–100 apart.

## Round 3 calibration (3.2 Particles and radiation), Dec 2026
- Checker validation on 49 real AQA MCQs with mark-scheme keys (PMT topic sets: 31 particles, 18 EM radiation and quantum
  phenomena; one waves question in the set left out), solved from page images: solver A 49/49, solver B 49/49.
  Medium-confidence calls only where the answer depends on reading a figure by eye: an emission-spectrum pattern drawn
  roughly to scale, a p–λ curve shape, and whether a neutral π0 "feels" the electromagnetic force (AQA treats it as not).
  Lessons: spectrum-pattern and curve-shape options must differ clearly; avoid questions that hinge on the π0/EM convention.
- AQA style (particles): specific charge of ions, with sign (gain/lose n electrons); counting baryons, leptons, hadrons,
  up/down quarks in an atom or nucleus; α/β− decay series (how many α, final nucleon number); strong force at 0.5 fm,
  ~1–3 fm, >3 fm (which row); exchange particles; possible / impossible decays checked by charge, baryon number,
  lepton number, strangeness; quark composition of an unknown particle in a strong interaction; strange particles made
  by the strong and decaying by the weak interaction; Feynman diagrams of β±, electron capture, with W± identity and
  quark structure; annihilation to the minimum number of photons, then photon wavelength; neutron decay products.
- AQA style (quantum): Ek after an electron excites an atom; photon frequencies from transitions on an energy-level
  diagram; Ek(max)–f graphs for a different work function (graph options); work function from photon energy and
  maximum speed; fluorescent tube (mercury emits UV, coating emits visible); de Broglie comparisons (same speed, muon vs
  electron; λ when Ek ×4); light intensity doubled (Ek(max) unchanged, rate doubles); evidence for wave nature
  (electron diffraction); "kinetic energy of each must be less than" style statements.

## Round 4 calibration (Year 13: 3.6, 3.7, 3.8, and option 3.12), Dec 2026
- Checker validation on 75 real AQA MCQs (Paper 2, 2021–2023, mark-scheme keys): solver A 75/75, solver B 75/75.
- AQA style (3.6–3.8): short stems, one or two steps, clean numbers and one slip per distractor. Ratios and "which row"
  pairs are common; so are symbols-only answers (a potential or an orbit energy in terms of G, M, m, r), graph choice or
  graph reading, and changes when two quantities are altered together.
- There are no real MCQs on 3.12: AQA examines the options with written questions in Paper 3 Section B. The multiple-choice
  questions here test the same spec points, but their level couldn't be calibrated against real ones.
- Reviewers rated the first draft easier than AQA, above all where a sub-topic is mostly facts. Extra two-step questions
  were added afterwards. In the second round 19 of 154 new or changed questions needed another fix, and one of 20 in the third.
- Faults that recurred: a key that was the longest option or carried its own reason; options repeating a question from
  another section (photoelectric effect, de Broglie wavelength and decay series also occur in 3.2); and stems that gave a constant the student should derive.

## Round 5: blind comparison of the whole bank with real papers, Dec 2026
- Method: all 1,111 bank questions mixed, unlabelled, with 140 real AQA MCQs (Papers 1 and 2, 2018, 2022, 2023; each seen by
  three raters). Twelve raters solved each question and estimated the percentage of students who would get it right. Ten more
  real questions with their true percentages were given as a scale.
- Raters against AQA's published results (2018 examiner reports give the percentage for every MCQ): correlation 0.60 on 40
  questions. They were 8 points too optimistic (67 against 59), with a typical error of 13 points. Named "easiest" questions
  averaged 79, named "hardest" 55. So use the estimates to compare groups, not to judge single questions.
- Estimated percentage correct: real AQA 68; bank 72. Bank by our rating: warm-up 80, exam level 67, challenging 54.
- All raters' answers matched the key on all bank questions.
- Where the bank differs from AQA: fewer questions with figures (14% against 27%), and its graph questions are easier (73
  against 59); less ratio and symbolic work (11% against 19%); more pure recall (18% against 12%); shorter stems (median 26
  words against 36); 3.12 reads least like AQA (half of its questions rated less than a full match).
- Giveaway to avoid: in worded questions the key is more than 1.3 times as long as any other option in 33 bank questions (9%),
  12 of them in 3.5, and in none of the 27 comparable real ones. Fixed afterwards: 35 questions reworded, by shortening the
  key or filling out the wrong options (two keep "virtual photon", AQA's term). Check this ratio in every new batch.
- Real MCQs carry 50 of the 250 marks at A-level; the rest is written work, which this bank doesn't practise.

## Round 6: graph and ratio questions (`tools/pq_graphs.py`), Dec 2026
- 89 questions added to close the gap found in Round 5. Three review rounds; the blind solvers matched the key on every question.
- Reviewers rate 61 as typical AQA and 24 as the harder end. The first round was mostly "read the graph, then calculate";
  AQA's harder graph questions more often ask for a choice between graph shapes or link two graphs, so 11 of those were added.
- Faults that recurred: repeats of an existing question with a graph added; a key equal to a ratio given in the stem; a
  common mistake that gives a value too close to the key to tell apart on the graph; and an answer read straight off a labelled gridline.
- In a figure's hidden text description, a few sample points can misstate a curve. Describe the shape in words (`_say`).

## Notes for future calibration
- Calibrate checkers on real AQA questions with known keys before trusting them on a new topic: ask both blind solvers
  to answer 30–40 real questions on that topic and record their scores here. Keep the real questions out of the repo
  (they are AQA's material); record only the scores and what was learnt.
- Reviewers rate strictly: most items written as "challenging" come back as "exam level". Aim higher than feels natural.
