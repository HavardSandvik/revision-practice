// A-level Physics session tools: a data booklet panel and a small scientific calculator.
// Shown only in A-level Physics sessions (the ESAT allows neither).
(function () {
  "use strict";

  // ------------------------------------------------------------------ data booklet
  // Constants and equations as they appear in the AQA 7408 data and formulae booklet, for the sections with questions.
  const BOOK = `
  <h3>Fundamental constants and values</h3>
  <table class="bk">
    <tr><td>speed of light in vacuo</td><td>\\(c\\)</td><td>\\(3.00 \\times 10^{8}\\text{ m s}^{-1}\\)</td></tr>
    <tr><td>permeability of free space</td><td>\\(\\mu_0\\)</td><td>\\(4\\pi \\times 10^{-7}\\text{ H m}^{-1}\\)</td></tr>
    <tr><td>permittivity of free space</td><td>\\(\\varepsilon_0\\)</td><td>\\(8.85 \\times 10^{-12}\\text{ F m}^{-1}\\)</td></tr>
    <tr><td>magnitude of the charge of electron</td><td>\\(e\\)</td><td>\\(1.60 \\times 10^{-19}\\text{ C}\\)</td></tr>
    <tr><td>the Planck constant</td><td>\\(h\\)</td><td>\\(6.63 \\times 10^{-34}\\text{ J s}\\)</td></tr>
    <tr><td>gravitational constant</td><td>\\(G\\)</td><td>\\(6.67 \\times 10^{-11}\\text{ N m}^2\\text{ kg}^{-2}\\)</td></tr>
    <tr><td>the Avogadro constant</td><td>\\(N_A\\)</td><td>\\(6.02 \\times 10^{23}\\text{ mol}^{-1}\\)</td></tr>
    <tr><td>molar gas constant</td><td>\\(R\\)</td><td>\\(8.31\\text{ J K}^{-1}\\text{ mol}^{-1}\\)</td></tr>
    <tr><td>the Boltzmann constant</td><td>\\(k\\)</td><td>\\(1.38 \\times 10^{-23}\\text{ J K}^{-1}\\)</td></tr>
    <tr><td>the Stefan constant</td><td>\\(\\sigma\\)</td><td>\\(5.67 \\times 10^{-8}\\text{ W m}^{-2}\\text{ K}^{-4}\\)</td></tr>
    <tr><td>the Wien constant</td><td>\\(\\alpha\\)</td><td>\\(2.90 \\times 10^{-3}\\text{ m K}\\)</td></tr>
    <tr><td>electron rest mass</td><td>\\(m_e\\)</td><td>\\(9.11 \\times 10^{-31}\\text{ kg}\\)</td></tr>
    <tr><td>electron charge/mass ratio</td><td>\\(e/m_e\\)</td><td>\\(1.76 \\times 10^{11}\\text{ C kg}^{-1}\\)</td></tr>
    <tr><td>proton rest mass</td><td>\\(m_p\\)</td><td>\\(1.67(3) \\times 10^{-27}\\text{ kg}\\)</td></tr>
    <tr><td>proton charge/mass ratio</td><td>\\(e/m_p\\)</td><td>\\(9.58 \\times 10^{7}\\text{ C kg}^{-1}\\)</td></tr>
    <tr><td>neutron rest mass</td><td>\\(m_n\\)</td><td>\\(1.67(5) \\times 10^{-27}\\text{ kg}\\)</td></tr>
    <tr><td>gravitational field strength</td><td>\\(g\\)</td><td>\\(9.81\\text{ N kg}^{-1}\\)</td></tr>
    <tr><td>acceleration due to gravity</td><td>\\(g\\)</td><td>\\(9.81\\text{ m s}^{-2}\\)</td></tr>
    <tr><td>atomic mass unit</td><td>\\(u\\)</td><td>\\(1.661 \\times 10^{-27}\\text{ kg}\\)</td></tr>
  </table>

  <h3>Particle physics</h3>
  <table class="bk">
    <tr><th>Class</th><th>Name</th><th>Symbol</th><th>Rest energy / MeV</th></tr>
    <tr><td>photon</td><td>photon</td><td>\\(\\gamma\\)</td><td>0</td></tr>
    <tr><td>lepton</td><td>neutrino</td><td>\\(\\nu_e\\)</td><td>0</td></tr>
    <tr><td></td><td></td><td>\\(\\nu_\\mu\\)</td><td>0</td></tr>
    <tr><td></td><td>electron</td><td>\\(e^\\pm\\)</td><td>0.510999</td></tr>
    <tr><td></td><td>muon</td><td>\\(\\mu^\\pm\\)</td><td>105.659</td></tr>
    <tr><td>mesons</td><td>π meson</td><td>\\(\\pi^\\pm\\)</td><td>139.576</td></tr>
    <tr><td></td><td></td><td>\\(\\pi^0\\)</td><td>134.972</td></tr>
    <tr><td></td><td>K meson</td><td>\\(K^\\pm\\)</td><td>493.821</td></tr>
    <tr><td></td><td></td><td>\\(K^0\\)</td><td>497.762</td></tr>
    <tr><td>baryons</td><td>proton</td><td>\\(p\\)</td><td>938.257</td></tr>
    <tr><td></td><td>neutron</td><td>\\(n\\)</td><td>939.551</td></tr>
  </table>
  <p class="bk-sub">Properties of quarks (antiquarks have opposite signs)</p>
  <table class="bk">
    <tr><th>Type</th><th>Charge</th><th>Baryon number</th><th>Strangeness</th></tr>
    <tr><td>u</td><td>\\(+\\tfrac23 e\\)</td><td>\\(+\\tfrac13\\)</td><td>0</td></tr>
    <tr><td>d</td><td>\\(-\\tfrac13 e\\)</td><td>\\(+\\tfrac13\\)</td><td>0</td></tr>
    <tr><td>s</td><td>\\(-\\tfrac13 e\\)</td><td>\\(+\\tfrac13\\)</td><td>\\(-1\\)</td></tr>
  </table>
  <p class="bk-sub">Properties of leptons</p>
  <table class="bk">
    <tr><th></th><th></th><th>Lepton number</th></tr>
    <tr><td>Particles:</td><td>\\(e^-,\\ \\nu_e;\\ \\mu^-,\\ \\nu_\\mu\\)</td><td>+1</td></tr>
    <tr><td>Antiparticles:</td><td>\\(e^+,\\ \\bar\\nu_e;\\ \\mu^+,\\ \\bar\\nu_\\mu\\)</td><td>−1</td></tr>
  </table>

  <h3>Photons and energy levels</h3>
  <table class="bk">
    <tr><td>photon energy</td><td>\\(E = hf = \\dfrac{hc}{\\lambda}\\)</td></tr>
    <tr><td>photoelectricity</td><td>\\(hf = \\phi + E_{k\\,(\\text{max})}\\)</td></tr>
    <tr><td>energy levels</td><td>\\(hf = E_1 - E_2\\)</td></tr>
    <tr><td>de Broglie wavelength</td><td>\\(\\lambda = \\dfrac{h}{p} = \\dfrac{h}{mv}\\)</td></tr>
  </table>

  <h3>Geometrical equations</h3>
  <table class="bk">
    <tr><td>arc length</td><td>\\(= r\\theta\\)</td></tr>
    <tr><td>circumference of circle</td><td>\\(= 2\\pi r\\)</td></tr>
    <tr><td>area of circle</td><td>\\(= \\pi r^2\\)</td></tr>
    <tr><td>curved surface area of cylinder</td><td>\\(= 2\\pi r h\\)</td></tr>
    <tr><td>area of sphere</td><td>\\(= 4\\pi r^2\\)</td></tr>
    <tr><td>volume of sphere</td><td>\\(= \\tfrac{4}{3}\\pi r^3\\)</td></tr>
  </table>

  <h3>Waves</h3>
  <table class="bk">
    <tr><td>wave speed</td><td>\\(c = f\\lambda \\qquad f = \\dfrac{1}{T}\\)</td></tr>
    <tr><td>first harmonic</td><td>\\(f = \\dfrac{1}{2l}\\sqrt{\\dfrac{T}{\\mu}}\\)</td></tr>
    <tr><td>fringe spacing</td><td>\\(w = \\dfrac{\\lambda D}{s}\\)</td></tr>
    <tr><td>diffraction grating</td><td>\\(d \\sin\\theta = n\\lambda\\)</td></tr>
    <tr><td>refractive index of a substance s</td><td>\\(n = \\dfrac{c}{c_s}\\)</td></tr>
    <tr><td>for two different substances of refractive indices \\(n_1\\) and \\(n_2\\)</td><td>law of refraction \\(n_1 \\sin\\theta_1 = n_2 \\sin\\theta_2\\)<br>critical angle \\(\\sin\\theta_c = \\dfrac{n_2}{n_1}\\) for \\(n_1 > n_2\\)</td></tr>
  </table>

  <h3>Mechanics</h3>
  <table class="bk">
    <tr><td>moments</td><td>moment \\(= Fd\\)</td></tr>
    <tr><td>velocity and acceleration</td><td>\\(v = \\dfrac{\\Delta s}{\\Delta t} \\qquad a = \\dfrac{\\Delta v}{\\Delta t}\\)</td></tr>
    <tr><td>equations of motion</td><td>\\(v = u + at \\qquad s = \\left(\\dfrac{u + v}{2}\\right)t\\)<br>\\(v^2 = u^2 + 2as \\qquad s = ut + \\dfrac{at^2}{2}\\)</td></tr>
    <tr><td>force</td><td>\\(F = ma\\)</td></tr>
    <tr><td>force</td><td>\\(F = \\dfrac{\\Delta(mv)}{\\Delta t}\\)</td></tr>
    <tr><td>impulse</td><td>\\(F\\Delta t = \\Delta(mv)\\)</td></tr>
    <tr><td>work, energy and power</td><td>\\(W = Fs\\cos\\theta\\)<br>\\(E_k = \\tfrac12 mv^2 \\qquad \\Delta E_p = mg\\Delta h\\)<br>\\(P = \\dfrac{\\Delta W}{\\Delta t},\\ P = Fv\\)<br>efficiency \\(= \\dfrac{\\text{useful output power}}{\\text{input power}}\\)</td></tr>
  </table>

  <h3>Materials</h3>
  <table class="bk">
    <tr><td>density</td><td>\\(\\rho = \\dfrac{m}{V}\\)</td></tr>
    <tr><td>Hooke's law</td><td>\\(F = k\\Delta L\\)</td></tr>
    <tr><td>Young modulus</td><td>\\(= \\dfrac{\\text{tensile stress}}{\\text{tensile strain}} = \\dfrac{FL}{A\\Delta L}\\)</td></tr>
    <tr><td>tensile stress</td><td>\\(= \\dfrac{F}{A}\\)</td></tr>
    <tr><td>tensile strain</td><td>\\(= \\dfrac{\\Delta L}{L}\\)</td></tr>
    <tr><td>energy stored</td><td>\\(E = \\tfrac12 F\\Delta L\\)</td></tr>
  </table>

  <h3>Electricity</h3>
  <table class="bk">
    <tr><td>current and pd</td><td>\\(I = \\dfrac{\\Delta Q}{\\Delta t} \\qquad V = \\dfrac{W}{Q} \\qquad R = \\dfrac{V}{I}\\)</td></tr>
    <tr><td>resistivity</td><td>\\(\\rho = \\dfrac{RA}{L}\\)</td></tr>
    <tr><td>resistors in series</td><td>\\(R_T = R_1 + R_2 + R_3 + \\dots\\)</td></tr>
    <tr><td>resistors in parallel</td><td>\\(\\dfrac{1}{R_T} = \\dfrac{1}{R_1} + \\dfrac{1}{R_2} + \\dfrac{1}{R_3} + \\dots\\)</td></tr>
    <tr><td>power</td><td>\\(P = VI = I^2R = \\dfrac{V^2}{R}\\)</td></tr>
    <tr><td>emf</td><td>\\(\\varepsilon = \\dfrac{E}{Q} \\qquad \\varepsilon = I(R + r)\\)</td></tr>
  </table>
  <p class="bk-note">These are the parts of the AQA data and formulae booklet for the sections practised here. The exam booklet also covers the Year 13 topics: <a href="https://media.aqa.org.uk/resources/physics/AQA-7408-SDB.PDF" target="_blank" rel="noopener">AQA booklet (PDF)</a>. SI prefixes are not in the booklet, so they need to be known.</p>`;

  // ------------------------------------------------------------------ calculator
  const KEYS = [
    ["sin", "sin("], ["cos", "cos("], ["tan", "tan("], ["sin⁻¹", "asin("], ["cos⁻¹", "acos("], ["tan⁻¹", "atan("],
    ["√", "sqrt("], ["x²", "^2"], ["xʸ", "^"], ["π", "pi"], ["(", "("], [")", ")"],
    ["7", "7"], ["8", "8"], ["9", "9"], ["÷", "/"], ["DEL", "del"], ["AC", "ac"],
    ["4", "4"], ["5", "5"], ["6", "6"], ["×", "*"], ["×10ˣ", "E"], ["Ans", "ans"],
    ["1", "1"], ["2", "2"], ["3", "3"], ["−", "-"], ["=", "eq"],
    ["0", "0"], [".", "."], ["+", "+"],
  ];
  const SHOW = { "sin(": "sin(", "cos(": "cos(", "tan(": "tan(", "asin(": "sin⁻¹(", "acos(": "cos⁻¹(", "atan(": "tan⁻¹(",
    "sqrt(": "√(", "^2": "²", "^": "^", "pi": "π", "*": "×", "/": "÷", "-": "−", "E": "×10^", "ans": "Ans" };
  let toks = [], ans = 0, shown = "", fresh = false;

  // Recursive-descent evaluator: no eval(). Angles in degrees.
  function evaluate(list) {
    let i = 0;
    const peek = () => list[i], take = () => list[i++];
    const rad = d => d * Math.PI / 180, deg = r => r * 180 / Math.PI;
    const F = { "sin(": x => Math.sin(rad(x)), "cos(": x => Math.cos(rad(x)), "tan(": x => Math.tan(rad(x)),
      "asin(": x => deg(Math.asin(x)), "acos(": x => deg(Math.acos(x)), "atan(": x => deg(Math.atan(x)), "sqrt(": x => Math.sqrt(x) };
    function number() {
      let s = "";
      while (peek() != null && /^[0-9.]$/.test(peek())) s += take();
      if (peek() === "E") {
        take(); let e = "";
        if (peek() === "-" || peek() === "+") e += take();
        while (peek() != null && /^[0-9]$/.test(peek())) e += take();
        if (!/[0-9]/.test(e)) throw 0;
        s = (s || "1") + "e" + e;
      }
      if (!/^(\d+\.?\d*|\.\d+)(e[-+]?\d+)?$/.test(s)) throw 0;
      return parseFloat(s);
    }
    function primary() {
      const t = peek();
      if (t == null) throw 0;
      if (/^[0-9.]$/.test(t) || t === "E") return number();
      if (t === "pi") { take(); return Math.PI; }
      if (t === "ans") { take(); return ans; }
      if (t === "(" || F[t]) {
        take(); const v = expr();
        if (peek() === ")") take(); // a missing closing bracket at the end is allowed
        return F[t] ? F[t](v) : v;
      }
      throw 0;
    }
    function postfix() {
      let v = primary();
      while (peek() === "^2") { take(); v = v * v; }
      return v;
    }
    function power() {
      const b = postfix();
      if (peek() === "^") { take(); return Math.pow(b, unary()); }
      return b;
    }
    function unary() {
      if (peek() === "-") { take(); return -unary(); }
      if (peek() === "+") { take(); return unary(); }
      return power();
    }
    const startsFactor = t => t != null && (/^[0-9.]$/.test(t) || t === "pi" || t === "ans" || t === "(" || !!F[t]);
    function term() {
      let v = unary();
      for (;;) {
        const t = peek();
        if (t === "*") { take(); v *= unary(); }
        else if (t === "/") { take(); v /= unary(); }
        else if (startsFactor(t)) v *= power(); // implicit multiplication, e.g. 2π or 3(4 + 1)
        else return v;
      }
    }
    function expr() {
      let v = term();
      for (;;) {
        if (peek() === "+") { take(); v += term(); }
        else if (peek() === "-") { take(); v -= term(); }
        else return v;
      }
    }
    const v = expr();
    if (i !== list.length) throw 0;
    if (!isFinite(v)) throw 0;
    return v;
  }
  const SUP = { "-": "⁻", "0": "⁰", "1": "¹", "2": "²", "3": "³", "4": "⁴", "5": "⁵", "6": "⁶", "7": "⁷", "8": "⁸", "9": "⁹" };
  function format(v) {
    if (v === 0) return "0";
    const a = Math.abs(v);
    if (a >= 1e-3 && a < 1e10) return String(parseFloat(v.toPrecision(10)));
    const [m, e] = v.toExponential(9).split("e");
    return String(parseFloat(m)) + " × 10" + String(parseInt(e, 10)).replace(/[-0-9]/g, c => SUP[c]);
  }
  const exprText = () => toks.map(t => SHOW[t] || t).join("");

  function press(code) {
    if (code === "ac") { toks = []; shown = ""; fresh = false; }
    else if (code === "del") { toks.pop(); fresh = false; }
    else if (code === "eq") {
      if (!toks.length) return draw();
      try { ans = evaluate(toks); shown = format(ans); fresh = true; }
      catch (e) { shown = "Error"; fresh = false; }
    } else {
      if (fresh) {
        // After =, an operator continues from the answer; anything else starts a new calculation.
        toks = /^(\*|\/|\+|-|\^2|\^|E)$/.test(code) ? ["ans"] : [];
        fresh = false; shown = "";
      }
      toks.push(code);
    }
    draw();
  }
  function draw() {
    const ex = document.getElementById("calc-expr"), out = document.getElementById("calc-out");
    if (!ex) return;
    ex.textContent = exprText() || " ";
    out.textContent = shown || " ";
    out.classList.toggle("err", shown === "Error");
  }

  // ------------------------------------------------------------------ panels
  function build() {
    const book = document.createElement("div");
    book.id = "book"; book.className = "tool-panel book"; book.hidden = true;
    book.setAttribute("role", "dialog"); book.setAttribute("aria-label", "Data booklet");
    book.innerHTML = `<div class="tp-head"><b>Data and formulae</b><button class="tp-x" data-tool-close="book" aria-label="Close data booklet">✕</button></div><div class="tp-body">${BOOK}</div>`;
    const calc = document.createElement("div");
    calc.id = "calc"; calc.className = "tool-panel calc"; calc.hidden = true;
    calc.setAttribute("role", "dialog"); calc.setAttribute("aria-label", "Calculator");
    calc.innerHTML = `<div class="tp-head"><b>Calculator</b><span class="deg">DEG</span><button class="tp-x" data-tool-close="calc" aria-label="Close calculator">✕</button></div>
      <div class="calc-screen"><div id="calc-expr" class="calc-expr" aria-live="polite"></div><div id="calc-out" class="calc-out" aria-live="polite"></div></div>
      <div class="calc-keys">${KEYS.map(([l, c]) => `<button type="button" data-k="${c}" class="${/^[0-9.]$/.test(c) ? "n" : c === "eq" ? "eq" : c === "ac" || c === "del" ? "clr" : "f"}">${l}</button>`).join("")}</div>`;
    document.body.append(book, calc);
    calc.addEventListener("click", e => { const b = e.target.closest("[data-k]"); if (b) press(b.dataset.k); });
    document.addEventListener("click", e => {
      const x = e.target.closest("[data-tool-close]"); if (x) return toggle(x.dataset.toolClose, false);
      const o = e.target.closest("[data-tool-open]"); if (o) return toggle(o.dataset.toolOpen);
    });
    draw();
  }
  let rendered = false;
  function toggle(id, on) {
    const el = document.getElementById(id); if (!el) return;
    const show = on == null ? el.hidden : on;
    el.hidden = !show;
    document.body.classList.toggle(id + "-open", show);
    const btn = document.querySelector(`[data-tool-open="${id}"]`);
    if (btn) btn.setAttribute("aria-pressed", String(show));
    if (show && id === "book" && !rendered && window.renderMathInElement) {
      renderMathInElement(el, { delimiters: [{ left: "\\(", right: "\\)", display: false }], throwOnError: false });
      rendered = true;
    }
  }

  // Typing on a keyboard while the calculator is open goes to the calculator.
  const KB = { "Enter": "eq", "=": "eq", "Backspace": "del", "Delete": "ac", "*": "*", "x": "*", "/": "/", "+": "+", "-": "-", "^": "^", "(": "(", ")": ")", ".": ".", "e": "E", "E": "E", "p": "pi" };
  document.addEventListener("keydown", e => {
    const calc = document.getElementById("calc");
    if (!calc || calc.hidden || e.metaKey || e.ctrlKey || e.altKey || /TEXTAREA|INPUT/.test(e.target.tagName)) return;
    if (e.key === "Escape") { toggle("calc", false); e.preventDefault(); return; }
    const code = /^[0-9]$/.test(e.key) ? e.key : KB[e.key];
    if (!code) return;
    e.preventDefault(); e.stopImmediatePropagation();
    press(code);
  }, true);

  window.PhysTools = {
    // opts.book === false hides the data booklet (the statistics course has a calculator only).
    show(on, opts) {
      const bar = document.getElementById("ptools");
      if (bar) bar.hidden = !on;
      const book = on && !(opts && opts.book === false);
      const bb = document.querySelector('[data-tool-open="book"]');
      if (bb) bb.hidden = !book;
      if (!on) toggle("calc", false);
      if (!book) toggle("book", false);
    },
    _eval: list => evaluate(list), _format: format,
  };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", build); else build();
})();
