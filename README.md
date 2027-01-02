# Revision Practice

Four tabs: **ESAT**, **A-level Physics (AQA 7408)**, **A-level Chemistry (AQA 7405)** and **Statistics** (university statistics with R). Live at https://havardsandvik.github.io/revision-practice/.

Progress is kept in the browser. Optionally, anyone can **sign in with Google** to keep their own progress in the cloud and use it on several devices (see *Sign-in and cloud sync*).

## A-level Physics

- Organised by the AQA specification: every sub-topic gets a red/amber/green rating from recent answers (newer answers weigh more; at least 4 answers before a rating; red < 50%, amber 50–80%). Green needs ≥ 80% on at least 8 different questions; the latest attempts at the last (up to) 6 different exam-level questions must be ≥ 75% right, with at least 4 of them (3 where a topic has only 3); and at least 4 answers in the last 4 weeks, ≥ 75% right. Green also needs a typical (median) time of no more than 2 minutes on those exam-level questions; time per question is recorded in every session. Warm-ups alone reach amber at most, and green fades after 4 weeks without practice. Rules are in `RULE` in `app.js`.
- Practice defaults to a **5-minute blitz**: 4 questions, 2 warm-ups then 2 exam level (topped up with warm-ups only if a topic runs short). A full 10-question, 15-minute set is the second button. Settings are in `BLITZ` in `app.js`.
- "Mark as covered in class" focuses *Suggested next* on taught topics; the option topic (3.9 to 3.13) is chosen under *Show*, in either year view; a self-rated confidence sits alongside the score.
- Sections with questions: 3.1 Measurements and their errors, 3.2 Particles and radiation, 3.3 Waves, 3.4 Mechanics and materials, 3.5 Electricity, 3.6 Further mechanics and thermal physics, 3.7 Fields and their consequences, 3.8 Nuclear physics and the option 3.12 Turning points in physics (1200 questions). The other options (3.9, 3.10, 3.11, 3.13) are listed but have no questions yet.
- How to write and check new questions: `tools/WRITING_PHYSICS_QUESTIONS.md`.
- Checking tools (exports for blind solvers, figure rendering, solver comparison, the review page, site tests) and the agent prompts: `tools/checks/`. Run all site tests with `python3 tools/checks/run_tests.py`.
- Questions: `tools/physics_questions.py` (3.4), with `tools/pq_31.py`, `pq_32.py`, `pq_33.py`, `pq_35.py`, `pq_36.py`, `pq_37.py`, `pq_38.py`, `pq_3x12.py` (3.12), `pq_graphs.py` (graph and ratio questions, all sections) and `pq_hard.py` (spec in `tools/physics_spec.py`). The build recomputes every numerical answer, checks each wrong option against a named mistake, and writes `physics-questions.js` and `physics-spec.js`. Difficulty ratings (1 warm-up, 2 exam level, 3 challenging) come from an independent review in `tools/physics_difficulty.json`.
- **Clock** setting (both tabs): show the countdown (5 minutes for a Physics blitz, 15 for a full set), or hide the clock for untimed sessions (no time limit; time taken is still recorded and shown in the results). Tapping the clock during a session switches it too: hiding it lifts the time limit, showing it again carries on from the time that was left, and the session is recorded as untimed.
- During physics sessions, **Data booklet** opens the constants and equations from the AQA data and formulae booklet (for the sections practised), and **Calculator** opens a small scientific calculator (degrees; `tools.js`). Neither appears in ESAT sessions, which allow neither.
- **Scratchpad** (every session, `scratch.js`) gives a page of rough working for each question: pen, eraser, undo and clear, or typed notes. It works with a finger, stylus or mouse; once a stylus is used, a finger scrolls the page, so a resting palm leaves no marks. Two fingers move the page down or to the right for more space. Pages stay in the browser tab, aren't synced or exported, and go when the session ends.
- "Report a problem" on each reviewed question saves a note that is included in the progress export.

```
pip install sympy networkx
python3 tools/physics_questions.py
```

## A-level Chemistry

- Organised by the AQA specification, one tile per topic (3.1.1 to 3.3.16), with the same ratings, sessions, clock, calculator and scratchpad as Physics. Topics so far: 3.1.2 Amount of substance, as a pilot. The others are listed but have no questions yet.
- **Data booklet** shows the periodic table and the infrared and NMR tables, as in the exam. AQA's chemistry booklet has no constants or equations, so questions state the gas constant or the Avogadro constant when needed.
- Questions: `tools/cq_312.py` and so on (one file per topic). The build, `python3 tools/chem_questions.py`, checks that every equation balances, takes every relative mass from the booklet's values, computes every numeric option from its named mistake, and writes `chem-questions.js`, `chem-spec.js` and `chem-book.js`. How to write and check them: `tools/WRITING_CHEM_QUESTIONS.md`.

## Statistics

- A first-year university course on statistics with R, organised by its four computer practicals plus a section on choosing tests: describing data and R basics; comparing means and correlation; non-parametric tests and regression; multivariate methods and multiple regression (28 sub-topics, 298 multiple-choice questions).
- Works like the Physics tab: red/amber/green per sub-topic with the same rules, 5-minute blitzes by default, full 10-question sets, weakest-topic practice, *covered in lectures or practicals*, confidence, and cloud sync. Sessions have the calculator but no data booklet.
- Questions are original and use synthetic data. Many show real R output, produced by running R when the questions are built.
- Questions: `tools/sq_1.py` to `sq_5.py` (one file per section; spec in `tools/stats_spec.py`). The build is `tools/stats_questions.py`: it runs each R snippet through `tools/stats_r.py` (cached in `tools/stats_r_out.json`, so R is needed only when a snippet changes), computes every numeric option from its named mistake, and writes `stats-questions.js` and `stats-spec.js`. How to write and check them: `tools/WRITING_STATS_QUESTIONS.md`.

