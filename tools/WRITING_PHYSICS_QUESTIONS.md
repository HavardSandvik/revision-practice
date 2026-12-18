# Writing A-level Physics MCQs for the revision site

Guide for writing and checking multiple-choice questions for the A-level Physics tab of `HavardSandvik/revision-practice` (formerly `admissions-test-practice`). It is aimed at AQA A-level Physics (7408). Follow every step. The checks matter as much as the writing.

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

1. **Build checks in code** (`tools/physics_questions.py` and the `pq_*.py` files):
   - Each numeric key is recomputed.
   - The shown answer equals the correctly rounded value.
   - All distractors are more than 3% from the key.
   - `wrongvals` asserts that each distractor matches its mistake.
   - Every wrong option has a note.
   - No "..." placeholders remain.
2. **Render the diagrams** and inspect them as contact sheets.
3. **Two independent blind solvers** (text only, with figure descriptions, no key) answer every question and flag ambiguity. Investigate every disagreement with the key and every flag.
4. **One image-based solver** answers the figure questions from screenshots alone, and also reviews the drawings as an examiner would.
5. **One fault-finding examiner review**, given the key, solutions, distractor notes and calibration notes:
   - recompute every number;
   - check there is exactly one answer and the spec fits;
   - check each distractor matches its note;
   - check for repeats against the whole bank's stems;
   - rate difficulty 1/2/3 honestly.
6. **Apply the fixes, then re-run steps 3 and 5 on every new or changed question.** Replacements need checking too: about a third of them failed again.
7. **Use the reviewer's difficulty ratings** in the app, not the author's (`tools/physics_difficulty.json`).
8. **Run the site tests**, then publish the review page for the owner's final check. The page shows each question's key, distractor notes, solution and what the reviews changed.

## 7. Lessons from earlier rounds

- Hand-written distractor notes often didn't match their values. Compute them in code.
- Questions intended as challenging were mostly rated exam level, and the first full bank was judged easier than AQA papers.
- Replacements written in a hurry repeated existing questions. Check against the whole bank every time.
- Figures went wrong in subtle ways:
  - a diode drawn the wrong way round;
  - a wire that shorted the battery;
  - a figure that gave away the answer;
  - labelled points missing from the text description.
- Rounding: 0.225 stored as a binary float rounds down to 0.22. Pick values that aren't on a rounding boundary, or pass exact decimals.
