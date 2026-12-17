// Tests for progress.js (merging this browser's copy with the cloud copy). Run: node tools/progress_test.js
const assert = require("assert");
const P = require("../progress.js");

const att = (at, date, ids, extra) => Object.assign({ at, date, kind: "set", setId: "m1-f1", items: ids.map(([id, ch, ok]) => ({ id, chosen: ch, correct: ok })), score: ids.filter(i => i[2]).length, used: 300 }, extra);
const legacy = a => { const b = Object.assign({}, a); delete b.at; return b; };

// 1. Union of attempts and answer history, deduplicated; ESAT counts recomputed.
const a1 = att(1000, "2026-11-01", [["M1-01", 2, true], ["P31-101", 0, true]]);
const a2 = att(2000, "2026-11-02", [["M1-02", 1, false]]);
const a3 = att(3000, "2026-12-01", [["M1-01", 1, false]]);
const local = Object.assign(P.blank(), { saved: 10, attempts: [a1, a2], q: { "M1-01": { seen: 1, correct: 1 }, "M1-02": { seen: 1, correct: 0 } },
  phys: Object.assign(P.blankPhys(), { hist: { "P31-101": [{ t: 1000, c: 1, s: 40 }] }, covered: { "3.1.1": true } }), sets: { "m1-f1": { done: true, date: "2026-11-02", best: 6, last: 6 } },
  current: { qs: ["x"] }, tab: "phys" });
const cloud = Object.assign(P.blank(), { saved: 20, attempts: [a1, a3], q: { "M1-01": { seen: 2, correct: 1 } },
  phys: Object.assign(P.blankPhys(), { hist: { "P31-101": [{ t: 1000, c: 1, s: 40 }, { t: 5000, c: 0 }], "P35-101": [{ t: 6000, c: 1 }] }, covered: { "3.1.1": false, "3.5.1.1": true } }),
  sets: { "m1-f1": { done: true, date: "2026-12-01", best: 4, last: 4 } }, reports: [{ id: "M1-01", date: "2026-12-01", text: "typo" }], tab: "esat" });
const m = P.merge(local, cloud);
assert.deepStrictEqual(m.attempts.map(a => a.at), [1000, 2000, 3000]);
assert.deepStrictEqual(m.q, { "M1-01": { seen: 2, correct: 1 }, "M1-02": { seen: 1, correct: 0 } });
assert.deepStrictEqual(m.phys.hist["P31-101"].map(e => e.t), [1000, 5000]);
assert.ok(m.phys.hist["P35-101"]);
assert.deepStrictEqual(m.sets["m1-f1"], { done: true, date: "2026-12-01", best: 6, last: 4 });
assert.strictEqual(m.tab, "esat", "settings from the newer copy");
assert.deepStrictEqual(m.phys.covered, { "3.1.1": false, "3.5.1.1": true }, "newer un-tick wins, keys unioned");
assert.deepStrictEqual(m.current, { qs: ["x"] }, "local session kept");
assert.strictEqual(m.reports.length, 1);
assert.strictEqual(m.saved, 20);

// 2. Idempotent and symmetric in content.
assert.strictEqual(P.stable(P.merge(m, cloud)), P.stable(m));
const strip = s => { s = Object.assign({}, s); delete s.current; return P.stable(s); };
assert.strictEqual(strip(P.merge(cloud, local)), strip(m));

// 3. Legacy attempts (no `at`) dedupe by content, even after a round trip with reordered keys.
const l1 = legacy(a1), l1b = JSON.parse(P.stable(l1));
const m3 = P.merge(Object.assign(P.blank(), { attempts: [l1] }), Object.assign(P.blank(), { attempts: [l1b, legacy(a2)] }));
assert.strictEqual(m3.attempts.length, 2);
assert.deepStrictEqual(m3.q["M1-01"], { seen: 1, correct: 1 });

// 4. Chunks round-trip; main has no attempts/hist/current.
const ch = P.toChunks(m);
assert.deepStrictEqual(Object.keys(ch).sort(), ["attempts-2026-11", "attempts-2026-12", "hist-P31-1970-01", "hist-P35-1970-01", "main"]);
assert.ok(!("attempts" in ch.main.data) && !("hist" in ch.main.data.phys) && !("current" in ch.main.data));
const back = P.fromChunks(JSON.parse(JSON.stringify(ch)));
assert.strictEqual(strip(back), strip(m));

// 5. Empty cloud: local is unchanged in content.
assert.strictEqual(strip(P.merge(local, P.fromChunks({}))), strip(P.normalize(local)));

// 6. Reset while signed in: older data on other copies is dropped, newer kept.
const reset = Object.assign(P.blank(), { resetAt: 2500, saved: 2500 });
const after = att(4000, "2026-12-02", [["M2-01", 0, true]]);
const stale = Object.assign(P.normalize(m), { saved: 2400 });
stale.attempts.push(after);
const m6 = P.merge(stale, reset);
assert.deepStrictEqual(m6.attempts.map(a => a.at), [3000, 4000]);
assert.deepStrictEqual(Object.keys(m6.phys.hist), ["P31-101", "P35-101"]);
assert.deepStrictEqual(m6.sets, {});
assert.deepStrictEqual(m6.reports, []);
assert.deepStrictEqual(Object.keys(m6.q).sort(), ["M1-01", "M2-01"]);

// 7. Old exports (pre-level set ids) are migrated.
const old = Object.assign(P.blank(), { sets: { "m1-1": { done: true } }, attempts: [{ date: "2026-01-01", kind: "set", setId: "m1-1", items: [] }] });
const m7 = P.merge(old, P.blank());
assert.ok(m7.sets["m1-f1"] && m7.attempts[0].setId === "m1-f1");

// 8. Size: a heavy year of use stays well under 1 MiB per chunk.
const big = P.blank();
for (let d = 0; d < 365; d++) for (let k = 0; k < 6; k++) {
  const date = new Date(Date.UTC(2026, 0, 1 + d)).toISOString().slice(0, 10);
  big.attempts.push(Object.assign(att(Date.UTC(2026, 0, 1 + d) + k * 1e5, date, Array.from({ length: 10 }, (_, i) => ["P34-" + (100 + i), 1, true])), { order: Object.fromEntries(Array.from({ length: 10 }, (_, i) => ["P34-" + (100 + i), [3, 1, 0, 2]])) }));
  for (let i = 0; i < 10; i++) (big.phys.hist["P34-" + (100 + ((d * 6 + k + i) % 120))] = big.phys.hist["P34-" + (100 + ((d * 6 + k + i) % 120))] || []).push({ t: Date.UTC(2026, 0, 1 + d) + k * 1e5 + i, c: 1, s: 75 });
}
const sizes = Object.entries(P.toChunks(big)).map(([id, c]) => [id, JSON.stringify(c).length]);
const max = Math.max(...sizes.map(s => s[1]));
assert.strictEqual(P.stable(P.fromChunks(JSON.parse(JSON.stringify(P.toChunks(big))))), P.stable(P.normalize(big)));
assert.ok(max < 200e3, "largest chunk " + max);

console.log("progress.js: all tests passed; largest chunk in a heavy year:", Math.round(max / 1024), "KiB");
