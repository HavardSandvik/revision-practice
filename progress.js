// Progress data: the blank shape, migration, and merging two copies (this browser and the cloud).
// Plain script, no build step. Used by app.js and sync.js; also loads in Node for tests.
(function (root) {
  "use strict";

  function blankPhys() { return { covered: {}, conf: {}, hist: {}, option: null, years: "12" }; }
  function blank() { return { version: 1, tab: "esat", sets: {}, attempts: [], q: {}, modules: null, current: null, phys: blankPhys(), reports: [] }; }

  // Set ids gained a level tag ("m1-1" became "m1-f1") when ESAT-level sets were added.
  function migrate(s) {
    for (const k of Object.keys(s.sets)) {
      const m = k.match(/^([a-z0-9]+)-(\d+)$/);
      if (m) { s.sets[`${m[1]}-f${m[2]}`] = s.sets[k]; delete s.sets[k]; }
    }
    for (const a of s.attempts) { const m = a.setId && a.setId.match(/^([a-z0-9]+)-(\d+)$/); if (m) a.setId = `${m[1]}-f${m[2]}`; }
    return s;
  }

  // Any saved or exported copy -> a full state object (fresh objects, input untouched).
  function normalize(d) {
    const s = Object.assign(blank(), JSON.parse(JSON.stringify(d || {})));
    s.sets = s.sets || {}; s.attempts = s.attempts || []; s.q = s.q || {}; s.reports = s.reports || [];
    s.phys = Object.assign(blankPhys(), s.phys);
    for (const k of ["covered", "conf", "hist"]) s.phys[k] = s.phys[k] || {};
    return migrate(s);
  }

  // JSON with sorted keys, so two copies compare equal whatever order their keys came back in.
  function stable(v) {
    if (Array.isArray(v)) return "[" + v.map(x => x === undefined ? "null" : stable(x)).join(",") + "]";
    if (v && typeof v === "object") return "{" + Object.keys(v).sort().filter(k => v[k] !== undefined).map(k => JSON.stringify(k) + ":" + stable(v[k])).join(",") + "}";
    return JSON.stringify(v);
  }

  // Attempts made since cloud sync carry `at` (ms). Older ones are identified by their contents.
  const attemptKey = a => a.at ? "t" + a.at
    : ["d", a.date, a.kind, a.setId || "", a.used, a.score, (a.items || []).map(i => i.id + ":" + i.chosen).join(",")].join("|");
  const attemptTime = a => a.at || Date.parse(a.date + "T00:00:00Z") || 0;
  const histKey = e => e.t + ":" + e.c + ":" + (e.s || 0);

  // Per-key: the newer copy's value wins where it has one (so un-ticking sticks), otherwise the older copy's.
  function byKey(newer, older, ok) {
    const out = ok ? Object.assign({}, older) : {};
    for (const k of Object.keys(newer)) if (newer[k] != null || !(k in out)) out[k] = newer[k];
    return out;
  }

  // Merge two copies without losing answers: attempts and answer history are unioned (deduplicated),
  // best scores take the maximum, and settings come from the copy saved more recently.
  // `local` keeps its in-progress session. A "reset everything" while signed in (resetAt) drops older data.
  function merge(local, other) {
    const x = normalize(local), y = normalize(other);
    const [newer, older] = (x.saved || 0) >= (y.saved || 0) ? [x, y] : [y, x];
    const resetAt = Math.max(x.resetAt || 0, y.resetAt || 0);
    const ok = (older.saved || 0) >= resetAt; // older copy predates a reset: keep only what's timestamped after it

    const out = Object.assign(blank(), ok ? older : {}, newer);
    out.saved = Math.max(x.saved || 0, y.saved || 0) || undefined;
    out.resetAt = resetAt || undefined;
    out.current = (local && local.current) || null;
    out.owner = x.owner || y.owner || undefined;

    const seen = new Map();
    for (const a of newer.attempts.concat(older.attempts)) {
      if (attemptTime(a) < resetAt) continue;
      const k = attemptKey(a); if (!seen.has(k)) seen.set(k, a);
    }
    out.attempts = [...seen.entries()].sort((p, q) => attemptTime(p[1]) - attemptTime(q[1]) || (p[0] < q[0] ? -1 : p[0] > q[0] ? 1 : 0)).map(p => p[1]);

    // ESAT per-question counts follow from the attempts; keep the higher if a copy has more.
    const q = {};
    for (const a of out.attempts) for (const it of a.items || []) {
      if (it.chosen == null || /^(P|ST)\d/.test(it.id)) continue; // physics and stats are counted in phys.hist
      const r = q[it.id] || (q[it.id] = { seen: 0, correct: 0 }); r.seen++; if (it.correct) r.correct++;
    }
    for (const src of ok ? [newer, older] : [newer]) for (const [id, r] of Object.entries(src.q)) {
      const t = q[id] || (q[id] = { seen: 0, correct: 0 });
      t.seen = Math.max(t.seen, r.seen || 0); t.correct = Math.max(t.correct, r.correct || 0);
    }
    out.q = q;

    out.sets = {};
    for (const id of new Set(Object.keys(newer.sets).concat(ok ? Object.keys(older.sets) : []))) {
      const n = newer.sets[id], o = ok ? older.sets[id] : null;
      if (!n || !o) { out.sets[id] = Object.assign({}, n || o); continue; }
      const later = (o.date || "") > (n.date || "") ? o : n;
      const best = [n.best, o.best].filter(v => v != null);
      out.sets[id] = Object.assign({}, o, n, { done: later.done, date: later.date, last: later.last }, best.length ? { best: Math.max(...best) } : {});
    }

    const rep = new Map();
    for (const r of newer.reports.concat(ok ? older.reports : [])) { const k = r.id + "|" + r.date + "|" + r.text; if (!rep.has(k)) rep.set(k, r); }
    out.reports = [...rep.values()];

    out.phys = Object.assign(blankPhys(), ok ? older.phys : {}, newer.phys);
    out.phys.covered = byKey(newer.phys.covered, older.phys.covered, ok);
    out.phys.conf = byKey(newer.phys.conf, older.phys.conf, ok);
    out.phys.hist = {};
    for (const id of new Set(Object.keys(x.phys.hist).concat(Object.keys(y.phys.hist)))) {
      const m = new Map();
      for (const e of (x.phys.hist[id] || []).concat(y.phys.hist[id] || [])) if (e.t >= resetAt && !m.has(histKey(e))) m.set(histKey(e), e);
      if (m.size) out.phys.hist[id] = [...m.values()].sort((a, b) => a.t - b.t);
    }
    for (const k of Object.keys(out)) if (out[k] === undefined) delete out[k];
    return out;
  }

  // Cloud layout: one document per chunk, each well under Firestore's 1 MiB limit.
  //   main            everything except attempts and the physics answer history
  //   attempts-YYYY-MM sessions finished that month
  //   hist-P31-YYYY-MM answer history by topic, per section and month (physics P3x, statistics ST1-ST5)
  function toChunks(s) {
    s = normalize(s);
    const main = Object.assign({}, s, { current: null, attempts: null, phys: Object.assign({}, s.phys, { hist: null }) });
    delete main.current; delete main.attempts; delete main.phys.hist;
    const chunks = { main: { data: main } };
    for (const a of s.attempts) {
      const id = "attempts-" + (String(a.date || "").slice(0, 7) || "undated");
      (chunks[id] = chunks[id] || { attempts: [] }).attempts.push(a);
    }
    for (const [qid, h] of Object.entries(s.phys.hist)) for (const e of h) {
      const id = "hist-" + qid.slice(0, 3) + "-" + new Date(e.t).toISOString().slice(0, 7);
      const c = (chunks[id] = chunks[id] || { hist: {} }).hist;
      (c[qid] = c[qid] || []).push(e);
    }
    return chunks;
  }
  function fromChunks(chunks) {
    const main = (chunks.main && chunks.main.data) || {};
    const s = normalize(main);
    s.attempts = []; s.phys.hist = {};
    const ids = Object.keys(chunks).sort();
    for (const id of ids) if (id.startsWith("attempts-")) s.attempts.push(...(chunks[id].attempts || []));
    for (const id of ids) if (id.startsWith("hist-")) for (const [qid, h] of Object.entries(chunks[id].hist || {})) (s.phys.hist[qid] = s.phys.hist[qid] || []).push(...h);
    for (const h of Object.values(s.phys.hist)) h.sort((a, b) => a.t - b.t);
    s.attempts.sort((a, b) => attemptTime(a) - attemptTime(b));
    return s;
  }

  const api = { blank, blankPhys, migrate, normalize, merge, stable, toChunks, fromChunks, attemptKey };
  if (typeof module === "object" && module.exports) module.exports = api; else root.Progress = api;
})(this);
