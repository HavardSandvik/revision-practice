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

## Notes for future calibration
- Calibrate checkers on real AQA questions with known keys before trusting them on a new topic: ask both blind solvers
  to answer 30–40 real questions on that topic and record their scores here. Keep the real questions out of the repo
  (they are AQA's material); record only the scores and what was learnt.
- Reviewers rate strictly: most items written as "challenging" come back as "exam level". Aim higher than feels natural.
