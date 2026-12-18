# Writing and checking Statistics questions

The Statistics tab covers a first-year university course on statistics with R. Read `tools/checks/stats_calibration.md` for the level and the house conventions.

## Where things are

| What | Where |
|---|---|
| Sections and sub-topics | `tools/stats_spec.py` |
| Questions, one file per section | `tools/sq_1.py` … `tools/sq_5.py` |
| Build: checks, key balancing, output | `tools/stats_questions.py` → `stats-questions.js`, `stats-spec.js` |
| R runner and output cache | `tools/stats_r.py`, `tools/stats_r_out.json` |
| Difficulty ratings from review | `tools/stats_difficulty.json` (overrides the `diff=` in the source) |
| Exports for reviewers | `python3 tools/checks/export.py ROUND --course stats --section S2` |
| Site test | `tools/checks/tests/test_stats.py` |

## Rules

- **Original material only.** Don't copy text or datasets from the course booklet or any textbook. Use synthetic data made in R with a fixed seed, in a biological context, and don't name the university, module or staff.
- **Real R output.** Show output with `R(key, setup, show, vals)` and `rout(out, cmd)`; never type output by hand. Read the numbers a question depends on back through `vals` and `assert` what the question needs (e.g. `p < 0.05`). If a seed gives the wrong outcome, search seeds in R and change it. `rout(..., prompt=False)` shows a script without `>`/`+` prompts.
- **Computed options.** Numeric questions use `nv()`: each option is a value computed from its named mistake. Never type a distractor value.
- **One defensible answer.** Wrong options must be wrong under any reasonable reading, and each must carry a short note saying what mistake it represents.
- **IDs:** `ST<section>-<sub><nn>`, e.g. `ST3-405` is the 5th question of S3.4. Never reuse a deleted id.
- Each sub-topic needs at least 1 warm-up (`diff=1`) and 4 exam-level (`diff` 2 or 3) questions; the build warns otherwise.

## Checking (every new or changed question)

1. Build: `python3 tools/stats_questions.py`.
2. Export: `python3 tools/checks/export.py ROUND --course stats --ids ST3-411,ST3-412` (or `--section`, `--sub`, `--file sq_3.py`).
3. Run two blind solvers and an examiner as separate agents, with the prompts in `tools/checks/PROMPTS.md`, changed for this course: the solver is "a strong first-year university biology student, closed book, calculator only, python as a calculator only (no R)"; the examiner is "a university statistics lecturer" who reads `stats_calibration.md` and may run R to verify claims.
4. `python3 tools/checks/compare.py ROUND solver1.json solver2.json`; fix every disagreement, flag and examiner fix/reject.
5. Re-export the changed questions as a new round and repeat 3–4 once.
6. Record the examiner's difficulty ratings in `tools/stats_difficulty.json`, rebuild, run `python3 tools/checks/run_tests.py`, and bump `?v=` in `index.html`.
