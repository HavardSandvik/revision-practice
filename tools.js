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
  <h3>Circular motion</h3>
  <table class="bk">
    <tr><td>magnitude of angular speed</td><td>\\(\\omega = \\dfrac{v}{r}\\)<br>\\(\\omega = 2\\pi f\\)</td></tr>
    <tr><td>centripetal acceleration</td><td>\\(a = \\dfrac{v^2}{r} = \\omega^2 r\\)</td></tr>
    <tr><td>centripetal force</td><td>\\(F = \\dfrac{mv^2}{r} = m\\omega^2 r\\)</td></tr>
  </table>

  <h3>Simple harmonic motion</h3>
  <table class="bk">
    <tr><td>acceleration</td><td>\\(a = -\\omega^2 x\\)</td></tr>
    <tr><td>displacement</td><td>\\(x = A\\cos(\\omega t)\\)</td></tr>
    <tr><td>speed</td><td>\\(v = \\pm\\omega\\sqrt{A^2 - x^2}\\)</td></tr>
    <tr><td>maximum speed</td><td>\\(v_{max} = \\omega A\\)</td></tr>
    <tr><td>maximum acceleration</td><td>\\(a_{max} = \\omega^2 A\\)</td></tr>
    <tr><td>for a mass–spring system</td><td>\\(T = 2\\pi\\sqrt{\\dfrac{m}{k}}\\)</td></tr>
    <tr><td>for a simple pendulum</td><td>\\(T = 2\\pi\\sqrt{\\dfrac{l}{g}}\\)</td></tr>
  </table>

  <h3>Thermal physics</h3>
  <table class="bk">
    <tr><td>energy to change temperature</td><td>\\(Q = mc\\Delta\\theta\\)</td></tr>
    <tr><td>energy to change state</td><td>\\(Q = ml\\)</td></tr>
    <tr><td>gas law</td><td>\\(pV = nRT\\)<br>\\(pV = NkT\\)</td></tr>
    <tr><td>kinetic theory model</td><td>\\(pV = \\tfrac13 Nm(c_{rms})^2\\)</td></tr>
    <tr><td>kinetic energy of gas molecule</td><td>\\(\\tfrac12 m(c_{rms})^2 = \\tfrac32 kT = \\dfrac{3RT}{2N_A}\\)</td></tr>
  </table>

  <h3>Gravitational fields</h3>
  <table class="bk">
    <tr><td>force between two masses</td><td>\\(F = \\dfrac{Gm_1m_2}{r^2}\\)</td></tr>
    <tr><td>gravitational field strength</td><td>\\(g = \\dfrac{F}{m}\\)</td></tr>
    <tr><td>magnitude of gravitational field strength in a radial field</td><td>\\(g = \\dfrac{GM}{r^2}\\)</td></tr>
    <tr><td>work done</td><td>\\(\\Delta W = m\\Delta V\\)</td></tr>
    <tr><td>gravitational potential</td><td>\\(V = -\\dfrac{GM}{r}\\)<br>\\(g = -\\dfrac{\\Delta V}{\\Delta r}\\)</td></tr>
  </table>

  <h3>Electric fields and capacitors</h3>
  <table class="bk">
    <tr><td>force between two point charges</td><td>\\(F = \\dfrac{1}{4\\pi\\varepsilon_0}\\dfrac{Q_1Q_2}{r^2}\\)</td></tr>
    <tr><td>force on a charge</td><td>\\(F = EQ\\)</td></tr>
    <tr><td>field strength for a uniform field</td><td>\\(E = \\dfrac{V}{d}\\)</td></tr>
    <tr><td>work done</td><td>\\(\\Delta W = Q\\Delta V\\)</td></tr>
    <tr><td>field strength for a radial field</td><td>\\(E = \\dfrac{1}{4\\pi\\varepsilon_0}\\dfrac{Q}{r^2}\\)</td></tr>
    <tr><td>electric potential</td><td>\\(V = \\dfrac{1}{4\\pi\\varepsilon_0}\\dfrac{Q}{r}\\)<br>\\(E = \\dfrac{\\Delta V}{\\Delta r}\\)</td></tr>
    <tr><td>capacitance</td><td>\\(C = \\dfrac{Q}{V}\\)<br>\\(C = \\dfrac{A\\varepsilon_0\\varepsilon_r}{d}\\)</td></tr>
    <tr><td>capacitor energy stored</td><td>\\(E = \\tfrac12 QV = \\tfrac12 CV^2 = \\tfrac12\\dfrac{Q^2}{C}\\)</td></tr>
    <tr><td>capacitor charging</td><td>\\(Q = Q_0(1 - e^{-t/RC})\\)</td></tr>
    <tr><td>decay of charge</td><td>\\(Q = Q_0e^{-t/RC}\\)</td></tr>
    <tr><td>time constant</td><td>\\(RC\\)</td></tr>
  </table>

  <h3>Magnetic fields</h3>
  <table class="bk">
    <tr><td>force on a current</td><td>\\(F = BIl\\)</td></tr>
    <tr><td>force on a moving charge</td><td>\\(F = BQv\\)</td></tr>
    <tr><td>magnetic flux</td><td>\\(\\Phi = BA\\)</td></tr>
    <tr><td>magnetic flux linkage</td><td>\\(N\\Phi = BAN\\cos\\theta\\)</td></tr>
    <tr><td>magnitude of induced emf</td><td>\\(\\varepsilon = N\\dfrac{\\Delta\\Phi}{\\Delta t}\\)</td></tr>
    <tr><td>emf induced in a rotating coil</td><td>\\(N\\Phi = BAN\\cos\\theta\\)<br>\\(\\varepsilon = BAN\\omega\\sin\\omega t\\)</td></tr>
    <tr><td>alternating current</td><td>\\(I_{rms} = \\dfrac{I_0}{\\sqrt2} \\qquad V_{rms} = \\dfrac{V_0}{\\sqrt2}\\)</td></tr>
    <tr><td>transformer equations</td><td>\\(\\dfrac{N_s}{N_p} = \\dfrac{V_s}{V_p}\\)<br>\\(\\text{efficiency} = \\dfrac{I_sV_s}{I_pV_p}\\)</td></tr>
  </table>

  <h3>Nuclear physics</h3>
  <table class="bk">
    <tr><td>inverse square law for γ radiation</td><td>\\(I = \\dfrac{k}{x^2}\\)</td></tr>
    <tr><td>radioactive decay</td><td>\\(\\dfrac{\\Delta N}{\\Delta t} = -\\lambda N, \\quad N = N_0e^{-\\lambda t}\\)</td></tr>
    <tr><td>activity</td><td>\\(A = \\lambda N\\)</td></tr>
    <tr><td>half-life</td><td>\\(T_{1/2} = \\dfrac{\\ln 2}{\\lambda}\\)</td></tr>
    <tr><td>nuclear radius</td><td>\\(R = R_0A^{1/3}\\)</td></tr>
    <tr><td>energy–mass equation</td><td>\\(E = mc^2\\)</td></tr>
    <tr><td>1 u is equivalent to</td><td>\\(931.5\\text{ MeV}\\)</td></tr>
  </table>

  <h3>Turning points in physics (option)</h3>
  <table class="bk">
    <tr><td>electrons in fields</td><td>\\(F = \\dfrac{eV}{d}\\)<br>\\(F = Bev\\)<br>\\(r = \\dfrac{mv}{Be}\\)<br>\\(\\tfrac12 mv^2 = eV\\)</td></tr>
    <tr><td>Millikan's experiment</td><td>\\(\\dfrac{QV}{d} = mg\\)<br>\\(F = 6\\pi\\eta rv\\)</td></tr>
    <tr><td>Maxwell's formula</td><td>\\(c = \\dfrac{1}{\\sqrt{\\mu_0\\varepsilon_0}}\\)</td></tr>
    <tr><td>special relativity</td><td>\\(E = mc^2 = \\dfrac{m_0c^2}{\\left(1 - \\frac{v^2}{c^2}\\right)^{1/2}}\\)<br>\\(l = l_0\\left(1 - \\dfrac{v^2}{c^2}\\right)^{1/2}\\)<br>\\(t = \\dfrac{t_0}{\\left(1 - \\frac{v^2}{c^2}\\right)^{1/2}}\\)</td></tr>
    <tr><td>de Broglie wavelength</td><td>\\(\\lambda = \\dfrac hp = \\dfrac{h}{\\sqrt{2meV}}\\)</td></tr>
  </table>
  <p class="bk-note">These are the parts of the AQA data and formulae booklet for the sections practised here. The full exam booklet, with the other option topics: <a href="https://media.aqa.org.uk/resources/physics/AQA-7408-SDB.PDF" target="_blank" rel="noopener">AQA booklet (PDF)</a>. SI prefixes are not in the booklet, so they need to be known.</p>`;

  // ------------------------------------------------------------------ calculator
  const KEYS = [
    ["sin", "sin("], ["cos", "cos("], ["tan", "tan("], ["sin⁻¹", "asin("], ["cos⁻¹", "acos("], ["tan⁻¹", "atan("],
    ["√", "sqrt("], ["x²", "^2"], ["xʸ", "^"], ["π", "pi"], ["(", "("], [")", ")"],
    ["7", "7"], ["8", "8"], ["9", "9"], ["÷", "/"], ["DEL", "del"], ["AC", "ac"],
    ["4", "4"], ["5", "5"], ["6", "6"], ["×", "*"], ["×10ˣ", "E"], ["Ans", "ans"],
    ["1", "1"], ["2", "2"], ["3", "3"], ["−", "-"], ["ln", "ln("], ["eˣ", "exp("],
    ["0", "0"], [".", "."], ["+", "+"], ["=", "eq"],
  ];
  const SHOW = { "sin(": "sin(", "cos(": "cos(", "tan(": "tan(", "asin(": "sin⁻¹(", "acos(": "cos⁻¹(", "atan(": "tan⁻¹(",
    "sqrt(": "√(", "ln(": "ln(", "exp(": "e^(", "^2": "²", "^": "^", "pi": "π", "*": "×", "/": "÷", "-": "−", "E": "×10^", "ans": "Ans" };
  let toks = [], ans = 0, shown = "", fresh = false;

  // Recursive-descent evaluator: no eval(). Angles in degrees.
  function evaluate(list) {
    let i = 0;
    const peek = () => list[i], take = () => list[i++];
    const rad = d => d * Math.PI / 180, deg = r => r * 180 / Math.PI;
    const F = { "sin(": x => Math.sin(rad(x)), "cos(": x => Math.cos(rad(x)), "tan(": x => Math.tan(rad(x)),
      "asin(": x => deg(Math.asin(x)), "acos(": x => deg(Math.acos(x)), "atan(": x => deg(Math.atan(x)), "sqrt(": x => Math.sqrt(x),
      "ln(": x => { if (x <= 0) throw 0; return Math.log(x); }, "exp(": x => Math.exp(x) };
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
  // The booklet panel shows the booklet of the current course: Physics by default, or Chemistry (window.CHEM_BOOK).
  let rendered = false, bookOf = "phys";
  function setBook(course) {
    const id = course === "chem" && window.CHEM_BOOK ? "chem" : "phys";
    if (id === bookOf) return;
    bookOf = id; rendered = false;
    const el = document.getElementById("book"); if (!el) return;
    el.querySelector(".tp-head b").textContent = id === "chem" ? "Chemistry data booklet" : "Data and formulae";
    const body = el.querySelector(".tp-body");
    body.innerHTML = id === "chem" ? window.CHEM_BOOK : BOOK; body.scrollTop = 0;
  }
  // The scratchpad sits beside the other panels only where the screen is wide enough; otherwise the newest one wins.
  function makeRoom(id) {
    const w = window.innerWidth, open = x => { const p = document.getElementById(x); return x === id || (p && !p.hidden); };
    if (!open("pad")) return;
    const drop = (...ids) => { const x = ids.find(i => i !== id && open(i)); if (x) toggle(x, false); };
    if (w <= 640 && open("calc")) drop("pad", "calc");
    if (w < 1000 && open("pad") && open("book")) drop("pad", "book");
    if (w < 1300 && open("pad") && open("book") && open("calc")) drop("calc", "book");
  }
  function toggle(id, on) {
    const el = document.getElementById(id); if (!el) return;
    const show = on == null ? el.hidden : on;
    if (show && el.hidden) makeRoom(id);
    el.hidden = !show;
    document.body.classList.toggle(id + "-open", show);
    const btn = document.querySelector(`[data-tool-open="${id}"]`);
    if (btn) btn.setAttribute("aria-pressed", String(show));
    if (show && id === "pad" && window.Scratch) Scratch.opened();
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
      if (book) setBook(opts && opts.course);
      if (!on) toggle("calc", false);
      if (!book) toggle("book", false);
    },
    toggle,
    _eval: list => evaluate(list), _format: format,
  };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", build); else build();
})();
