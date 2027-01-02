(() => {
  "use strict";

  const MODULES = [
    { id: "m1", name: "Mathematics 1", note: "Compulsory for everyone" },
    { id: "m2", name: "Mathematics 2" },
    { id: "phys", name: "Physics" },
    { id: "chem", name: "Chemistry" },
    { id: "bio", name: "Biology" },
  ];
  const SESSION_SECONDS = 15 * 60;
  const UNTIMED_SECONDS = 3 * 3600; // an untimed session still closes after 3 hours
  const PACE = SESSION_SECONDS / 10; // exam pace in seconds per question (10 questions in 15 minutes)
  const SESSION_SIZE = 10;
  // Physics practice defaults to a 5-minute blitz: 4 questions, half warm-ups and half exam level (at most 2 warm-ups).
  const BLITZ = { size: 4, seconds: 5 * 60, warmups: 2 };
  const KEY = "esat-practice-v1";
  const LETTERS = "ABCDEFGH";
  const LEVELS = {
    foundation: { label: "Foundation", tag: "f", note: "Easier than the real test: for building confidence" },
    esat: { label: "ESAT level", tag: "e", note: "Real test standard" },
  };

  const Q = window.QUESTIONS || [];
  const PQ = window.PHYS_QUESTIONS || [];
  const SPEC = window.PHYS_SPEC || [];
  const SQ = window.STATS_QUESTIONS || [];
  const SSPEC = window.STATS_SPEC || [];
  const CQ = window.CHEM_QUESTIONS || [];
  const CSPEC = window.CHEM_SPEC || [];
  // Courses organised by topic, with red/amber/green ratings. Both keep their answer history, "covered" ticks and
  // confidence in S.phys (keyed by question id and sub-topic id, which never clash between courses).
  const COURSES = {
    phys: { id: "phys", name: "A-level Physics", qs: PQ, spec: SPEC, book: true, years: true, covered: "covered in class",
      about: "AQA specification (7408).", kit: "The data booklet and a calculator are available in each session.",
      lvl: "Difficulty compared with AQA exam questions", back: "Back to topics" },
    // Chemistry ids carry a "C" because Physics uses the same specification numbers; codeOf() gives the number to show.
    chem: { id: "chem", name: "A-level Chemistry", qs: CQ, spec: CSPEC, book: true, years: true, covered: "covered in class",
      about: "AQA specification (7405). In the exam, multiple-choice questions are in Paper 3.", kit: "The data booklet (with the periodic table) and a calculator are available in each session.",
      lvl: "Difficulty compared with AQA exam questions", back: "Back to topics" },
    stats: { id: "stats", name: "Statistics and R", qs: SQ, spec: SSPEC, book: false, covered: "covered in lectures or practicals",
      about: "University statistics with R, from describing data to multivariate methods, following the four R computer practicals.",
      kit: "A calculator is available in each session. Questions show real R output to read and interpret.",
      lvl: "Difficulty compared with a typical exam question", back: "Back to topics" },
  };
  const byId = Object.fromEntries(Q.concat(PQ, CQ, SQ).map(q => [q.id, q]));
  const subById = {};
  for (const C of Object.values(COURSES)) C.spec.forEach(sec => sec.subs.forEach(s => { subById[s.id] = Object.assign({ section: sec, course: C }, s); }));
  const isPhys = id => byId[id] && byId[id].module === "aphys";
  const isStats = id => byId[id] && byId[id].module === "stats";
  const isChem = id => byId[id] && byId[id].module === "chem";
  const isSpec = id => isPhys(id) || isChem(id) || isStats(id); // answered by topic, rated red/amber/green
  const courseOf = id => isStats(id) ? COURSES.stats : isChem(id) ? COURSES.chem : COURSES.phys;
  const codeOf = x => x.code || x.id; // what to call a section or sub-topic on screen
  const modName = id => (MODULES.find(m => m.id === id) || {}).name || id;

  // ------------------------------------------------------------- storage
  // Shape, migration and merging live in progress.js. localStorage is always the working copy;
  // sync.js (when signed in) mirrors it to the cloud through the RevisionApp bridge below.
  const { blank } = window.Progress;
  function load() {
    try {
      const s = JSON.parse(localStorage.getItem(KEY));
      if (s && s.version === 1) return Progress.normalize(s);
    } catch (e) { /* storage unavailable or corrupt */ }
    return blank();
  }
  let S = load();
  let view = { name: "home" };
  function persist() { try { localStorage.setItem(KEY, JSON.stringify(S)); } catch (e) { /* ignore */ } }
  function save() { persist(); if (window.RevisionApp.onSave) window.RevisionApp.onSave(); }
  window.RevisionApp = {
    onSave: null, // set by sync.js
    signedIn: false,
    state: () => S,
    // Swap in a merged copy (keeps the session in progress), then redraw a home or topic page.
    replace(next) {
      const cur = S.current;
      S = next; S.current = cur || null;
      persist();
      if (view.name === "home") home(); else if (view.name === "sub") subView(view.id);
    },
    touch() { S.saved = Date.now(); persist(); },
    // sync.js passes { load() -> [{ uid, profile, progress }] } for an admin account, or null.
    setAdmin(api) {
      adminApi = api; adminData = null;
      if (!api && (view.name === "admin" || view.name === "admin-user")) home();
      else if (view.name === "home") chrome(false);
      const ab = document.getElementById("admin-tab"); if (ab) ab.hidden = !api;
    },
  };

  // ------------------------------------------------------------- helpers
  const $app = document.getElementById("app");
  const esc = s => String(s).replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const today = () => new Date().toISOString().slice(0, 10);
  const fmtDate = d => new Date(d + "T12:00:00").toLocaleDateString("en-GB", { day: "numeric", month: "short" });
  const shuffle = a => { a = a.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  function math(el) {
    if (window.renderMathInElement) {
      window.renderMathInElement(el, {
        delimiters: [{ left: "\\(", right: "\\)", display: false }, { left: "$$", right: "$$", display: true }],
        throwOnError: false,
      });
    }
  }
  function sets() {
    const out = [];
    for (const m of MODULES) {
      for (const lv of Object.keys(LEVELS)) {
        const inLv = Q.filter(q => q.module === m.id && q.level === lv);
        const nums = [...new Set(inLv.map(q => q.set))].sort((a, b) => a - b);
        for (const n of nums) out.push({ id: `${m.id}-${LEVELS[lv].tag}${n}`, module: m.id, level: lv, n, label: `${LEVELS[lv].label} ${n}`, qs: inLv.filter(q => q.set === n) });
      }
    }
    return out;
  }
  const setById = id => sets().find(s => s.id === id);
  function chosenModules() { return S.modules && S.modules.length ? S.modules : MODULES.map(m => m.id); }

  // ------------------------------------------------------------- home
  function chrome(inSession) {
    document.getElementById("session-bar").hidden = !inSession;
    if (!inSession && window.PhysTools) PhysTools.show(false);
    if (!inSession && window.Scratch) Scratch.hide();
    document.getElementById("tabs").hidden = inSession;
    document.getElementById("foot").hidden = inSession;
    const inAdmin = view.name === "admin" || view.name === "admin-user";
    document.querySelectorAll("#tabs [data-tab]").forEach(b => b.classList.toggle("on", !inAdmin && b.dataset.tab === (S.tab || "esat")));
    const ab = document.getElementById("admin-tab"); if (ab) { ab.hidden = !adminApi; ab.classList.toggle("on", inAdmin); }
  }
  function home() {
    view = { name: "home" };
    stopTimer();
    chrome(false);
    if (COURSES[S.tab]) return courseHome(COURSES[S.tab]);
    esatHome();
  }
  function inProgressCard() {
    if (!(S.current && S.current.end > Date.now())) return "";
    return `<div class="card"><div class="card-head"><h2>Session in progress</h2></div>
        <div class="btn-row"><button class="btn" data-act="resume">Resume</button>
        <button class="btn quiet" data-act="abandon">Discard</button></div></div>`;
  }
  function timerCard() {
    const hidden = S.timer === "hidden";
    return `<div class="card"><div class="card-head"><h2>Clock</h2><span class="small">${hidden ? "No countdown and no time limit. The time each question takes is still recorded." : "A countdown at exam pace."}</span></div>
      <div class="chips"><button class="chip ${hidden ? "" : "on"}" data-act="timer" data-v="countdown">Show countdown</button><button class="chip ${hidden ? "on" : ""}" data-act="timer" data-v="hidden">Hide the clock</button></div></div>`;
  }
  function backupCard() {
    const n = (S.reports || []).length;
    return `<div class="card"><div class="card-head"><h2>Backup</h2><span class="small">Covers ESAT and A-level progress</span></div>
      <div class="tools">
        <button class="btn quiet" data-act="export">Export progress</button>
        <button class="btn quiet" data-act="import">Import progress</button>
        <button class="btn quiet" data-act="reset">Reset everything</button>
        <input type="file" accept="application/json" class="hidden-file" id="import-file">
      </div><div id="tool-msg" class="note">${n ? `${n} reported problem${n > 1 ? "s" : ""} saved. They're included in the export file.` : ""}</div></div>`;
  }
  function esatHome() {
    const all = sets();
    const mods = chosenModules();
    const visible = all.filter(s => mods.includes(s.module));
    const doneCount = visible.filter(s => S.sets[s.id] && S.sets[s.id].done).length;
    const answered = S.attempts.reduce((n, a) => n + a.items.filter(i => i.chosen != null).length, 0);
    const correct = S.attempts.reduce((n, a) => n + a.items.filter(i => i.correct).length, 0);

    let h = `<h1>ESAT practice</h1>
      <p class="lede">Each set is ${SESSION_SIZE} questions in 15 minutes, the same pace as the real test (27 questions in 40 minutes). No calculator.
      <b>Foundation</b> sets are easier than the real test and a good place to start. <b>ESAT level</b> sets are the standard to aim for.</p>`;

    h += inProgressCard();

    h += `<div class="stats">
      <div class="stat"><b>${doneCount}/${visible.length}</b><span>sets done</span></div>
      <div class="stat"><b>${answered}</b><span>questions answered</span></div>
      <div class="stat"><b>${answered ? Math.round(100 * correct / answered) + "%" : "–"}</b><span>accuracy</span></div>
    </div>`;

    h += `<div class="card"><div class="card-head"><h2>My modules</h2><span class="small">Maths 1 plus the modules your courses need</span></div>
      <div class="chips">${MODULES.map(m => `<button class="chip ${mods.includes(m.id) ? "on" : ""}" data-act="mod" data-id="${m.id}">${m.name}</button>`).join("")}</div></div>`;

    for (const m of MODULES.filter(m => mods.includes(m.id))) {
      const ms = all.filter(s => s.module === m.id);
      h += `<div class="card"><div class="card-head"><h2>${m.name}</h2><span class="small">${m.note || ""}</span></div>`;
      for (const s of ms) {
        const st = S.sets[s.id];
        let badge = `<span class="badge todo">Not started</span>`;
        if (st && st.done) {
          badge = st.best != null
            ? `<span class="badge done">Done · best ${st.best}/${s.qs.length}</span>`
            : `<span class="badge done">Done</span>`;
        }
        const when = st && st.date ? `Last ${fmtDate(st.date)}` : `${s.qs.length} questions · 15 min`;
        h += `<div class="set-row">
          <div class="set-name">${s.label}<span class="small">${LEVELS[s.level].note} · ${when}</span></div>
          ${badge}
          <div class="btn-row">
            <button class="btn" data-act="start" data-id="${s.id}">${st && st.best != null ? "Retake" : "Start"}</button>
            <button class="btn quiet" data-act="toggle" data-id="${s.id}">${st && st.done ? "Mark not done" : "Mark as done"}</button>
          </div></div>`;
      }
      h += `</div>`;
    }

    h += `<div class="card"><div class="card-head"><h2>Quick mix</h2><span class="small">10 questions from your modules, favouring ones not yet seen or got wrong</span></div>
      <div class="chips">${Object.entries(LEVELS).map(([k, v]) => `<button class="chip ${mixLevel() === k ? "on" : ""}" data-act="mixlevel" data-id="${k}">${v.label}</button>`).join("")}</div>
      <button class="btn ghost" data-act="mix">Start a 15-minute mix</button></div>`;

    h += topicTable();
    h += timerCard();
    h += backupCard();

    $app.innerHTML = h;
    window.scrollTo(0, 0);
  }

  function mixLevel() { return S.mixLevel || "esat"; }

  function topicTable() {
    const t = {};
    for (const [id, r] of Object.entries(S.q)) {
      const q = byId[id]; if (!q || !chosenModules().includes(q.module)) continue;
      const k = q.module + "|" + q.topic;
      t[k] = t[k] || { module: q.module, topic: q.topic, seen: 0, correct: 0 };
      t[k].seen += r.seen; t[k].correct += r.correct;
    }
    const rows = Object.values(t).sort((a, b) => a.correct / a.seen - b.correct / b.seen || b.seen - a.seen);
    if (!rows.length) return "";
    return `<div class="card"><div class="card-head"><h2>By topic</h2><span class="small">Weakest first</span></div>
      <table class="topics">${rows.map(r => {
        const p = Math.round(100 * r.correct / r.seen);
        return `<tr><td>${esc(r.topic)} <span class="small">· ${modName(r.module)}</span></td>
          <td class="num"><span class="bar"><i style="width:${p}%"></i></span></td>
          <td class="num">${r.correct}/${r.seen}</td></tr>`;
      }).join("")}</table></div>`;
  }


  // ------------------------------------------------------------- A-level Physics
  const RAG_LABEL = { green: "Secure", amber: "Getting there", red: "Needs work", grey: "Not enough data" };
  const ragLabel = st => st.rag === "amber" && st.why ? "Nearly secure" : RAG_LABEL[st.rag];
  // Rating rules. Green needs a high recent score on enough different questions, a strong record on exam-level
  // questions, and recent practice; warm-ups alone can only reach amber.
  const RULE = { minRated: 4, minGreen: 8, green: 0.8, amber: 0.5, exMin: 4, exAcc: 0.75, exWindow: 6, fadeDays: 28, freshMin: 4, freshAcc: 0.75, slow: 4 / 3 };
  const fmtSec = s => s < 60 ? `${s} s` : `${Math.floor(s / 60)} min` + (s % 60 ? ` ${Math.round(s % 60)} s` : "");
  function subStats(id, st = S) {
    const qs = subById[id].course.qs.filter(q => q.spec.includes(id));
    const ev = [];
    qs.forEach(q => (st.phys.hist[q.id] || []).forEach(e => ev.push({ id: q.id, t: e.t, c: e.c, s: e.s, ex: (q.diff || 1) >= 2 })));
    ev.sort((a, b) => b.t - a.t);
    let w = 0, c = 0;
    ev.slice(0, 12).forEach((e, k) => { const wt = Math.pow(0.85, k); w += wt; c += wt * e.c; });
    const acc = w ? c / w : null;
    const distinct = new Set(ev.map(e => e.id)).size;
    // exam level: the latest attempt at each different exam-level question, most recent first
    const seen = new Set(), ex = [];
    for (const e of ev) if (e.ex && !seen.has(e.id)) { seen.add(e.id); ex.push(e); }
    const exRecent = ex.slice(0, RULE.exWindow);
    const exAvail = qs.filter(q => (q.diff || 1) >= 2).length;
    const exNeed = Math.min(RULE.exMin, Math.max(3, exAvail));
    const exAcc = exRecent.length ? exRecent.filter(e => e.c).length / exRecent.length : null;
    // pace: median time on the recent exam-level questions that have a recorded time
    const times = exRecent.filter(e => e.s).map(e => e.s).sort((a, b) => a - b);
    const pace = times.length >= 3 ? times[Math.floor((times.length - 1) / 2)] : null;
    const now = Date.now(), last = ev.length ? ev[0].t : null;
    const fresh = ev.filter(e => now - e.t <= RULE.fadeDays * 864e5);
    const freshOk = fresh.length >= RULE.freshMin && fresh.filter(e => e.c).length / fresh.length >= RULE.freshAcc;
    let rag, why = "";
    if (ev.length < RULE.minRated) rag = "grey";
    else if (acc < RULE.amber) rag = "red";
    else if (acc < RULE.green) rag = "amber";
    else if (distinct < RULE.minGreen) { const k = RULE.minGreen - distinct; rag = "amber"; why = `Looking good: ${k} more different question${k > 1 ? "s" : ""} to confirm`; }
    else if (exRecent.length < exNeed || exAcc < RULE.exAcc) {
      rag = "amber";
      why = !exRecent.length ? "Strong on warm-ups: now try some exam-style questions"
        : `${exRecent.filter(e => e.c).length} of your last ${exRecent.length} exam-style questions right`;
    }
    else if (pace != null && pace > RULE.slow * PACE) { rag = "amber"; why = `Accurate, but about ${fmtSec(pace)} per exam-style question: aim for ${fmtSec(PACE)}`; }
    else if (!freshOk) { rag = "amber"; why = fresh.length ? "Practise a little more to confirm it's still secure" : `Not practised for ${RULE.fadeDays / 7} weeks`; }
    else rag = "green";
    return { qs: qs.length, n: ev.length, acc, rag, why, exN: exRecent.length, exAcc, pace, last };
  }
  function visibleSections(C) {
    if (!C.years) return C.spec;
    return C.spec.filter(sec => sec.option ? S.phys.option === sec.id : (sec.year === 12 || S.phys.years !== "12"));
  }
  // Weakest first among covered topics that have questions: red, amber, not enough data, nearly secure, then greens about to fade.
  function suggested(C) {
    const subs = [];
    visibleSections(C).forEach(sec => sec.subs.forEach(s => {
      const st = subStats(s.id);
      if (st.qs) subs.push(Object.assign({ id: s.id, code: codeOf(s), title: s.title, covered: !!S.phys.covered[s.id] }, st));
    }));
    const anyCovered = subs.some(s => s.covered);
    const pool = anyCovered ? subs.filter(s => s.covered) : subs;
    const stale = s => s.last && Date.now() - s.last > (RULE.fadeDays - 7) * 864e5;
    const rank = s => s.rag === "red" ? 0 : s.rag === "amber" && !s.why ? 1 : s.rag === "grey" ? 2 : s.rag === "amber" ? 2.5 : stale(s) ? 3 : 4;
    return pool.sort((a, b) => rank(a) - rank(b) || (a.acc ?? 1) - (b.acc ?? 1) || (a.last || 0) - (b.last || 0));
  }
  function tileLine(st) {
    if (!st.qs) return "Questions coming soon";
    if (!st.n) return `Not started · ${st.qs} questions`;
    return `${Math.round(st.acc * 100)}% recently · ${st.n} answered${st.why ? ` · ${st.why}` : ""}`;
  }
  function courseHome(C) {
    const secs = visibleSections(C);
    const counts = { green: 0, amber: 0, red: 0, grey: 0 };
    let covered = 0, total = 0;
    secs.forEach(sec => sec.subs.forEach(s => { total++; if (S.phys.covered[s.id]) covered++; counts[subStats(s.id).rag]++; }));
    const anyCovered = C.spec.some(sec => sec.subs.some(s => S.phys.covered[s.id]));
    const sug = suggested(C).slice(0, 3);
    const Cov = C.covered[0].toUpperCase() + C.covered.slice(1);

    let h = `<h1>${C.name}</h1>
      <p class="lede">${C.about} Practise by topic in 5-minute blitzes of ${BLITZ.size} multiple-choice questions (half warm-up, half exam level), or a full ${SESSION_SIZE}-question set in 15 minutes. ${C.kit}
      Each topic turns <b>green</b>, <b>amber</b> or <b>red</b> from your recent answers once you've answered at least ${RULE.minRated} questions on it. Green needs ${Math.round(RULE.green * 100)}% or more on at least ${RULE.minGreen} different questions, including exam-style ones, taking no more than about ${fmtSec(Math.round(RULE.slow * PACE))} on a typical exam-style question, and fades back to amber after ${RULE.fadeDays / 7} weeks without practice.</p>`;
    h += inProgressCard();
    h += `<div class="stats">
      <div class="stat"><b>${covered}/${total}</b><span>topics ${C.covered}</span></div>
      <div class="stat"><b><span class="dotc green"></span>${counts.green} <span class="dotc amber"></span>${counts.amber} <span class="dotc red"></span>${counts.red}</b><span>secure · getting there · needs work</span></div>
      <div class="stat"><b>${C.qs.length}</b><span>questions available</span></div>
    </div>`;
    h += `<div class="card"><div class="card-head"><h2>Suggested next</h2><span class="small">${anyCovered ? "Your weakest covered topics" : "Mark topics as covered to focus this"}</span></div>
      ${sug.length ? `<ul class="sug">${sug.map(s => `<li><span class="dotc ${s.rag}"></span>${s.code} ${esc(s.title)} <span class="small">· ${tileLine(s)}</span></li>`).join("")}</ul>
      <div class="btn-row"><button class="btn" data-act="pweak" data-course="${C.id}">5-minute blitz on these</button><button class="btn ghost" data-act="pweak" data-course="${C.id}" data-full="1">Full set (15 min)</button></div>` : `<p class="note">No questions available for the topics shown yet.</p>`}</div>`;
    const legend = `<div class="legend"><span><i class="sw green"></i>Secure (80%+, including exam level)</span><span><i class="sw amber"></i>Getting there (50–80%, or not yet confirmed)</span><span><i class="sw red"></i>Needs work (under 50%)</span><span><i class="sw grey"></i>Not enough data</span><span><i class="tick">✓</i>${Cov}</span></div>`;
    const options = C.spec.filter(x => x.option);
    h += C.years ? `<div class="card"><div class="card-head"><h2>Show</h2></div>
      <div class="chips">
        <button class="chip ${S.phys.years === "12" ? "on" : ""}" data-act="years" data-v="12">Year 12 content</button>
        <button class="chip ${S.phys.years !== "12" ? "on" : ""}" data-act="years" data-v="all">Year 12 and 13</button>
      </div>
      ${options.length ? `<div class="small" style="margin:2px 0 6px">Option topic (your school takes one; tap to show it)</div><div class="chips">${options.map(x => `<button class="chip ${S.phys.option === x.id ? "on" : ""}" data-act="option" data-v="${x.id}">${x.id} ${x.title}</button>`).join("")}</div>` : ""}
      ${legend}</div>` : `<div class="card">${legend}</div>`;

    for (const sec of secs) {
      const nq = C.qs.filter(q => sec.subs.some(x => q.spec.includes(x.id))).length;
      const allCov = sec.subs.every(x => S.phys.covered[x.id]);
      h += `<div class="card"><div class="card-head"><h2>${codeOf(sec)} ${esc(sec.title)}</h2>
        <span class="small">${C.years ? (sec.year === 13 ? "Year 13 · " : "Year 12 · ") : ""}${nq ? nq + " questions" : "questions coming soon"} · <button class="linkish" data-act="covall" data-id="${sec.id}">${allCov ? "Unmark all" : "Mark all covered"}</button></span></div>
        <div class="tiles">${sec.subs.map(s => {
          const st = subStats(s.id), conf = S.phys.conf[s.id];
          return `<button class="tile ${st.rag} ${st.qs ? "" : "empty"}" data-act="sub" data-id="${s.id}">
            <span class="tcode">${codeOf(s)}${S.phys.covered[s.id] ? ' <i class="tick">✓</i>' : ""}${conf ? ` <i class="selfc ${conf}" title="Your confidence"></i>` : ""}</span>
            <span class="ttitle">${esc(s.title)}</span><span class="tline">${tileLine(st)}</span></button>`;
        }).join("")}</div></div>`;
    }
    h += timerCard();
    h += backupCard();
    $app.innerHTML = h;
    math($app);
    window.scrollTo(0, 0);
  }
  function subView(id) {
    view = { name: "sub", id };
    chrome(false);
    const s = subById[id], st = subStats(id), conf = S.phys.conf[id], C = s.course;
    const qs = C.qs.filter(q => q.spec.includes(id));
    const hist = qs.flatMap(q => (S.phys.hist[q.id] || []));
    const total = hist.length, right = hist.filter(e => e.c).length;
    const Cov = C.covered[0].toUpperCase() + C.covered.slice(1);
    const mismatch = conf === "green" && (st.rag === "red" || st.rag === "amber") ? "You feel confident, but recent answers are weaker: worth checking for a misconception."
      : conf === "red" && st.rag === "green" ? "Your answers are strong. You may know this better than you think." : "";
    let h = `<button class="linkish back" data-act="home">← All topics</button>
      <div class="card"><div class="small">${codeOf(s.section)} ${esc(s.section.title)}</div>
      <h1 style="margin-top:2px">${codeOf(s)} ${esc(s.title)}</h1>
      <div class="ragline"><span class="pill ${st.rag}">${ragLabel(st)}</span>
        <span class="small">${st.n ? `${Math.round(st.acc * 100)}% on recent answers (newer answers count more) · ${right}/${total} correct overall` : "Not practised yet"}${st.n && st.n < RULE.minRated ? ` · ${RULE.minRated - st.n} more answer${RULE.minRated - st.n > 1 ? "s" : ""} for a rating` : ""}</span></div>
      ${st.why ? `<p class="note" style="margin:8px 0 0">${esc(st.why)}. Green needs ${Math.round(RULE.green * 100)}%+ on at least ${RULE.minGreen} different questions, including exam-style ones at no more than about ${fmtSec(Math.round(RULE.slow * PACE))} each, and practice in the last ${RULE.fadeDays / 7} weeks.</p>` : ""}
      <div class="btn-row" style="margin-top:14px">
        ${qs.length ? `<button class="btn" data-act="pstart" data-id="${id}">5-minute blitz (${Math.min(qs.length, BLITZ.size)} questions)</button><button class="btn ghost" data-act="pstart" data-id="${id}" data-full="1">Full set (${Math.min(qs.length, SESSION_SIZE)} questions, 15 min)</button>` : `<span class="note">Questions for this topic are coming soon.</span>`}
        <button class="btn quiet ${S.phys.covered[id] ? "on" : ""}" data-act="covered" data-id="${id}">${S.phys.covered[id] ? "✓ " + Cov : "Mark as " + C.covered}</button>
      </div></div>
      <div class="card"><div class="card-head"><h2>How confident do you feel?</h2><span class="small">Your own rating, shown next to your scores</span></div>
        <div class="chips">${[["green", "Confident"], ["amber", "Unsure"], ["red", "Not confident"]].map(([v, l]) => `<button class="chip conf-${v} ${conf === v ? "on" : ""}" data-act="conf" data-id="${id}" data-v="${v}">${l}</button>`).join("")}</div>
        ${mismatch ? `<p class="note">${mismatch}</p>` : ""}</div>`;
    $app.innerHTML = h;
    window.scrollTo(0, 0);
  }
  // ------------------------------------------------------------- admin (read-only view of every signed-in user)
  // Shown only when sync.js finds admins/{uid} for the signed-in account. Firestore rules are what
  // actually limit the data to admins; this only decides whether the tab appears.
  let adminApi = null, adminData = null;
  const fmtWhen = t => t ? new Date(t).toLocaleDateString("en-GB", { day: "numeric", month: "short", year: "numeric" }) : "–";
  const pct = (a, b) => b ? Math.round(100 * a / b) + "%" : "–";
  const plain = h => String(h).replace(/<svg[\s\S]*?<\/svg>/g, " [diagram] ").replace(/<[^>]*>/g, " ").replace(/\s+/g, " ").trim();
  const attemptAt = a => a.at || Date.parse(a.date + "T12:00:00Z") || 0;
  function userSummary(u) {
    const p = u.progress, counts = { green: 0, amber: 0, red: 0, grey: 0 };
    for (const C of Object.values(COURSES)) C.spec.forEach(sec => sec.subs.forEach(x => { if (C.qs.some(q => q.spec.includes(x.id))) counts[subStats(x.id, p).rag]++; }));
    const histOf = test => Object.entries(p.phys.hist).filter(([id]) => test(id)).flatMap(([, h]) => h);
    const hist = histOf(id => /^P\d/.test(id)), chist = histOf(id => /^C\d/.test(id)), shist = histOf(id => /^ST\d/.test(id));
    const esat = p.attempts.flatMap(a => a.items.filter(i => i.chosen != null && !isSpec(i.id)));
    const lastT = Math.max(0, ...p.attempts.map(attemptAt), ...hist.map(e => e.t), ...chist.map(e => e.t), ...shist.map(e => e.t));
    return { counts, physN: hist.length, physC: hist.filter(e => e.c).length, chemN: chist.length, chemC: chist.filter(e => e.c).length, statsN: shist.length, statsC: shist.filter(e => e.c).length,
      esatN: esat.length, esatC: esat.filter(i => i.correct).length, sessions: p.attempts.length, last: lastT };
  }
  async function adminHome(refresh) {
    view = { name: "admin" };
    stopTimer(); chrome(false);
    if (!adminApi) return home();
    if (!adminData || refresh) {
      $app.innerHTML = `<h1>Admin</h1><p class="note">Loading users…</p>`;
      try { adminData = await adminApi.load(); }
      catch (err) { $app.innerHTML = `<h1>Admin</h1><p class="note">Couldn't load users (${esc(err.code || err.message || err)}). Check that firestore.rules from the repository is published.</p>`; return; }
      if (view.name !== "admin") return;
    }
    const users = adminData.map(u => Object.assign({ sum: userSummary(u) }, u)).sort((a, b) => (b.sum.last || 0) - (a.sum.last || 0));
    let h = `<h1>Admin</h1><p class="lede">Progress of everyone who has signed in. Read-only: nothing here changes a user's progress.</p>
      <div class="stats"><div class="stat"><b>${users.length}</b><span>users</span></div>
      <div class="stat"><b>${users.filter(u => Date.now() - u.sum.last < 7 * 864e5).length}</b><span>practised in the last 7 days</span></div>
      <div class="stat"><b>${users.reduce((n, u) => n + u.sum.physN + u.sum.chemN + u.sum.statsN + u.sum.esatN, 0)}</b><span>questions answered</span></div></div>`;
    h += `<div class="card"><div class="card-head"><h2>Users</h2><button class="linkish" data-act="admin-refresh">Refresh</button></div>
      <div class="ascroll"><table class="atable"><thead><tr><th>User</th><th>Last practised</th><th>Sessions</th><th>Physics</th><th>Chemistry</th><th>Stats</th><th>Topics</th><th>ESAT</th><th>First signed in</th></tr></thead><tbody>
      ${users.map(u => `<tr data-act="admin-user" data-id="${esc(u.uid)}" tabindex="0"><td><b>${esc(u.profile.displayName || "(no name)")}</b><br><span class="small">${esc(u.profile.email || u.uid)}</span></td>
        <td>${fmtWhen(u.sum.last)}</td><td>${u.sum.sessions}</td><td>${u.sum.physN ? `${u.sum.physN} · ${pct(u.sum.physC, u.sum.physN)}` : "–"}</td><td>${u.sum.chemN ? `${u.sum.chemN} · ${pct(u.sum.chemC, u.sum.chemN)}` : "–"}</td><td>${u.sum.statsN ? `${u.sum.statsN} · ${pct(u.sum.statsC, u.sum.statsN)}` : "–"}</td>
        <td class="nowrap"><span class="dotc green"></span>${u.sum.counts.green} <span class="dotc amber"></span>${u.sum.counts.amber} <span class="dotc red"></span>${u.sum.counts.red}</td>
        <td>${u.sum.esatN ? `${u.sum.esatN} · ${pct(u.sum.esatC, u.sum.esatN)}` : "–"}</td><td>${fmtWhen(u.profile.createdAt)}</td></tr>`).join("") || `<tr><td colspan="9" class="note">No users yet.</td></tr>`}
      </tbody></table></div></div>`;

    // Across everyone: weakest topics in each course, and most-missed questions.
    for (const C of Object.values(COURSES)) {
    const topic = [];
    C.spec.forEach(sec => sec.subs.forEach(x => {
      const qs = C.qs.filter(q => q.spec.includes(x.id)); if (!qs.length) return;
      let n = 0, c = 0; const rag = { green: 0, amber: 0, red: 0 };
      users.forEach(u => { qs.forEach(q => (u.progress.phys.hist[q.id] || []).forEach(e => { n++; c += e.c; })); const r = subStats(x.id, u.progress).rag; if (rag[r] != null) rag[r]++; });
      if (n) topic.push({ id: codeOf(x), title: x.title, n, acc: c / n, rag });
    }));
    topic.sort((a, b) => a.acc - b.acc);
    if (topic.length) h += `<div class="card"><div class="card-head"><h2>${C.name} topics, weakest first</h2><span class="small">All answers from all users</span></div>
      <div class="ascroll"><table class="atable"><thead><tr><th>Topic</th><th>Answers</th><th>Correct</th><th>Users</th></tr></thead><tbody>
      ${topic.slice(0, 12).map(t => `<tr><td>${t.id} ${esc(t.title)}</td><td>${t.n}</td><td>${Math.round(t.acc * 100)}%</td><td class="nowrap"><span class="dotc green"></span>${t.rag.green} <span class="dotc amber"></span>${t.rag.amber} <span class="dotc red"></span>${t.rag.red}</td></tr>`).join("")}</tbody></table></div></div>`;
    }
    const qn = {};
    const tally = (id, ok) => { const r = qn[id] || (qn[id] = { n: 0, wrong: 0, users: new Set() }); r.n++; if (!ok) r.wrong++; return r; };
    users.forEach(u => {
      Object.entries(u.progress.phys.hist).forEach(([id, h]) => h.forEach(e => tally(id, e.c).users.add(u.uid)));
      u.progress.attempts.forEach(a => a.items.forEach(i => { if (i.chosen != null && !isSpec(i.id)) tally(i.id, i.correct).users.add(u.uid); }));
    });
    const missed = Object.entries(qn).filter(([id, r]) => r.n >= 3 && r.wrong && byId[id]).sort((a, b) => b[1].wrong / b[1].n - a[1].wrong / a[1].n || b[1].n - a[1].n).slice(0, 10);
    if (missed.length) h += `<div class="card"><div class="card-head"><h2>Most often answered wrongly</h2><span class="small">Questions with at least 3 answers. A question near the top may be hard, or may have a problem.</span></div>
      <div class="ascroll"><table class="atable"><thead><tr><th>Question</th><th>Answers</th><th>Wrong</th></tr></thead><tbody>
      ${missed.map(([id, r]) => { const q = byId[id], t = plain(q.q); return `<tr><td><b>${esc(id)}</b> <span class="small">${esc(q.topic || "")}</span><br><span class="small">${esc(t)}</span></td><td>${r.n} <span class="small">(${r.users.size} user${r.users.size > 1 ? "s" : ""})</span></td><td>${pct(r.wrong, r.n)}</td></tr>`; }).join("")}</tbody></table></div></div>`;
    const reports = users.flatMap(u => (u.progress.reports || []).map(r => Object.assign({ who: u.profile.displayName || u.profile.email || u.uid }, r))).sort((a, b) => (b.date || "").localeCompare(a.date || ""));
    if (reports.length) h += `<div class="card"><div class="card-head"><h2>Reported problems</h2><span class="small">${reports.length} from all users</span></div>
      <ul class="alist">${reports.map(r => `<li><b>${esc(r.id)}</b> · ${esc(r.date || "")} · ${esc(r.who)}<br>${esc(r.text)}</li>`).join("")}</ul></div>`;
    $app.innerHTML = h;
    math($app);
    window.scrollTo(0, 0);
  }
  function adminUser(uid) {
    view = { name: "admin-user", id: uid };
    chrome(false);
    const u = (adminData || []).find(x => x.uid === uid); if (!u) return adminHome();
    const p = u.progress, sum = userSummary(u);
    let h = `<button class="linkish back" data-act="admin-back">← All users</button>
      <h1>${esc(u.profile.displayName || "(no name)")}</h1>
      <p class="lede">${esc(u.profile.email || "")} · first signed in ${fmtWhen(u.profile.createdAt)} · last seen ${fmtWhen(u.profile.lastSeen)} · last practised ${fmtWhen(sum.last)}</p>
      <div class="stats"><div class="stat"><b>${sum.sessions}</b><span>sessions</span></div>
      <div class="stat"><b>${sum.physN ? pct(sum.physC, sum.physN) : "–"}</b><span>physics · ${sum.physN} answers</span></div>
      <div class="stat"><b>${sum.chemN ? pct(sum.chemC, sum.chemN) : "–"}</b><span>chemistry · ${sum.chemN} answers</span></div>
      <div class="stat"><b>${sum.statsN ? pct(sum.statsC, sum.statsN) : "–"}</b><span>stats · ${sum.statsN} answers</span></div>
      <div class="stat"><b>${sum.esatN ? pct(sum.esatC, sum.esatN) : "–"}</b><span>ESAT · ${sum.esatN} answers</span></div></div>`;
    const secs = Object.values(COURSES).flatMap(C => C.spec.filter(sec => sec.subs.some(x => C.qs.some(q => q.spec.includes(x.id)))));
    for (const sec of secs) {
      h += `<div class="card"><div class="card-head"><h2>${codeOf(sec)} ${esc(sec.title)}</h2></div><div class="tiles">${sec.subs.map(x => {
        const st = subStats(x.id, p), conf = p.phys.conf[x.id];
        return `<div class="tile ${st.rag} ${st.qs ? "" : "empty"}"><span class="tcode">${codeOf(x)}${p.phys.covered[x.id] ? ' <i class="tick">✓</i>' : ""}${conf ? ` <i class="selfc ${conf}" title="Their confidence"></i>` : ""}</span>
          <span class="ttitle">${esc(x.title)}</span><span class="tline">${tileLine(st)}</span></div>`;
      }).join("")}</div></div>`;
    }
    const done = sets().filter(x => p.sets[x.id]);
    if (done.length) h += `<div class="card"><div class="card-head"><h2>ESAT sets</h2></div><div class="ascroll"><table class="atable"><thead><tr><th>Set</th><th>Done</th><th>Best</th><th>Last</th></tr></thead><tbody>
      ${done.map(x => { const r = p.sets[x.id]; return `<tr><td>${esc(modName(x.module))} · ${esc(x.label)}</td><td>${r.done ? "✓ " + (r.date ? fmtDate(r.date) : "") : "–"}</td><td>${r.best != null ? r.best + "/" + x.qs.length : "–"}</td><td>${r.last != null ? r.last + "/" + x.qs.length : "–"}</td></tr>`; }).join("")}</tbody></table></div></div>`;
    const recent = p.attempts.slice().sort((a, b) => attemptAt(b) - attemptAt(a)).slice(0, 20);
    const title = a => a.kind === "mix" ? "Quick mix" : sessionTitle(a.kind, a.setId, a.blitz, a.course);
    if (recent.length) h += `<div class="card"><div class="card-head"><h2>Recent sessions</h2><span class="small">${p.attempts.length} in total</span></div><div class="ascroll"><table class="atable"><thead><tr><th>Date</th><th>Session</th><th>Score</th><th>Time</th></tr></thead><tbody>
      ${recent.map(a => `<tr><td class="nowrap">${a.date ? fmtDate(a.date) : ""}</td><td>${esc(title(a))}</td><td>${a.score}/${a.items.length}</td><td class="nowrap">${a.used ? fmtSec(a.used) : "–"}</td></tr>`).join("")}</tbody></table></div></div>`;
    if ((p.reports || []).length) h += `<div class="card"><div class="card-head"><h2>Reported problems</h2></div><ul class="alist">${p.reports.map(r => `<li><b>${esc(r.id)}</b> · ${esc(r.date || "")}<br>${esc(r.text)}</li>`).join("")}</ul></div>`;
    $app.innerHTML = h;
    window.scrollTo(0, 0);
  }

  function sessionTitle(kind, setId, blitz, course) {
    if (kind === "set") { const st = setById(setId); return st ? `${modName(st.module)} · ${st.label}` : "ESAT"; }
    const b = blitz ? " · Blitz" : "";
    if (kind === "ptopic") { const s = subById[setId]; return `${s ? s.course.name : "A-level Physics"} · ${s ? codeOf(s) : setId} ${s ? s.title : ""}${b}`; }
    if (kind === "pweak") return (COURSES[course] || COURSES.phys).name + " · Weakest topics" + b;
    return `Quick mix · ${LEVELS[mixLevel()].label}`;
  }

  // ------------------------------------------------------------- session
  let tick = null;
  function stopTimer() { if (tick) clearInterval(tick); tick = null; }

  function pickPhys(pool, blitz) {
    // Unseen questions first, easier ones before harder ones; then ones last answered wrongly; then the rest.
    const score = q => { const h = S.phys.hist[q.id]; if (!h || !h.length) return 0; return h[h.length - 1].c ? 2 : 1; };
    const ranked = shuffle(pool).sort((a, b) => score(a) - score(b) || (score(a) === 0 ? (a.diff || 2) - (b.diff || 2) : 0));
    let picked;
    if (blitz) {
      // half warm-up, half exam level; a topic short of exam-level questions is topped up with warm-ups
      const warm = ranked.filter(q => (q.diff || 2) < 2), exam = ranked.filter(q => (q.diff || 2) >= 2);
      const w = warm.slice(0, BLITZ.warmups);
      picked = w.concat(exam.slice(0, BLITZ.size - w.length));
      if (picked.length < BLITZ.size) picked = picked.concat(warm.slice(w.length, w.length + BLITZ.size - picked.length));
    } else picked = ranked.slice(0, SESSION_SIZE);
    return picked.sort((a, b) => (a.diff || 2) - (b.diff || 2)).map(q => q.id);
  }
  function startSession(kind, setId, full, course) {
    let qs;
    const C = kind === "ptopic" ? subById[setId].course : kind === "pweak" ? (COURSES[course] || COURSES.phys) : null;
    const blitz = (kind === "ptopic" || kind === "pweak") && !full;
    const secs = blitz ? BLITZ.seconds : SESSION_SECONDS;
    if (kind === "ptopic") {
      qs = pickPhys(C.qs.filter(q => q.spec.includes(setId)), blitz);
    } else if (kind === "pweak") {
      const subs = suggested(C).slice(0, 3).map(x => x.id);
      qs = pickPhys(C.qs.filter(q => q.spec.some(s => subs.includes(s))), blitz);
    } else if (kind === "set") {
      qs = setById(setId).qs.map(q => q.id);
    } else {
      const pool = Q.filter(q => chosenModules().includes(q.module) && q.level === mixLevel());
      const score = q => { const r = S.q[q.id]; if (!r) return 0; return r.correct < r.seen ? 1 : 2; };
      qs = shuffle(pool).sort((a, b) => score(a) - score(b)).slice(0, SESSION_SIZE).map(q => q.id);
      qs = shuffle(qs);
    }
    S.current = {
      kind, setId: setId || null,
      qs,
      order: Object.fromEntries(qs.map(id => { const o = byId[id].options.map((_, i) => i); return [id, byId[id].fixed ? o : shuffle(o)]; })),
      answers: {}, flags: {}, i: 0,
      start: Date.now(), end: Date.now() + (S.timer === "hidden" ? UNTIMED_SECONDS : secs) * 1000,
      untimed: S.timer === "hidden", spent: {}, blitz, secs,
    };
    if (C) S.current.course = C.id;
    save();
    session();
  }

  // Time spent on each question: counted while it is on screen and the page is visible, at most 10 minutes per visit.
  function flushTime(c) {
    if (!c || !c.shownId || !c.shownAt) return;
    c.spent = c.spent || {};
    c.spent[c.shownId] = (c.spent[c.shownId] || 0) + Math.min(Date.now() - c.shownAt, 600e3);
    c.shownAt = null;
  }
  document.addEventListener("visibilitychange", () => {
    const c = S.current; if (!c || document.getElementById("session-bar").hidden) return;
    if (document.hidden) flushTime(c); else if (c.shownId) c.shownAt = Date.now();
  });
  function session() {
    view = { name: "session" };
    const c = S.current; if (!c) return home();
    chrome(true);
    const q = byId[c.qs[c.i]];
    flushTime(c); c.shownId = q.id; c.shownAt = Date.now();
    const order = c.order[q.id];
    if (window.PhysTools) PhysTools.show(isSpec(q.id), { book: courseOf(q.id).book, course: courseOf(q.id).id });
    if (window.Scratch) Scratch.page(c.start, q.id, c.i + 1);
    const title = sessionTitle(c.kind, c.setId, c.blitz, c.course);
    document.getElementById("qcount").textContent = `${c.i + 1} / ${c.qs.length}`;

    let h = `<div class="dots">${c.qs.map((id, k) =>
      `<button class="dot ${c.answers[id] != null ? "answered" : ""} ${k === c.i ? "current" : ""} ${c.flags[id] ? "flagged" : ""}" data-act="go" data-i="${k}">${k + 1}</button>`).join("")}</div>
      <div class="card">
        <div class="qmeta"><span>${esc(title)}</span><span>${title.includes(q.topic) ? "" : esc(q.topic)}${isSpec(q.id) ? ` <span class="lvl" title="${courseOf(q.id).lvl}">${["", "Warm-up", "Exam level", "Challenging"][q.diff || 2]}</span>` : ""}</span></div>
        <div class="qtext">${q.q}</div>
        <div class="opts">${order.map((oi, k) =>
          `<button class="opt ${c.answers[q.id] === oi ? "sel" : ""}" data-act="pick" data-o="${oi}"><span class="L">${LETTERS[k]}</span><span>${q.options[oi]}</span></button>`).join("")}</div>
        <div class="nav">
          <div class="btn-row">
            <button class="btn ghost" data-act="prev" ${c.i === 0 ? "disabled" : ""}>Previous</button>
            <button class="btn quiet flag-btn ${c.flags[q.id] ? "on" : ""}" data-act="flag">${c.flags[q.id] ? "Flagged" : "Flag"}</button>
          </div>
          <div class="btn-row">
            ${c.i < c.qs.length - 1 ? `<button class="btn" data-act="next">Next</button>` : ""}
            <button class="btn ${c.i < c.qs.length - 1 ? "quiet" : ""}" data-act="finish">Finish</button>
          </div>
        </div>
        <div id="confirm"></div>
      </div>`;
    $app.innerHTML = h;
    math($app);
    if (!tick) { tick = setInterval(updateTimer, 250); }
    updateTimer();
  }

  // Hide or show the clock during a session. Hidden means no time limit; shown again, the countdown carries on
  // from the time that was left. The choice also becomes the setting for later sessions.
  function toggleClock() {
    const c = S.current; if (!c) return;
    if (c.untimed) {
      c.end = Date.now() + (c.left != null ? c.left : (c.secs || SESSION_SECONDS) * 1000);
      c.untimed = false;
    } else {
      c.left = Math.max(1000, c.end - Date.now());
      c.end = c.start + UNTIMED_SECONDS * 1000;
      c.untimed = true;
    }
    c.eased = true; // part of this session had no limit, so the result is recorded as untimed
    S.timer = c.untimed ? "hidden" : "countdown";
    save(); updateTimer();
  }
  function updateTimer() {
    const c = S.current; if (!c) return stopTimer();
    const left = Math.max(0, Math.ceil((c.end - Date.now()) / 1000));
    const el = document.getElementById("timer");
    el.hidden = !!c.untimed;
    el.textContent = `${Math.floor(left / 60)}:${String(left % 60).padStart(2, "0")}`;
    const clock = document.getElementById("clock"), label = c.untimed ? "Show the clock" : "Hide the clock (no time limit)";
    if (clock.title !== label) { clock.title = label; clock.classList.toggle("off", !!c.untimed); }
    clock.setAttribute("aria-label", c.untimed ? label : `${el.textContent} left. ${label}`);
    el.classList.toggle("low", left <= 120);
    if (left <= 0) finish(true);
  }

  function finish(timeUp) {
    const c = S.current; if (!c) return;
    stopTimer();
    if (window.Scratch) Scratch.end();
    const items = c.qs.map(id => {
      const chosen = c.answers[id] != null ? c.answers[id] : null;
      return { id, chosen, correct: chosen === byId[id].answer };
    });
    const score = items.filter(i => i.correct).length;
    flushTime(c);
    const untimed = !!(c.untimed || c.eased);
    const used = Math.min(untimed ? UNTIMED_SECONDS : (c.secs || SESSION_SECONDS), Math.round((Date.now() - c.start) / 1000));
    const attempt = { at: Date.now(), date: today(), kind: c.kind, setId: c.setId, items, score, used, timeUp: !!timeUp && !c.untimed, untimed, order: c.order };
    if (c.blitz) attempt.blitz = true;
    if (c.course) attempt.course = c.course;
    S.attempts.push(attempt);
    const tEnd = Date.now();
    items.forEach((it, k) => {
      // one millisecond apart, in session order, so later questions count as newer
      if (it.chosen == null || !isSpec(it.id)) return;
      const sec = Math.round(((c.spent || {})[it.id] || 0) / 1000);
      (S.phys.hist[it.id] = S.phys.hist[it.id] || []).push(Object.assign({ t: tEnd - (items.length - 1 - k), c: it.correct ? 1 : 0 }, sec ? { s: sec } : {}));
    });
    for (const it of items) {
      if (it.chosen == null) continue; // unanswered doesn't count towards topic stats
      if (isSpec(it.id)) continue;
      const r = S.q[it.id] || (S.q[it.id] = { seen: 0, correct: 0 });
      r.seen++; if (it.correct) r.correct++;
    }
    if (c.setId && c.kind === "set") {
      const st = S.sets[c.setId] || {};
      st.done = true; st.date = today(); st.last = score;
      st.best = st.best != null ? Math.max(st.best, score) : score;
      S.sets[c.setId] = st;
    }
    S.current = null;
    save();
    review(S.attempts.length - 1);
  }

  // ------------------------------------------------------------- review
  function review(idx) {
    view = { name: "review" };
    stopTimer();
    chrome(false);
    const a = S.attempts[idx];
    const title = sessionTitle(a.kind, a.setId, a.blitz, a.course);
    const again = a.kind === "set" ? `<button class="btn ghost" data-act="start" data-id="${a.setId}">Retake this set</button>`
      : a.kind === "ptopic" ? `<button class="btn ghost" data-act="pstart" data-id="${a.setId}"${a.blitz ? "" : ' data-full="1"'}>${a.blitz ? "Another blitz on this topic" : "Practise this topic again"}</button>`
      : a.kind === "pweak" ? `<button class="btn ghost" data-act="pweak" data-course="${a.course || "phys"}"${a.blitz ? "" : ' data-full="1"'}>${a.blitz ? "Another weakest-topics blitz" : "Another weakest-topics session"}</button>`
      : `<button class="btn ghost" data-act="mix">Another mix</button>`;
    const mm = `${Math.floor(a.used / 60)}:${String(a.used % 60).padStart(2, "0")}`;
    let h = `<div class="card"><div class="small">${esc(title)}</div>
      <div class="score"><b>${a.score}/${a.items.length}</b>
      <span class="small">${a.timeUp ? "Time ran out" : (a.untimed ? "Untimed · took " : "Finished in ") + mm}${a.untimed && a.items.length ? ` (about ${Math.round(a.used / a.items.length)} s a question; exam pace is ${PACE} s)` : ""} · ${a.items.filter(i => i.chosen == null).length} unanswered</span></div>
      <div class="btn-row" style="margin-top:12px">
        <button class="btn" data-act="home">${a.kind && a.kind[0] === "p" ? "Back to topics" : "Back to sets"}</button>
        ${again}
      </div></div>`;

    a.items.forEach((it, k) => {
      const q = byId[it.id]; if (!q) return;
      const order = (a.order && a.order[it.id]) || q.options.map((_, i) => i);
      const cls = it.chosen == null ? "skip" : it.correct ? "ok" : "no";
      const tag = it.chosen == null ? "Not answered" : it.correct ? "Correct" : "Incorrect";
      h += `<div class="card rq ${cls}">
        <div class="qmeta"><span>Question ${k + 1} · ${esc(q.topic)}</span><span class="tag ${cls}">${tag}</span></div>
        <div class="qtext">${q.q}</div>
        <div class="opts">${order.map((oi, j) => {
          const c = oi === q.answer ? "right" : oi === it.chosen ? "wrong" : "";
          return `<div class="opt ${c}"><span class="L">${LETTERS[j]}</span><span>${q.options[oi]}</span></div>`;
        }).join("")}</div>
        ${it.chosen != null && !it.correct && q.why && q.why[it.chosen] ? `<div class="why"><b>Your answer.</b> A common slip here: ${q.module === "chem" ? q.why[it.chosen] : esc(q.why[it.chosen])}.</div>` : ""}
        <div class="solution"><b>Solution.</b> ${q.solution}</div>
        <div class="report-row"><button class="linkish" data-act="report" data-id="${q.id}">Report a problem with this question</button><div id="rep-${q.id}"></div></div>
      </div>`;
    });
    $app.innerHTML = h;
    math($app);
    window.scrollTo(0, 0);
  }

  // ------------------------------------------------------------- events
  $app.addEventListener("click", e => {
    const b = e.target.closest("[data-act]"); if (!b) return;
    if (b.dataset.act === "admin-user") return adminUser(b.dataset.id);
    if (b.dataset.act === "admin-back") return adminHome();
    if (b.dataset.act === "admin-refresh") return adminHome(true);
    const act = b.dataset.act, c = S.current;
    switch (act) {
      case "start": startSession("set", b.dataset.id); break;
      case "tab": S.tab = b.dataset.tab; save(); home(); break;
      case "pstart": startSession("ptopic", b.dataset.id, !!b.dataset.full); break;
      case "pweak": startSession("pweak", null, !!b.dataset.full, b.dataset.course); break;
      case "sub": subView(b.dataset.id); break;
      case "covered": { const id = b.dataset.id; S.phys.covered[id] = !S.phys.covered[id]; save(); subView(id); break; }
      case "conf": { const id = b.dataset.id; S.phys.conf[id] = S.phys.conf[id] === b.dataset.v ? null : b.dataset.v; save(); subView(id); break; }
      case "years": S.phys.years = b.dataset.v; save(); home(); break;
      case "timer": S.timer = b.dataset.v === "hidden" ? "hidden" : "countdown"; save(); home(); break;
      case "option": S.phys.option = S.phys.option === b.dataset.v ? null : b.dataset.v; save(); home(); break;
      case "covall": { const sec = SPEC.concat(CSPEC, SSPEC).find(x => x.id === b.dataset.id); const all = sec.subs.every(x => S.phys.covered[x.id]); sec.subs.forEach(x => { S.phys.covered[x.id] = !all; }); save(); home(); break; }
      case "report": {
        const box = document.getElementById("rep-" + b.dataset.id);
        box.innerHTML = `<textarea id="rept-${b.dataset.id}" rows="3" placeholder="What's wrong? e.g. two answers look right, a typo, unclear wording"></textarea>
          <div class="btn-row"><button class="btn quiet" data-act="report-save" data-id="${b.dataset.id}">Save report</button></div>`;
        break;
      }
      case "report-save": {
        const t = document.getElementById("rept-" + b.dataset.id).value.trim(); if (!t) break;
        (S.reports = S.reports || []).push({ id: b.dataset.id, date: today(), text: t }); save();
        document.getElementById("rep-" + b.dataset.id).innerHTML = `<p class="note">Saved. It's included when you export progress.</p>`;
        break;
      }
      case "mix": startSession("mix"); break;
      case "resume": session(); break;
      case "abandon": S.current = null; save(); home(); break;
      case "home": home(); break;
      case "mixlevel": S.mixLevel = b.dataset.id; save(); home(); break;
      case "mod": {
        let m = chosenModules().slice();
        const id = b.dataset.id;
        m = m.includes(id) ? m.filter(x => x !== id) : m.concat(id);
        S.modules = m.length ? MODULES.map(x => x.id).filter(x => m.includes(x)) : null;
        save(); home(); break;
      }
      case "toggle": {
        const st = S.sets[b.dataset.id] || {};
        st.done = !st.done;
        if (st.done && !st.date) st.date = today();
        S.sets[b.dataset.id] = st;
        save(); home(); break;
      }
      case "pick": {
        const id = c.qs[c.i], o = +b.dataset.o;
        c.answers[id] = c.answers[id] === o ? null : o;
        save(); session(); break;
      }
      case "flag": { const id = c.qs[c.i]; c.flags[id] = !c.flags[id]; save(); session(); break; }
      case "go": c.i = +b.dataset.i; save(); session(); break;
      case "prev": c.i = Math.max(0, c.i - 1); save(); session(); break;
      case "next": c.i = Math.min(c.qs.length - 1, c.i + 1); save(); session(); break;
      case "finish": {
        const left = c.qs.filter(id => c.answers[id] == null).length;
        const flagged = c.qs.filter(id => c.flags[id]).length;
        if (!left && !flagged) { finish(false); break; }
        const parts = [];
        if (left) parts.push(`${left} unanswered`);
        if (flagged) parts.push(`${flagged} flagged`);
        document.getElementById("confirm").innerHTML = `<div class="confirm"><p>You have ${parts.join(" and ")}. There's no penalty for wrong answers, so it's worth guessing.</p>
          <div class="btn-row"><button class="btn" data-act="finish-now">Finish anyway</button><button class="btn quiet" data-act="cancel">Keep going</button></div></div>`;
        break;
      }
      case "finish-now": finish(false); break;
      case "cancel": document.getElementById("confirm").innerHTML = ""; break;
      case "export": {
        const blob = new Blob([JSON.stringify(Object.assign({}, S, { current: null, owner: undefined }), null, 1)], { type: "application/json" });
        const a = document.createElement("a");
        a.href = URL.createObjectURL(blob); a.download = `revision-progress-${today()}.json`;
        document.body.appendChild(a); a.click(); a.remove();
        break;
      }
      case "import": document.getElementById("import-file").click(); break;
      case "reset": {
        if (b.dataset.armed) {
          // Signed in, the reset is recorded so the cloud copy and other devices drop the older progress too.
          const owner = S.owner; S = blank();
          if (window.RevisionApp.signedIn) Object.assign(S, { owner, resetAt: Date.now(), saved: Date.now() });
          save(); home();
        }
        else { b.dataset.armed = "1"; b.textContent = window.RevisionApp.signedIn ? "Tap again to erase all progress, on every device" : "Tap again to erase all progress"; }
        break;
      }
    }
  });

  $app.addEventListener("change", e => {
    if (e.target.id !== "import-file" || !e.target.files[0]) return;
    const r = new FileReader();
    r.onload = () => {
      try {
        const d = JSON.parse(r.result);
        if (!d || d.version !== 1) throw new Error();
        // Signed in, the imported file is merged with the account's progress rather than replacing it.
        const owner = S.owner;
        S = Object.assign(Progress.normalize(d), { current: null, owner, saved: Date.now() });
        if (!owner) delete S.owner;
        save(); home();
        document.getElementById("tool-msg").textContent = window.RevisionApp.signedIn ? "Progress imported and merged with your account." : "Progress imported.";
      } catch (err) { document.getElementById("tool-msg").textContent = "That file isn't a progress export from this site."; }
    };
    r.readAsText(e.target.files[0]);
  });

  document.getElementById("clock").addEventListener("click", toggleClock);
  document.getElementById("home-link").addEventListener("click", e => { e.preventDefault(); home(); });
  document.getElementById("tabs").addEventListener("click", e => {
    if (e.target.closest("#admin-tab")) return adminHome();
    const b = e.target.closest("[data-tab]"); if (!b) return;
    S.tab = b.dataset.tab; save(); home();
  });

  $app.addEventListener("keydown", e => { const r = e.target.closest("tr[data-act=admin-user]"); if (r && e.key === "Enter") adminUser(r.dataset.id); });

  // Keyboard: A–H pick, arrows move
  document.addEventListener("keydown", e => {
    const c = S.current;
    if (!c || document.getElementById("session-bar").hidden || e.metaKey || e.ctrlKey || e.altKey || /TEXTAREA|INPUT/.test(e.target.tagName)) return;
    const k = e.key.toUpperCase();
    const q = byId[c.qs[c.i]];
    const pos = LETTERS.indexOf(k);
    if (pos >= 0 && k.length === 1 && pos < q.options.length) {
      const o = c.order[q.id][pos]; c.answers[q.id] = c.answers[q.id] === o ? null : o; save(); session();
    } else if (e.key === "ArrowRight" && c.i < c.qs.length - 1) { c.i++; save(); session(); }
    else if (e.key === "ArrowLeft" && c.i > 0) { c.i--; save(); session(); }
  });

  // Resume a session after a reload; if its time ran out while away, mark it finished.
  if (S.current) {
    if (S.current.end <= Date.now()) finish(true); else session();
  } else home();
})();
