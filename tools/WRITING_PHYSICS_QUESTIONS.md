# Writing A-level Physics MCQs for the revision site

Guide for writing and checking multiple-choice questions for the A-level Physics tab of `HavardSandvik/revision-practice` (formerly `admissions-test-practice`). It is aimed at AQA A-level Physics (7408). Follow every step. The checks matter as much as the writing.

## Where things are

| What | Where |
|---|---|
| This guide | `tools/WRITING_PHYSICS_QUESTIONS.md` |
| Spec codes and sub-topic titles | `tools/physics_spec.py` |
| Build script, helpers (`num`, `txt`, `graph`), all 3.4 questions | `tools/physics_questions.py` |
| Other sections: one file each, e.g. 3.5 in `pq_35.py`; the harder additions in `pq_hard.py` | `tools/pq_*.py` |
| Diagram helpers (circuits, rays, waves, mechanics figures, `mini_graph`) | `tools/diagrams.py` |
| Reviewer difficulty ratings, which override the author's | `tools/physics_difficulty.json` |
| Checking scripts, agent prompts, calibration notes, site tests | `tools/checks/` (see section 6) |
| Generated files: never edit by hand | `physics-questions.js`, `physics-spec.js` |

## 1. What a question is

- **Spec coverage.** Tie every question to exactly one AQA 7408 sub-topic, using the spec code, e.g. `3.5.1.4` (codes are in `tools/physics_spec.py`).
  - Stay within that sub-topic's spec wording.
  - Year 12 sections must use no Year 13 content: no circular motion, SHM, capacitors, fields or thermal physics.
  - Don't test anything the spec only asks students to know qualitatively as a calculation. For example, the width of a single-slit central maximum is qualitative unless the stem gives the relationship.
- **Format.** Four options, A–D, in AQA's style.
  - Numeric options in ascending order.
  - Units written AQA-style: m s⁻¹, kg m⁻³.
  - Answers to sensible significant figures.
- **Constants.** Use the data-booklet values: g = 9.81, e = 1.60 × 10⁻¹⁹ C, c = 3.00 × 10⁸ m s⁻¹, h = 6.63 × 10⁻³⁴ J s.
  - Don't restate booklet constants in the stem; the app has a data-booklet panel.
  - Do give material data such as resistivity, density or refractive index.
- **Length and tone.** Keep stems short and neutral. Write for a 17-year-old.

## 2. Level

Rate every question:

| Rating | Meaning |
|---|---|
| 1, warm-up | Easier than a typical AQA MCQ: one step, recall, direct substitution |
| 2, exam level | A typical AQA Paper 1/2 Section B multiple-choice question |
| 3, challenging | The harder end of AQA MCQs: multi-step, combining ideas, or reading off a graph and then calculating |

- **Mix per sub-topic** (about 16 questions): about 4–5 warm-up, 7–8 exam level and 3–4 challenging. Warm-ups are served first to build confidence, but a topic can only go green on exam-level evidence.
- **At least 4 exam-level or challenging questions in every sub-topic.** The app's green rating needs evidence on exam-level questions; with fewer it becomes hard to reach. The build warns about sub-topics below 4.
- **Calibrate against real AQA questions** (past papers, e.g. via Physics & Maths Tutor) before writing.
- **Expect reviewers to rate lower.** Questions intended as challenging are often rated "standard AQA fare" by reviewers, so aim higher than feels natural:
  - multi-step chains;
  - two ideas combined, e.g. a graph reading plus a circuit;
  - an unfamiliar context with familiar physics;
  - "which row" questions where both parts must be right.
- **Estimation questions:**
  - Options should be powers of ten a factor of 100 apart.
  - The expected estimate must sit clearly nearest one option, not near the halfway point on the log scale.
  - Avoid data a student can't reasonably estimate.

## 3. Distractors

- **Every wrong option comes from a named, realistic student mistake.** Write the mistake as a short note (shown to the student after a wrong answer). Examples:
  - "used the diameter as the radius";
  - "forgot to convert mA";
  - "took the period as 1.5 s".
- **For numeric questions, compute each distractor from its mistake in code** and assert that it matches. Many hand-written notes turned out not to produce their option's value.
- **Exactly one defensible answer.** Watch for:
  - a distractor that is literally true ("decreases towards zero");
  - an equivalent form of the key (7π/6 against 5π/6);
  - a definition that also fits another quantity ("power per unit current" is also emf).
