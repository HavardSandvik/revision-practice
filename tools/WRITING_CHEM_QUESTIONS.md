# Writing and checking A-level Chemistry questions

The Chemistry tab covers AQA A-level Chemistry (7405). The rules on level, distractors, repeats and honesty in `tools/WRITING_PHYSICS_QUESTIONS.md` (sections 2, 3, 5 and 8) apply here too. This file covers what is different. Read `tools/checks/chem_calibration.md` for AQA's style.

## Where things are

| What | Where |
|---|---|
| Topics (one tile per third-level heading, e.g. 3.1.2) and the fourth-level headings each must cover | `tools/chem_spec.py` |
| Relative atomic masses, formula parser, `Mr`, balance check, equation display, data booklet panel | `tools/chem_data.py` |
| Build and question helpers | `tools/chem_questions.py` → `chem-questions.js`, `chem-spec.js`, `chem-book.js` |
| Questions, one file per topic | `tools/cq_312.py` and so on |
| Difficulty ratings from review, which override the author's | `tools/chem_difficulty.json` |
| Site test | `tools/checks/tests/test_chem.py` |

## Rules

- **Original questions only.** Don't copy or lightly reword a real AQA question. Keep AQA text out of the repo.
- **About 16 questions or more per topic**, at least 4 of them exam level, covering every fourth-level heading. Add the topic's headings to `PARTS` in `chem_spec.py`; the build warns about gaps.
- **Data as in the exam.** The booklet has no constants or equations. Give R or L in the stem when needed, with `{R_TEXT}` or `{L_TEXT}`. Don't give relative atomic masses; they are in the booklet.
- **Every equation goes through `eq()`**, which fails unless atoms and charge balance. For an option that is deliberately unbalanced, pass `balanced=False`. An equation with an unknown metal M has to be typed by hand.
- **Every relative mass comes from `Mr()` or `AR`.** Never type one.
- **Every numeric option is computed from its mistake.** `calc()` takes (value, note) pairs; the note is `None` for the key. Never type a distractor's value.
- **Real behaviour.** Masses, yields, colours, states and conditions must be true of the real substances, and named as AQA names them (IUPAC names; "sulfur", "ethanoic").

## Helpers

- `ce("Ca(OH)2")`, `ce("SO4^2-(aq)")`, `ce("CuSO4.5H2O")`: a formula with its subscripts, charge and state.
- `eq("MnO4^- + 5 Fe^2+ + 8 H^+ -> Mn^2+ + 5 Fe^3+ + 4 H2O")`: an equation. Put spaces around `+` and `->`; use `<=>` for an equilibrium.
- `calc(id, part, stem, pairs, sig, unit, solution, diff=2, std=False)`: numeric. `std=True` shows every option in standard form.
- `word(id, part, stem, options, "B", notes, solution, diff=2, ordered=False)`: worded. The build may move the key to balance A–D unless `ordered=True`.
- `table(rows, head)`: a small data table. `CM3`, `DM3` and `CONC` are units.
- **IDs:** `C` + topic digits + `-` + number, e.g. `C312-07`. Never reuse a dropped id.

## Checking (every new or changed question)

1. Build: `python3 tools/chem_questions.py`. It also warns if a worded key is much longer than the other options.
2. Render and look: `python3 tools/checks/figs.py ROUND --ids ...`. Look at every question, not only those with figures, because formulae can display wrongly.
3. Export: `python3 tools/checks/export.py ROUND --course chem --sub 3.1.2` (or `--ids`, `--file cq_312.py`).
4. Run a blind solver on `blind.md`, a second one on the screenshots (it also checks the display), and an examiner on `keyed.md`, with the prompts in `tools/checks/PROMPTS.md` changed to AQA A-level Chemistry (7405). The examiner also checks that the chemistry is true of the real substances.
5. `python3 tools/checks/compare.py ROUND solver1.json solver2.json`; settle every disagreement and flag, and apply the examiner's fixes.
6. Export the changed questions as a new round and repeat steps 2–5.
7. Copy the examiner's ratings into `tools/chem_difficulty.json`, rebuild, run `python3 tools/checks/run_tests.py`, and bump `?v=` in `index.html`.
8. Build the review page: `python3 tools/checks/review_page.py ROUND --course chem --sub 3.1.2 --reviews ... --solvers ...`.

## Still to build

- Drawn structures (skeletal and displayed), generated from one machine-readable form so that the drawing, name and formula can't disagree. Needed before the first organic topic. Validate the blind solvers on real questions with structures first.
- Energy profiles, Maxwell–Boltzmann curves, pH curves, and infrared, mass and NMR spectra.
