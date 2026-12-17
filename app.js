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
  const KEY = "esat-practice-v1";
  const LETTERS = "ABCDEFGH";
  const LEVELS = {
    foundation: { label: "Foundation", tag: "f", note: "Easier than the real test: for building confidence" },
    esat: { label: "ESAT level", tag: "e", note: "Real test standard" },
  };

  const Q = window.QUESTIONS || [];
  const PQ = window.PHYS_QUESTIONS || [];
  const SPEC = window.PHYS_SPEC || [];
  const byId = Object.fromEntries(Q.concat(PQ).map(q => [q.id, q]));
  const subById = {};
  SPEC.forEach(sec => sec.subs.forEach(s => { subById[s.id] = Object.assign({ section: sec }, s); }));
  const isPhys = id => byId[id] && byId[id].module === "aphys";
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
    document.getElementById("tabs").hidden = inSession;
    document.getElementById("foot").hidden = inSession;
    document.querySelectorAll("#tabs [data-tab]").forEach(b => b.classList.toggle("on", b.dataset.tab === (S.tab || "esat")));
  }
  function home() {
    view = { name: "home" };
    stopTimer();
    chrome(false);
    if (S.tab === "phys") return physHome();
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
    return `<div class="card"><div class="card-head"><h2>Clock</h2><span class="small">${hidden ? "No countdown and no time limit. The time each question takes is still recorded." : "A 15-minute countdown at exam pace."}</span></div>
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
  function subStats(id) {
    const qs = PQ.filter(q => q.spec.includes(id));
    const ev = [];
    qs.forEach(q => (S.phys.hist[q.id] || []).forEach(e => ev.push({ id: q.id, t: e.t, c: e.c, s: e.s, ex: (q.diff || 1) >= 2 })));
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
  function visibleSections() {
    return SPEC.filter(sec => sec.option ? (S.phys.years !== "12" && S.phys.option === sec.id) : (sec.year === 12 || S.phys.years !== "12"));
  }
  // Weakest first among covered topics that have questions: red, amber, not enough data, nearly secure, then greens about to fade.
  function suggested() {
    const subs = [];
    visibleSections().forEach(sec => sec.subs.forEach(s => {
      const st = subStats(s.id);
      if (st.qs) subs.push(Object.assign({ id: s.id, title: s.title, covered: !!S.phys.covered[s.id] }, st));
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
  function physHome() {
    const secs = visibleSections();
    const counts = { green: 0, amber: 0, red: 0, grey: 0 };
    let covered = 0, total = 0;
    secs.forEach(sec => sec.subs.forEach(s => { total++; if (S.phys.covered[s.id]) covered++; counts[subStats(s.id).rag]++; }));
    const sug = suggested().slice(0, 3);

    let h = `<h1>A-level Physics</h1>
      <p class="lede">AQA specification (7408). Practise by topic in 15-minute sessions of up to ${SESSION_SIZE} multiple-choice questions. The data booklet and a calculator are available in each session.
      Each topic turns <b>green</b>, <b>amber</b> or <b>red</b> from your recent answers once you've answered at least ${RULE.minRated} questions on it. Green needs ${Math.round(RULE.green * 100)}% or more on at least ${RULE.minGreen} different questions, including exam-style ones, taking no more than about ${fmtSec(Math.round(RULE.slow * PACE))} on a typical exam-style question, and fades back to amber after ${RULE.fadeDays / 7} weeks without practice.</p>`;
    h += inProgressCard();
    h += `<div class="stats">
      <div class="stat"><b>${covered}/${total}</b><span>topics covered in class</span></div>
      <div class="stat"><b><span class="dotc green"></span>${counts.green} <span class="dotc amber"></span>${counts.amber} <span class="dotc red"></span>${counts.red}</b><span>secure · getting there · needs work</span></div>
      <div class="stat"><b>${PQ.length}</b><span>questions available</span></div>
    </div>`;
    h += `<div class="card"><div class="card-head"><h2>Suggested next</h2><span class="small">${Object.values(S.phys.covered).some(Boolean) ? "Your weakest covered topics" : "Mark topics as covered to focus this"}</span></div>
      ${sug.length ? `<ul class="sug">${sug.map(s => `<li><span class="dotc ${s.rag}"></span>${s.id} ${esc(s.title)} <span class="small">· ${tileLine(s)}</span></li>`).join("")}</ul>
      <button class="btn" data-act="pweak">Start 15 minutes on these</button>` : `<p class="note">No questions available for the topics shown yet.</p>`}</div>`;
    h += `<div class="card"><div class="card-head"><h2>Show</h2></div>
      <div class="chips">
        <button class="chip ${S.phys.years === "12" ? "on" : ""}" data-act="years" data-v="12">Year 12 content</button>
        <button class="chip ${S.phys.years !== "12" ? "on" : ""}" data-act="years" data-v="all">Year 12 and 13</button>
      </div>
      ${S.phys.years !== "12" ? `<div class="small" style="margin:2px 0 6px">Option topic (your school takes one)</div><div class="chips">${SPEC.filter(x => x.option).map(x => `<button class="chip ${S.phys.option === x.id ? "on" : ""}" data-act="option" data-v="${x.id}">${x.id} ${x.title}</button>`).join("")}</div>` : ""}
      <div class="legend"><span><i class="sw green"></i>Secure (80%+, including exam level)</span><span><i class="sw amber"></i>Getting there (50–80%, or not yet confirmed)</span><span><i class="sw red"></i>Needs work (under 50%)</span><span><i class="sw grey"></i>Not enough data</span><span><i class="tick">✓</i>Covered in class</span></div></div>`;

    for (const sec of secs) {
      const nq = PQ.filter(q => q.spec.some(s => s.startsWith(sec.id + "."))).length;
      const allCov = sec.subs.every(x => S.phys.covered[x.id]);
      h += `<div class="card"><div class="card-head"><h2>${sec.id} ${esc(sec.title)}</h2>
        <span class="small">${sec.year === 13 ? "Year 13" : "Year 12"} · ${nq ? nq + " questions" : "questions coming soon"} · <button class="linkish" data-act="covall" data-id="${sec.id}">${allCov ? "Unmark all" : "Mark all covered"}</button></span></div>
        <div class="tiles">${sec.subs.map(s => {
          const st = subStats(s.id), conf = S.phys.conf[s.id];
          return `<button class="tile ${st.rag} ${st.qs ? "" : "empty"}" data-act="sub" data-id="${s.id}">
            <span class="tcode">${s.id}${S.phys.covered[s.id] ? ' <i class="tick">✓</i>' : ""}${conf ? ` <i class="selfc ${conf}" title="Your confidence"></i>` : ""}</span>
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
    const s = subById[id], st = subStats(id), conf = S.phys.conf[id];
    const qs = PQ.filter(q => q.spec.includes(id));
    const hist = qs.flatMap(q => (S.phys.hist[q.id] || []));
    const total = hist.length, right = hist.filter(e => e.c).length;
    const mismatch = conf === "green" && (st.rag === "red" || st.rag === "amber") ? "You feel confident, but recent answers are weaker: worth checking for a misconception."
      : conf === "red" && st.rag === "green" ? "Your answers are strong. You may know this better than you think." : "";
    let h = `<button class="linkish back" data-act="home">← All topics</button>
      <div class="card"><div class="small">${s.section.id} ${esc(s.section.title)}</div>
      <h1 style="margin-top:2px">${s.id} ${esc(s.title)}</h1>
      <div class="ragline"><span class="pill ${st.rag}">${ragLabel(st)}</span>
        <span class="small">${st.n ? `${Math.round(st.acc * 100)}% on recent answers (newer answers count more) · ${right}/${total} correct overall` : "Not practised yet"}${st.n && st.n < RULE.minRated ? ` · ${RULE.minRated - st.n} more answer${RULE.minRated - st.n > 1 ? "s" : ""} for a rating` : ""}</span></div>
      ${st.why ? `<p class="note" style="margin:8px 0 0">${esc(st.why)}. Green needs ${Math.round(RULE.green * 100)}%+ on at least ${RULE.minGreen} different questions, including exam-style ones at no more than about ${fmtSec(Math.round(RULE.slow * PACE))} each, and practice in the last ${RULE.fadeDays / 7} weeks.</p>` : ""}
      <div class="btn-row" style="margin-top:14px">
        ${qs.length ? `<button class="btn" data-act="pstart" data-id="${id}">Practise (${Math.min(qs.length, SESSION_SIZE)} questions, 15 min)</button>` : `<span class="note">Questions for this topic are coming soon.</span>`}
        <button class="btn quiet ${S.phys.covered[id] ? "on" : ""}" data-act="covered" data-id="${id}">${S.phys.covered[id] ? "✓ Covered in class" : "Mark as covered in class"}</button>
      </div></div>
      <div class="card"><div class="card-head"><h2>How confident do you feel?</h2><span class="small">Your own rating, shown next to your scores</span></div>
        <div class="chips">${[["green", "Confident"], ["amber", "Unsure"], ["red", "Not confident"]].map(([v, l]) => `<button class="chip conf-${v} ${conf === v ? "on" : ""}" data-act="conf" data-id="${id}" data-v="${v}">${l}</button>`).join("")}</div>
        ${mismatch ? `<p class="note">${mismatch}</p>` : ""}</div>`;
    $app.innerHTML = h;
    window.scrollTo(0, 0);
  }
  function sessionTitle(kind, setId) {
    if (kind === "set") { const st = setById(setId); return st ? `${modName(st.module)} · ${st.label}` : "ESAT"; }
    if (kind === "ptopic") { const s = subById[setId]; return `A-level Physics · ${setId} ${s ? s.title : ""}`; }
    if (kind === "pweak") return "A-level Physics · Weakest topics";
    return `Quick mix · ${LEVELS[mixLevel()].label}`;
  }

  // ------------------------------------------------------------- session
  let tick = null;
  function stopTimer() { if (tick) clearInterval(tick); tick = null; }

  function pickPhys(pool) {
    // Unseen questions first, easier ones before harder ones; then ones last answered wrongly; then the rest.
    const score = q => { const h = S.phys.hist[q.id]; if (!h || !h.length) return 0; return h[h.length - 1].c ? 2 : 1; };
    const picked = shuffle(pool).sort((a, b) => score(a) - score(b) || (score(a) === 0 ? (a.diff || 2) - (b.diff || 2) : 0)).slice(0, SESSION_SIZE);
    return picked.sort((a, b) => (a.diff || 2) - (b.diff || 2)).map(q => q.id);
  }
  function startSession(kind, setId) {
    let qs;
    if (kind === "ptopic") {
      qs = pickPhys(PQ.filter(q => q.spec.includes(setId)));
    } else if (kind === "pweak") {
      const subs = suggested().slice(0, 3).map(x => x.id);
      qs = pickPhys(PQ.filter(q => q.spec.some(s => subs.includes(s))));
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
      start: Date.now(), end: Date.now() + (S.timer === "hidden" ? UNTIMED_SECONDS : SESSION_SECONDS) * 1000,
      untimed: S.timer === "hidden", spent: {},
    };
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
    if (window.PhysTools) PhysTools.show(isPhys(q.id));
    const title = sessionTitle(c.kind, c.setId);
    document.getElementById("qcount").textContent = `${c.i + 1} / ${c.qs.length}`;

    let h = `<div class="dots">${c.qs.map((id, k) =>
      `<button class="dot ${c.answers[id] != null ? "answered" : ""} ${k === c.i ? "current" : ""} ${c.flags[id] ? "flagged" : ""}" data-act="go" data-i="${k}">${k + 1}</button>`).join("")}</div>
      <div class="card">
        <div class="qmeta"><span>${esc(title)}</span><span>${title.includes(q.topic) ? "" : esc(q.topic)}${isPhys(q.id) ? ` <span class="lvl" title="Difficulty compared with AQA exam questions">${["", "Warm-up", "Exam level", "Challenging"][q.diff || 2]}</span>` : ""}</span></div>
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

  function updateTimer() {
    const c = S.current; if (!c) return stopTimer();
    const left = Math.max(0, Math.ceil((c.end - Date.now()) / 1000));
    const el = document.getElementById("timer");
    el.hidden = !!c.untimed;
    el.textContent = `${Math.floor(left / 60)}:${String(left % 60).padStart(2, "0")}`;
    el.classList.toggle("low", left <= 120);
    if (left <= 0) finish(true);
  }

  function finish(timeUp) {
    const c = S.current; if (!c) return;
    stopTimer();
    const items = c.qs.map(id => {
      const chosen = c.answers[id] != null ? c.answers[id] : null;
      return { id, chosen, correct: chosen === byId[id].answer };
    });
    const score = items.filter(i => i.correct).length;
    flushTime(c);
    const used = Math.min(c.untimed ? UNTIMED_SECONDS : SESSION_SECONDS, Math.round((Date.now() - c.start) / 1000));
    const attempt = { at: Date.now(), date: today(), kind: c.kind, setId: c.setId, items, score, used, timeUp: !!timeUp && !c.untimed, untimed: !!c.untimed, order: c.order };
    S.attempts.push(attempt);
    const tEnd = Date.now();
    items.forEach((it, k) => {
      // one millisecond apart, in session order, so later questions count as newer
      if (it.chosen == null || !isPhys(it.id)) return;
      const sec = Math.round(((c.spent || {})[it.id] || 0) / 1000);
      (S.phys.hist[it.id] = S.phys.hist[it.id] || []).push(Object.assign({ t: tEnd - (items.length - 1 - k), c: it.correct ? 1 : 0 }, sec ? { s: sec } : {}));
    });
    for (const it of items) {
      if (it.chosen == null) continue; // unanswered doesn't count towards topic stats
      if (isPhys(it.id)) {
        continue;
      }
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
    const title = sessionTitle(a.kind, a.setId);
    const again = a.kind === "set" ? `<button class="btn ghost" data-act="start" data-id="${a.setId}">Retake this set</button>`
      : a.kind === "ptopic" ? `<button class="btn ghost" data-act="pstart" data-id="${a.setId}">Practise this topic again</button>`
      : a.kind === "pweak" ? `<button class="btn ghost" data-act="pweak">Another weakest-topics session</button>`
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
        ${it.chosen != null && !it.correct && q.why && q.why[it.chosen] ? `<div class="why"><b>Your answer.</b> A common slip here: ${esc(q.why[it.chosen])}.</div>` : ""}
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
    const act = b.dataset.act, c = S.current;
    switch (act) {
      case "start": startSession("set", b.dataset.id); break;
      case "tab": S.tab = b.dataset.tab; save(); home(); break;
      case "pstart": startSession("ptopic", b.dataset.id); break;
      case "pweak": startSession("pweak"); break;
      case "sub": subView(b.dataset.id); break;
      case "covered": { const id = b.dataset.id; S.phys.covered[id] = !S.phys.covered[id]; save(); subView(id); break; }
      case "conf": { const id = b.dataset.id; S.phys.conf[id] = S.phys.conf[id] === b.dataset.v ? null : b.dataset.v; save(); subView(id); break; }
      case "years": S.phys.years = b.dataset.v; save(); home(); break;
      case "timer": S.timer = b.dataset.v === "hidden" ? "hidden" : "countdown"; save(); home(); break;
      case "option": S.phys.option = S.phys.option === b.dataset.v ? null : b.dataset.v; save(); home(); break;
      case "covall": { const sec = SPEC.find(x => x.id === b.dataset.id); const all = sec.subs.every(x => S.phys.covered[x.id]); sec.subs.forEach(x => { S.phys.covered[x.id] = !all; }); save(); home(); break; }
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

  document.getElementById("home-link").addEventListener("click", e => { e.preventDefault(); home(); });
  document.getElementById("tabs").addEventListener("click", e => {
    const b = e.target.closest("[data-tab]"); if (!b) return;
    S.tab = b.dataset.tab; save(); home();
  });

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
