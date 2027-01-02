# Revision Practice: notes for Claude sessions

- Static GitHub Pages site (https://havardsandvik.github.io/revision-practice/), no build step. See README.md.
- **Writing or changing A-level Physics questions: follow `tools/WRITING_PHYSICS_QUESTIONS.md` in full**, including the review steps.
  It starts with a map of where everything is. The checking scripts, agent prompts and calibration notes are in `tools/checks/`;
  site tests run with `python3 tools/checks/run_tests.py`.
- **Writing or changing Statistics questions: follow `tools/WRITING_STATS_QUESTIONS.md`.**
- **Writing or changing A-level Chemistry questions: follow `tools/WRITING_CHEM_QUESTIONS.md`.**
- Never hand-edit the generated `questions.js`, `physics-questions.js`, `physics-spec.js`, `stats-questions.js`, `stats-spec.js`, `chem-questions.js`, `chem-spec.js` or `chem-book.js`. Edit the Python in `tools/`, then rebuild:
  `pip install sympy networkx && python3 tools/questions.py && python3 tools/physics_questions.py && python3 tools/stats_questions.py && python3 tools/chem_questions.py`
- Progress sync tests: `node tools/progress_test.js`.
- When the app changes, bump the `?v=` asset version in `index.html`.
- Work on a branch and open a PR for the owner to review; merge only when the owner asks.
