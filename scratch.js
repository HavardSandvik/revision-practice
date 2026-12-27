// Scratchpad for rough working during a session: draw with a finger, stylus or mouse, or type notes.
// One page per question. Pages last for the session only: they are kept in this tab (sessionStorage, so they
// survive a reload), never synced or exported, and dropped when the session ends.
(function () {
  "use strict";
  const KEY = "revision-scratch";
  const INK = "#1b2430", WIDTH = 2.2, RUB = 12, MAX_SAVED = 2e6;

  let store = { session: null, pages: {} };
  let page = null;                 // { strokes: [[x, y, x, y, ...]], text }
  let undo = [];                   // earlier versions of page.strokes (this question, since it was opened)
  let view = { x: 0, y: 0 };       // top-left corner of the visible part of the page
  let tool = "pen", mode = "draw";
  let penSeen = false, fingerDraws = true;  // once a stylus is used, touch scrolls instead (so a palm leaves no marks)
  let live = null;                 // the stroke or rub in progress
  let pan = null;                  // the drag that scrolls the page
  const touches = new Map();
  let el, cv, cx, notes, dpr = 1;
  const $ = s => el.querySelector(s);

  // ------------------------------------------------------------------ storage
  function read() {
    try { const d = JSON.parse(sessionStorage.getItem(KEY)); if (d && d.pages) store = d; } catch (e) { /* start empty */ }
  }
  function keep() {
    try {
      const s = JSON.stringify(store);
      if (s.length < MAX_SAVED) sessionStorage.setItem(KEY, s);
    } catch (e) { /* still held in memory */ }
  }

  // ------------------------------------------------------------------ drawing
  const isOpen = () => el && !el.hidden;
  function trace(s, from) {
    // Smooth curve through the midpoints between samples.
    const n = s.length / 2;
    if (n === 1) { cx.beginPath(); cx.arc(s[0], s[1], WIDTH * 0.7, 0, 7); cx.fill(); return; }
    const mx = i => (s[2 * i] + s[2 * i + 2]) / 2, my = i => (s[2 * i + 1] + s[2 * i + 3]) / 2;
    const i0 = Math.max(0, from || 0);
    cx.beginPath();
    if (i0 === 0) cx.moveTo(s[0], s[1]); else cx.moveTo(mx(i0 - 1), my(i0 - 1));
    if (i0 === 0) cx.lineTo(mx(0), my(0));
    for (let i = Math.max(1, i0); i < n - 1; i++) cx.quadraticCurveTo(s[2 * i], s[2 * i + 1], mx(i), my(i));
    cx.lineTo(s[2 * n - 2], s[2 * n - 1]);
    cx.stroke();
  }
  function style() {
    cx.setTransform(dpr, 0, 0, dpr, -view.x * dpr, -view.y * dpr);
    cx.strokeStyle = cx.fillStyle = INK; cx.lineWidth = WIDTH; cx.lineCap = cx.lineJoin = "round";
  }
  function draw() {
    if (!isOpen() || mode !== "draw") return;
    const w = cv.clientWidth, h = cv.clientHeight; if (!w || !h) return;
    dpr = window.devicePixelRatio || 1;
    const W = Math.round(w * dpr), H = Math.round(h * dpr);
    if (cv.width !== W || cv.height !== H) { cv.width = W; cv.height = H; }
    cx.setTransform(1, 0, 0, 1, 0, 0); cx.clearRect(0, 0, W, H);
    style();
    page.strokes.forEach(s => trace(s));
    if (live && live.pts) trace(live.pts);
    buttons();
  }
  function buttons() {
    $('[data-pad="undo"]').disabled = !undo.length;
    $('[data-pad="clear"]').disabled = !page.strokes.length;
    $('[data-pad="up"]').disabled = view.y <= 0;
    $('[data-pad="left"]').disabled = view.x <= 0;
    $('[data-pad="hint"]').hidden = !!page.strokes.length || !!(live && live.pts);
  }
  function change(strokes) {
    undo.push(page.strokes); if (undo.length > 100) undo.shift();
    page.strokes = strokes;
    keep(); draw();
  }
  function scrollTo(x, y) {
    // The page has no fixed end: there is always a blank screen below the lowest mark and to the right of the furthest one.
    let mx = 0, my = 0;
    page.strokes.forEach(s => { for (let i = 0; i < s.length; i += 2) { if (s[i] > mx) mx = s[i]; if (s[i + 1] > my) my = s[i + 1]; } });
    view.x = Math.round(Math.max(0, Math.min(x, mx + cv.clientWidth)));
    view.y = Math.round(Math.max(0, Math.min(y, my + cv.clientHeight)));
    draw();
  }
  // Shortest distance from p to any part of a stroke.
  function near(s, x, y) {
    if (s.length === 2) return Math.hypot(s[0] - x, s[1] - y) <= RUB;
    for (let i = 0; i + 3 < s.length; i += 2) {
      const ax = s[i], ay = s[i + 1], bx = s[i + 2] - ax, by = s[i + 3] - ay, l = bx * bx + by * by;
      const t = l ? Math.max(0, Math.min(1, ((x - ax) * bx + (y - ay) * by) / l)) : 0;
      if (Math.hypot(ax + t * bx - x, ay + t * by - y) <= RUB) return true;
    }
    return false;
  }

  // ------------------------------------------------------------------ pointer input
  function at(e) {
    const r = cv.getBoundingClientRect();
    return [Math.round((e.clientX - r.left + view.x) * 10) / 10, Math.round((e.clientY - r.top + view.y) * 10) / 10];
  }
  function rub(e) {
    const [x, y] = at(e), left = page.strokes.filter(s => !near(s, x, y));
    if (left.length === page.strokes.length) return;
    if (!live.before) live.before = page.strokes;
    page.strokes = left; draw();
  }
  function cancel() {
    if (live && live.before) page.strokes = live.before;
    live = null; draw();
  }
  function startPan() {
    const c = centre(); pan = { x: c[0], y: c[1], vx: view.x, vy: view.y, n: touches.size, lock: null };
  }
  function centre() {
    let x = 0, y = 0; touches.forEach(t => { x += t[0]; y += t[1]; });
    return [x / touches.size, y / touches.size];
  }
  function down(e) {
    if (e.button > 0 && e.pointerType === "mouse") return;
    e.preventDefault();
    if (document.activeElement && document.activeElement !== document.body) document.activeElement.blur();
    if (e.pointerType === "pen" && !penSeen) { penSeen = true; fingerDraws = false; finger(); }
    if (e.pointerType === "touch") {
      touches.set(e.pointerId, [e.clientX, e.clientY]);
      if (live && live.type === "pen") return;            // palm resting while writing
      if (!fingerDraws) return startPan();
      if (touches.size > 1) {
        // A second finger straight after the first means scroll; later on it's an accidental touch.
        if (pan || !live) return startPan();
        if (Date.now() - live.t < 250) { cancel(); startPan(); }
        return;
      }
    } else if (live) {
      cancel();                                           // the stylus takes over from a palm that touched first
    }
    pan = null;
    live = { id: e.pointerId, type: e.pointerType, t: Date.now() };
    try { cv.setPointerCapture(e.pointerId); } catch (err) { /* not essential */ }
    // A stylus with an eraser end reports button 5.
    live.rub = tool === "rub" || e.button === 5;
    if (live.rub) rub(e); else { live.pts = at(e); draw(); }
  }
  function move(e) {
    if (touches.has(e.pointerId)) touches.set(e.pointerId, [e.clientX, e.clientY]);
    if (pan && touches.has(e.pointerId)) {
      if (pan.n !== touches.size) return startPan();
      const c = centre(); let dx = c[0] - pan.x, dy = c[1] - pan.y;
      // A drag that starts mostly up, down or sideways stays on that line; a diagonal one moves freely.
      if (!pan.lock) {
        const ax = Math.abs(dx), ay = Math.abs(dy); if (Math.hypot(ax, ay) < 8) return;
        pan.lock = ax > 1.7 * ay ? "x" : ay > 1.7 * ax ? "y" : "both";
      }
      if (pan.lock === "x") dy = 0; else if (pan.lock === "y") dx = 0;
      return scrollTo(pan.vx - dx, pan.vy - dy);
    }
    if (!live || e.pointerId !== live.id) return;
    e.preventDefault();
    const evs = e.getCoalescedEvents ? e.getCoalescedEvents() : [];
    (evs.length ? evs : [e]).forEach(v => {
      if (live.rub) return rub(v);
      const s = live.pts, [x, y] = at(v), n = s.length;
      if (Math.hypot(x - s[n - 2], y - s[n - 1]) < 1.2) return;
      s.push(x, y); trace(s, s.length / 2 - 3);
    });
  }
  function up(e) {
    touches.delete(e.pointerId);
    if (pan) { if (!touches.size) pan = null; else startPan(); }
    if (!live || e.pointerId !== live.id) return;
    const l = live; live = null;
    // The system took the touch over (a palm, or a system gesture): leave no mark.
    if (e.type === "pointercancel" && l.type === "touch") { if (l.before) page.strokes = l.before; return draw(); }
    if (l.rub) { if (l.before) { const now = page.strokes; page.strokes = l.before; change(now); } }
    else change(page.strokes.concat([l.pts]));
  }

  // ------------------------------------------------------------------ panel
  function press(name, on) { const b = $(`[data-pad="${name}"]`); if (b) b.setAttribute("aria-pressed", String(on)); }
  function finger() {
    const b = $('[data-pad="finger"]'); b.hidden = !penSeen || mode !== "draw"; press("finger", fingerDraws);
  }
  function setTool(t) { tool = t; press("pen", t === "pen"); press("rub", t === "rub"); cv.classList.toggle("rub", t === "rub"); }
  function setMode(m) {
    mode = m;
    press("draw", m === "draw"); press("type", m === "type");
    $(".pad-tools").hidden = $(".pad-area").hidden = m !== "draw";
    notes.hidden = m !== "type";
    finger();
    if (m === "type") { if (isOpen()) notes.focus(); } else draw();
  }
  function act(name) {
    if (name === "pen" || name === "rub") setTool(name);
    else if (name === "draw" || name === "type") setMode(name);
    else if (name === "undo") { if (undo.length) { page.strokes = undo.pop(); keep(); draw(); } }
    else if (name === "clear") { if (page.strokes.length) { change([]); scrollTo(0, 0); } }
    else if (name === "up" || name === "down") scrollTo(view.x, view.y + (name === "up" ? -0.6 : 0.6) * cv.clientHeight);
    else if (name === "left" || name === "right") scrollTo(view.x + (name === "left" ? -0.6 : 0.6) * cv.clientWidth, view.y);
    else if (name === "finger") { fingerDraws = !fingerDraws; finger(); }
    else if (name === "tall") {
      const tall = document.body.classList.toggle("pad-tall");
      const b = $('[data-pad="tall"]'); b.setAttribute("aria-pressed", String(tall)); b.setAttribute("aria-label", tall ? "Make the scratchpad shorter" : "Make the scratchpad taller"); b.textContent = tall ? "⤓" : "⤒";
    }
  }
  const btn = (name, label, extra) => `<button type="button" class="pad-btn" data-pad="${name}" ${extra || ""}>${label}</button>`;
  function build() {
    el = document.createElement("div");
    el.id = "pad"; el.className = "tool-panel pad"; el.hidden = true;
    el.setAttribute("role", "dialog"); el.setAttribute("aria-label", "Scratchpad");
    el.innerHTML = `<div class="tp-head"><b>Scratchpad<span class="small" id="pad-q"></span></b>
        <span class="pad-seg">${btn("draw", "Draw", 'aria-pressed="true"')}${btn("type", "Type", 'aria-pressed="false"')}</span>
        <button type="button" class="tp-x" data-pad="tall" aria-pressed="false" aria-label="Make the scratchpad taller">⤒</button><button type="button" class="tp-x" data-tool-close="pad" aria-label="Close scratchpad">✕</button></div>
      <div class="pad-tools">${btn("pen", "Pen", 'aria-pressed="true"')}${btn("rub", "Eraser", 'aria-pressed="false"')}${btn("undo", "Undo", "disabled")}${btn("clear", "Clear", "disabled")}
        <span class="pad-gap"></span>${btn("finger", 'Finger<span class="long"> draws</span>', 'hidden aria-pressed="false"')}${btn("left", "←", 'disabled aria-label="Scroll the page left"')}${btn("right", "→", 'aria-label="Scroll right for more space"')}${btn("up", "↑", 'disabled aria-label="Scroll the page up"')}${btn("down", "↓", 'aria-label="Scroll down for more space"')}</div>
      <div class="pad-area"><canvas role="img" aria-label="Drawing area for rough working. To type instead, choose Type."></canvas><span class="pad-hint" data-pad="hint">Rough working for this question. It isn't marked, and it goes when the session ends.<span class="touch-tip"> Two fingers move the page down or sideways.</span></span></div>
      <textarea class="pad-notes" aria-label="Typed notes for this question" placeholder="Type rough working for this question" spellcheck="false" hidden></textarea>`;
    document.body.append(el);
    cv = $("canvas"); cx = cv.getContext("2d"); notes = $("textarea");
    page = { strokes: [], text: "" };
    el.addEventListener("click", e => { const b = e.target.closest("button[data-pad]"); if (b) act(b.dataset.pad); });
    cv.addEventListener("pointerdown", down);
    cv.addEventListener("pointermove", move);
    cv.addEventListener("pointerup", up);
    cv.addEventListener("pointercancel", up);
    // Safari: stops the page scrolling, the text magnifier and Scribble from taking the stroke.
    ["touchstart", "touchmove"].forEach(t => cv.addEventListener(t, e => e.preventDefault(), { passive: false }));
    cv.addEventListener("contextmenu", e => e.preventDefault());
    cv.addEventListener("wheel", e => { if (e.ctrlKey) return; e.preventDefault(); if (!live) scrollTo(view.x + e.deltaX, view.y + e.deltaY); }, { passive: false });
    notes.addEventListener("input", () => { page.text = notes.value; keep(); });
    new ResizeObserver(() => draw()).observe(cv);
    document.addEventListener("keydown", e => {
      if (!isOpen() || e.defaultPrevented) return;
      if (e.key === "Escape") { e.preventDefault(); PhysTools.toggle("pad", false); }
      else if ((e.metaKey || e.ctrlKey) && !e.shiftKey && e.key.toLowerCase() === "z" && mode === "draw" && !/TEXTAREA|INPUT/.test(e.target.tagName)) { e.preventDefault(); act("undo"); }
    });
    // Sit above an on-screen keyboard rather than behind it.
    const vv = window.visualViewport;
    if (vv) {
      const kb = () => el.style.setProperty("--kb", (vv.scale > 1.01 ? 0 : Math.max(0, Math.round(window.innerHeight - vv.height - vv.offsetTop))) + "px");
      vv.addEventListener("resize", kb); vv.addEventListener("scroll", kb);
    }
    read();
  }

  window.Scratch = {
    // Show the page for a question; a new session starts with empty pages.
    page(session, id, number) {
      if (store.session !== session) { store = { session, pages: {} }; keep(); }
      document.getElementById("pscratch").hidden = false;
      if (page === store.pages[id]) return;             // same question redrawn, e.g. an answer picked
      live = pan = null; touches.clear();
      page = store.pages[id] || (store.pages[id] = { strokes: [], text: "" });
      undo = []; view = { x: 0, y: 0 };
      notes.value = page.text;
      document.getElementById("pad-q").textContent = " · question " + number;
      draw(); if (mode === "draw") buttons();
    },
    // Leave the session screen (the pages are kept, as the session can be resumed).
    hide() {
      const b = document.getElementById("pscratch"); if (b) b.hidden = true;
      if (window.PhysTools) PhysTools.toggle("pad", false);
    },
    // The session is over: drop the pages.
    end() { store = { session: null, pages: {} }; page = { strokes: [], text: "" }; try { sessionStorage.removeItem(KEY); } catch (e) { /* ignore */ } },
    opened() { draw(); if (mode === "type") notes.focus(); },
  };
  build();
})();
