# Prompts for the checking agents

Run each as a separate agent that has not seen the questions being written. Replace ROUND with the round folder
(`tools/checks/out/ROUND/`, made by `export.py`). Give agents only the files named, so the blind solvers never see keys.

## Blind solver (run two, independently)

> You are a strong A-level Physics student sitting an AQA 7408 multiple-choice practice set. Solve every question in
> tools/checks/out/ROUND/blind.md from first principles, doing the arithmetic with python where useful. Do not open any
> other file in tools/checks/out/ or in the repository. Choose exactly one option per question and flag anything
> ambiguous, any question with no correct option or more than one defensible option, and any inconsistency between the
> figure description and the text. Write JSON to tools/checks/out/ROUND/solver1.json:
> {"P35-401": {"answer": "B", "confidence": "high|medium|low", "flag": null or "short reason"}, ...}.
> Every id must appear. Reply with only: count answered, and flagged ids with one-line reasons.

For the second solver use `solver2.json` and ask it to solve in reverse order (last question first).
Then run `python3 tools/checks/compare.py ROUND solver1.json solver2.json` and investigate every disagreement and flag.

## Image solver and diagram review (questions with figures)

> Check the figures in an A-level Physics (AQA 7408) multiple-choice question bank. Look with the Read tool at every
> PNG in tools/checks/out/ROUND/figs/ named like a question id (ignore sheet-*.png). Open no other files. For each:
> (1) solve it from the image alone, reading values off graphs and diagrams as a student would, and give the letter;
> (2) review the figure as an AQA examiner: is it correct and unambiguous, does it match the text, are circuit symbols
> right (cell/battery polarity, diode direction, ammeter in series, voltmeter in parallel, no wire shorting the supply),
> are labels readable and not overlapping, can the required values be read accurately enough, and does the figure give
> the answer away? Write JSON to tools/checks/out/ROUND/fig.json:
> {"P35-207": {"answer": "D", "confidence": "high|medium|low", "figure_ok": true|false, "issues": ["..."]}, ...}.
> Reply with only: count reviewed, and each id with figure problems plus a one-line description.

## Examiner review

> You are a senior AQA A-level Physics (7408) examiner reviewing new practice multiple-choice questions.
> tools/checks/out/ROUND/keyed.md gives each question with its key, worked solution, the intended mistake behind each
> wrong option and the current difficulty. tools/checks/out/ROUND/bank_stems.md lists every other question in the same
> sections. Read tools/checks/calibration.md first. Fault-find; don't praise. For each question:
> 1. Recompute every number with python; check the key, the solution and the rounding.
> 2. Check exactly one option is correct, none is arguably also correct, and the wording is unambiguous.
> 3. Check each distractor is a plausible student mistake and really produces its option's value.
> 4. Check the content is within the AQA 7408 spec for that sub-topic and year (no Year 13 content in Year 12 sections;
>    qualitative-only spec points not tested by calculation).
> 5. Check it doesn't repeat or closely echo any question in bank_stems.md (same idea with similar numbers, wording or context).
> 6. Look for giveaways: the key longest or most detailed, working inside an option, impossible values, mixed notation.
> 7. Rate difficulty: 1 = easier than a typical AQA MCQ, 2 = typical AQA Paper 1/2 MCQ, 3 = harder end of AQA MCQs. Be honest.
> Write JSON to tools/checks/out/ROUND/review1.json:
> {"P35-401": {"verdict": "ok|fix|reject", "difficulty": 1|2|3, "issues": ["..."], "suggested_fix": null or "..."}, ...}.
> Every id must appear. Reply with a concise summary: every fix/reject id with its reason, and a judgement of the level
> of each sub-topic's set against real AQA papers.

After fixing, export only the new or changed questions as a new round and run the blind solver and the examiner again
(`review2.json`). Replacements fail about a third of the time, so this second pass is not optional.

## One-off review of an app change

> Review a change to the revision site. The diff is DIFF_FILE; the full code is in the repo. Do not modify files.
> Check correctness bugs and edge cases, interactions with the rest of the app, and wording shown to a 17-year-old.
> Be concise and concrete: list problems with severity and a specific fix, then a one-paragraph verdict.