```
sudo apt-get install r-base-core r-cran-car r-cran-mass r-cran-emmeans   # only if an R snippet changes
python3 tools/stats_questions.py
```

## ESAT

Timed 15-minute ESAT practice sets (10 questions each, the real test's pace of 27 questions in 40 minutes), with worked solutions. Static site on GitHub Pages.

- **Levels**: each module starts with **Foundation** sets (easier than the real test, for building confidence), then **ESAT level** sets pitched at the NSAA/ENGAA Section 1 standard: multi-step questions, answers in symbols, statement combinations and data tables.
- **Sets**: fixed 10-question sets per module. Finishing a set marks it done and records the best score. Use **Mark as done** to set or clear the status by hand.
- **Quick mix**: 10 questions from the chosen modules, starting with ones not yet seen or answered wrongly.
- **Progress**: kept in the browser's localStorage. **Export** and **Import** back it up as JSON.
- Answer options are shuffled for each session.

## Adding questions

Foundation questions live in `tools/questions.py`, ESAT-level ones in `tools/questions_esat.py`. Every question has an independent check in `tools/verify.py`. After editing:

```
pip install sympy networkx
python3 tools/questions.py   # verifies all answers, then writes questions.js
```

The build fails if a keyed answer doesn't match its check, or if a question has no check. A new set is created automatically when questions are added with a new `set` number.

## Sign-in and cloud sync

Signed out, the app works as before: progress lives only in this browser's localStorage. Signed in with Google, each user's progress is also stored in Firebase (Cloud Firestore) under their own account and kept in step across their devices. Until `firebase-config.js` holds a real config, the sign-in button is hidden and nothing is loaded from Firebase.

**Privacy.** When you sign in, your progress (answers, scores, timings, topic ratings, settings and any problem reports), plus your Google display name, email address and the dates you first and last signed in, are stored in Firebase in a European region. Only you can change them. Apart from you, only the site's admin can read them, in the read-only **Admin** tab (`firestore.rules`); other users can't see them. Signing out removes the copy from that browser; the account copy stays. **Reset everything** while signed in also erases the account copy.

### How it works

- `progress.js`: the progress data shape, migration of old exports, and merging two copies. Merging never loses answers: sessions and physics answer history are the union of both copies (deduplicated by timestamp, or by contents for sessions saved before sync existed), best scores take the maximum, and settings, *covered in class* and confidence come from the copy changed most recently. Tests: `node tools/progress_test.js`.
- `sync.js` (ES module, Firebase JS SDK 13.5.1 from the gstatic CDN, no build step): Google sign-in (popup, with redirect where popups can't open), then a live listener on `users/{uid}/progress`. Changes are written about 2 seconds after the last edit, and only the documents that changed. Offline, writes wait and go when the connection returns; localStorage keeps everything across reloads in the meantime.
- Firestore layout, the same shape as **Export progress**, split so no document gets near the 1 MiB limit:
  - `users/{uid}`: profile: `displayName`, `email`, `createdAt`, `lastSeen`
  - `users/{uid}/progress/main`: everything except sessions and physics history
  - `users/{uid}/progress/attempts-YYYY-MM`: sessions finished that month
  - `users/{uid}/progress/hist-P34-YYYY-MM` and `hist-ST1-YYYY-MM`: physics and statistics answer history per section and month
- `admins/{uid}`: marks an admin account (added by hand in the Firebase console, never from the app). The rules let admins read, but not write, every `users/{uid}` and its progress. The app shows those accounts an **Admin** tab: every user with when they last practised, sessions, physics and ESAT accuracy and topic colours; the weakest physics topics and the most often missed questions across everyone; all reported problems; and, per user, their topic grid, ESAT sets and recent sessions.
- On sign-in, the progress already in this browser is merged into the account, unless it belongs to a different account, which is never mixed in.

### Firebase setup (once)

1. Go to https://console.firebase.google.com, **Create a project** (e.g. `revision-practice`). Google Analytics is not needed. The free Spark plan is enough.
2. **Project settings** (gear icon) → **General** → **Your apps** → **Add app** → **Web** (`</>`). Give it a nickname. Firebase Hosting is not needed. Copy the `firebaseConfig` values into `firebase-config.js`. These values are not secret. (Done for the project `revision-practice-8df7a`.)
3. **Build → Authentication → Get started → Sign-in method → Google → Enable**, choose a support email, **Save**.
4. **Authentication → Settings → Authorized domains → Add domain**: `havardsandvik.github.io` (`localhost` is there already for local testing).
5. **Build → Firestore Database → Create database**: **Standard edition**, location in Europe (e.g. `eur3 (europe-west)` or `europe-west2 (London)`; it can't be changed later), **Start in production mode**.
6. **Firestore Database → Rules**: replace the rules with the contents of `firestore.rules` and **Publish**. (Or with the Firebase CLI: `firebase deploy --only firestore:rules`.)
7. Wait for GitHub Pages to deploy, open the site and use **Sign in**.

### Making an account an admin

1. Sign in on the site once with that Google account.
2. Firebase console → **Authentication → Users**: copy the account's **User UID**.
3. **Firestore Database → Data → Start collection**: collection ID `admins`, document ID the UID, and one field (e.g. `note` = `owner`). **Save**.
4. Make sure the current `firestore.rules` is published (**Firestore Database → Rules**), then reload the site: the **Admin** tab appears. To remove an admin, delete their document.


To test locally: `python3 -m http.server` in this folder, then open http://localhost:8000.