- **No giveaways.** Avoid:
  - the key being longest or most detailed;
  - working shown inside an option;
  - impossible values, e.g. a refractive index below 1 or a probability above 1;
  - mixed notation where only the key differs (e.g. 2700 among standard-form values);
  - a figure that shows the answer (e.g. drawing the refracted ray when the angle is asked).
- **Spread of numeric options.** Every option must be more than 3% from the key. The key must be the exact correctly rounded value, rounding half up (not banker's rounding).
- **Answer letters.** Balance them across each sub-topic (roughly equal A/B/C/D), and avoid runs of the same letter.

## 4. Diagrams and graphs

- **When to draw.** Add a figure wherever AQA would draw one: circuits, ray diagrams, stationary waves, wave graphs, I–V characteristics, force diagrams. Purely worded questions are fine where AQA uses words.
- **Draw from the question's own numbers** (SVG). Give every figure a text description (`<desc>`) that is complete enough for a blind solver: graph coordinates, labelled points and labels.
- **Circuits:**
  - The battery's long plate is +.
  - Check that diode direction against conventional current matches the text (forward or reverse bias).
  - Ammeters go in series and voltmeters in parallel.
  - Check that no wire shorts the supply.
  - Junction dots go where wires join.
- **Graphs:**
  - Required readings should fall on gridlines or labelled points.
  - Labels must not overlap lines, error bars or tick labels.
  - Curves should be physically realistic; a filament lamp I–V curve is near-linear at the origin, then flattens.
  - If several questions use the same curve, use different readings.
- **Render every figure and look at it** before review.

## 5. Avoid repeats

- **Before writing, read the stems of every existing question in the same section.** A new question must not repeat an existing idea with similar numbers, wording or context. This is the commonest reason questions were rejected.
- **Vary the contexts and the numbers.** Don't reuse the same data across sections, e.g. the same aluminium and copper resistivities or the same 680 Hz / 340 m s⁻¹ pair.

## 6. Checks before anything ships

Pick a round name (e.g. `r1-3.2`); every check writes into `tools/checks/out/ROUND/`, which is not committed. The agent prompts for steps 3–5 are in `tools/checks/PROMPTS.md`: use them as written.

1. **Build checks in code.** `python3 tools/physics_questions.py` fails if any of these breaks:
   - each numeric key is recomputed, and the shown answer equals the correctly rounded value;
   - all distractors are more than 3% from the key;
   - `wrongvals` asserts that each distractor matches its mistake;
   - every wrong option has a note, and ids are unique.

   It also prints the answer-letter balance and difficulty mix per section, and warns about sub-topics with fewer than 4 exam-level questions. Search your file for "..." left in notes.
2. **Render the diagrams and look at every contact sheet:** `python3 tools/checks/figs.py ROUND --prefix P32` (or `--ids ...`).
3. **Export the questions:** `python3 tools/checks/export.py ROUND --file pq_32.py` (or `--ids`, `--sub`, `--section`). This writes `blind.md`, `keyed.md`, `key.json` and `bank_stems.md`. It warns if a figure has no text description.
4. **Run two independent blind solvers** on `blind.md`, then `python3 tools/checks/compare.py ROUND solver1.json solver2.json`. Investigate every disagreement with the key and every flag.
5. **Run one image-based solver and diagram review** on `out/ROUND/figs/`.
6. **Run one fault-finding examiner review** on `keyed.md` and `bank_stems.md`.
7. **Apply the fixes, then repeat steps 3–6 as a new round for every new or changed question.** Replacements need checking too: about a third of them failed again.
8. **Use the reviewer's difficulty ratings** in the app, not the author's: copy them into `tools/physics_difficulty.json` and rebuild.
9. **Run the site tests:** `python3 tools/checks/run_tests.py`. This needs `pip install playwright pillow` and a Chrome or Chromium (set `CHROME=/path` if it isn't found). It installs a local KaTeX copy with npm and blocks Firebase and other outside requests.
10. **Build the review page for the owner:** `python3 tools/checks/review_page.py ROUND --file pq_32.py --reviews review1.json review2.json --solvers solver1.json solver2.json --figs fig.json --title "..." --summary summary.html`. Write `summary.html` first: a short table of the checks run and their results, plus an honest note on level. Then publish `out/ROUND/review.html`. Bump `?v=` in `index.html`, then commit on a branch and open a PR.

## 7. How the code works

- **IDs:** `P` + section digits + `-` + sub-topic position + two-digit number. For example, `P35-412` is section 3.5, its 4th sub-topic (3.5.1.4), question 12. The option 3.12 is in `pq_3x12.py`, with ids `P312-` + position 1–15 + two digits (`P312-1305` is 3.12.3.3, question 5). Never reuse an id; if a question is dropped, leave its id unused.
- **New section:** create `tools/pq_32.py`. Every `tools/pq_*.py` is run by `physics_questions.py` in name order, in its namespace, so the helpers below are available without importing. Start the file with `import diagrams as D` and set `S = "3.2.1.1"` before each sub-topic's questions.
- **Numeric question:** `num(id, S, stem, [four values in SI, ascending], correct_value, sig_figs, unit_latex, [note per option, None for the key], solution, kind="calc", diff=2, wrongvals={index: value from that mistake})`. The build finds the key from `correct_value`. Units: see the `U` dict, or pass LaTeX such as `r"\text{ V}"`.
- **Worded question:** `txt(id, S, stem, [four options], "B", [notes], solution, kind="concept", diff=2, ordered=False)`. The build may move the key to another letter to balance A–D. Set `ordered=True` when the options have a natural order (numbers, "which row" tables, graph options) and must stay put.
- **Short forms (used for all of 3.6–3.8 and 3.12, preferred for new questions):** `calc(id, stem, correct, sig_figs, "m s-1", [(value, "mistake"), ...three], solution, diff=2)` and `word(id, stem, key, [(option, "mistake"), ...three], solution, diff=2, pos=None)`. Both take the sub-topic from `S` and pair each wrong option with its mistake; `calc` sorts the options. For `word`, set `pos="B"` (the key's letter) when the options have a natural order. In stems and solutions `~4.0e-7 m s-1~` becomes a LaTeX quantity. `curve(f, a, b, n)` makes a graph segment.
- **Shared names:** the files run in one namespace, so a name set in `pq_36.py` (such as `R_`, `k_`, `NA_`, `G_`) is available in the later files. Names that start with an underscore (`_g`, `_n`) are removed after each file, so use those for working values: they can't change another file's figures.
- **Data booklet:** the equations students see are in `BOOK` in `tools.js`. A new section needs its table there, checked against the AQA booklet, and the calculator must have the functions it needs.
- **Order-of-magnitude question:** `est(...)` in `pq_31.py` takes powers of ten and writes the notes itself.
- **Graphs:** `graph(segments, xlabel, ylabel, xmax, ymax, xticks, yticks, labels=[(x, y, "P")], points=[(x, y)], dashed=(i,), ymin=, xmin=, ebars=)`. Small sketch graphs for graph-shaped options use `D.mini_graph(segments, xlabel, ylabel, xmid=..., zero_mid=...)`. Both write the text description themselves.
- **Circuits:** `D.circuit(parts, w, h, desc=...)`, where each part is `(kind, x1, y1, x2, y2, label)`. Kinds include `res`, `var`, `therm`, `ldr`, `cell`, `batt`, `lamp`, `A`, `V`, `diode` and `switch`, plus `("wire", ...)`, `("dot", x, y)` and `("text", x, y, s)`. The battery's long plate (+) is at the first end. A diode points from its first end to its second. Always write `desc`.
- **Other figures:** see the functions in `tools/diagrams.py` (rays, glass blocks, stationary and longitudinal waves, slopes, beams, pulleys and so on). Each takes a `desc`.
- **Keep the computation next to the question:** define the numbers as Python variables, compute the key and the distractors from them, and add `assert`s for anything a reader might doubt.

## 8. Lessons from earlier rounds

- Hand-written distractor notes often didn't match their values. Compute them in code.
- Questions intended as challenging were mostly rated exam level, and the first full bank was judged easier than AQA papers.
- Replacements written in a hurry repeated existing questions. Check against the whole bank every time.
- Figures went wrong in subtle ways:
  - a diode drawn the wrong way round;
  - a wire that shorted the battery;
  - a figure that gave away the answer;
  - labelled points missing from the text description.
- Rounding: 0.225 stored as a binary float rounds down to 0.22. Pick values that aren't on a rounding boundary, or pass exact decimals.
