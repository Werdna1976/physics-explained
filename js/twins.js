/* Twin paradox physics and drawing helpers. Units: years and light-years, so c = 1. */
/* smallest label drawn on a big screen, so charts stay readable from a chair */
let MINPX = 0; { const f = () => MINPX = innerWidth > 1200 ? .86 * parseFloat(getComputedStyle(document.documentElement).fontSize) : 0; f(); addEventListener("resize", f); }
window.TW = {
  gamma: v => 1 / Math.sqrt(1 - v * v),
  /* out at speed v, back at speed w, to distance L */
  trip(L, v, w = v) { const t1 = L / v, t2 = L / w, g1 = TW.gamma(v), g2 = TW.gamma(w); return { L, v, w, t1, t2, T: t1 + t2, a1: t1 / g1, a2: t2 / g2, age: t1 / g1 + t2 / g2 }; },
  /* at Earth time t: ship position and ship clock */
  at(k, t) { return t <= k.t1 ? { x: k.v * t, tau: t / TW.gamma(k.v) } : { x: k.L - k.w * (t - k.t1), tau: k.a1 + (t - k.t1) / TW.gamma(k.w) }; },
  /* Earth time at which the ship clock reads tau */
  inv(k, tau) { return tau <= k.a1 ? tau * TW.gamma(k.v) : k.t1 + (tau - k.a1) * TW.gamma(k.w); },
  /* flashes sent once a year by each twin, with when and where they are received */
  flashes(k) {
    const earth = [], ship = [];
    for (let n = 1; n <= k.T + 1e-9; n++) { // sent from Earth at t=n, caught by the ship
      let t = n / (1 - k.v); if (t > k.t1 + 1e-9) t = (k.L + k.w * k.t1 + n) / (1 + k.w); t = Math.min(t, k.T); const p = TW.at(k, t); earth.push({ sent: n, t, x: p.x, tau: p.tau });
    }
    for (let n = 1; n <= k.age + 1e-9; n++) { const t = TW.inv(k, n), x = TW.at(k, t).x; ship.push({ sent: n, t0: t, x0: x, t: t + x }); }
    return { earth, ship };
  },
  /* what the traveler reckons Earth's clock reads "right now" */
  nowOnEarth(k, t) { const p = TW.at(k, t); return t <= k.t1 ? t - k.v * p.x : t + k.w * p.x; },
  /* speed up at a (ly/yr^2) to halfway, slow down for the rest; one way */
  rocket(d, a = 1.0323) { const u = 1 + a * d / 2, eta = Math.acosh(u); return { ship: 2 * eta / a, earth: 2 * Math.sinh(eta) / a, vmax: Math.tanh(eta), gap: 1 / Math.cosh(eta) }; },
  /* age along a route given as points [t, x] */
  routeAge(p) { let s = 0; for (let i = 1; i < p.length; i++) s += Math.sqrt(Math.max(0, (p[i][0] - p[i - 1][0]) ** 2 - (p[i][1] - p[i - 1][1]) ** 2)); return s; },
  fmt(y) { // a length of time in friendly units
    const s = y * 31557600, f = (n, u) => { const r = n >= 100 ? Math.round(n).toLocaleString("en-US") : n >= 10 && u !== "year" ? n.toFixed(0) : n.toFixed(1); return r + " " + u + (r === "1.0" || r === "1" ? "" : "s"); };
    return y >= 1e6 ? (y / 1e6).toFixed(1) + " million years" : y >= 1 ? f(y, "year") : s >= 86400 * 60 ? f(s / 2629800, "month") : s >= 86400 ? f(s / 86400, "day") : s >= 3600 ? f(s / 3600, "hour") : s >= 60 ? f(s / 60, "minute") : s >= 1 ? f(s, "second") : s >= 1e-3 ? f(s * 1e3, "millisecond") : s >= 1e-6 ? f(s * 1e6, "microsecond") : f(s * 1e9, "nanosecond");
  },
  HOME: "#d9431c", SHIP: "#d98a00", LIGHT: "#8b93b8", INK: "#141a33",
  dot(x, X, Y, r, c, ring) { x.beginPath(); x.arc(X, Y, r, 0, 7); x.fillStyle = c; x.fill(); if (ring) { x.lineWidth = 2.5; x.strokeStyle = ring; x.stroke(); } },
  line(x, pts, c, w, dash) { x.beginPath(); pts.forEach((p, i) => i ? x.lineTo(...p) : x.moveTo(...p)); x.strokeStyle = c; x.lineWidth = w; x.lineCap = x.lineJoin = "round"; const keep = x.getLineDash(); if (dash) x.setLineDash(dash); x.stroke(); x.setLineDash(keep); },
  text(x, s, X, Y, c, size = 15, al = "left", wt = 600) { size = Math.max(size, MINPX); x.font = `${wt} ${size}px Figtree, "Segoe UI", sans-serif`; x.fillStyle = c; x.textAlign = al; x.textBaseline = "middle"; x.fillText(s, X, Y); },
  /* standard spacetime diagram frame. returns mapping functions */
  frame(x, W, H, T, L, o = {}) {
    const fs = o.fs || Math.max(13, Math.min(18, H / 34)), l = fs * 3.6, b = fs * 3.1, t = fs * 1.6, r = fs * 1.4, s = Math.min((W - l - r) / L, (H - t - b) / T), sx = o.free ? (W - l - r) / L : s, sy = (H - t - b) / T;
    const ox = o.free ? l : l + Math.max(0, (W - l - r - L * s) / 2) * (o.center ?? .5), X = q => ox + q * sx, Y = q => H - b - q * sy, dk = o.dark, gc = dk ? "#ffffff22" : "#e3e7f3", tc = dk ? "#c9d4f8" : "#525a78";
    const step = m => { const p = 10 ** Math.floor(Math.log10(m / 5)); return [1, 2, 5, 10].map(k => k * p).find(k => m / k <= 7) || 10 * p; }, st = step(T), sl = step(L);
    for (let q = 0; q <= T + 1e-9; q += st) { TW.line(x, [[X(0), Y(q)], [X(L), Y(q)]], gc, 1); TW.text(x, +q.toFixed(3) + "", X(0) - fs * .7, Y(q), tc, fs * .9, "right", 500); }
    for (let q = 0; q <= L + 1e-9; q += sl) { TW.line(x, [[X(q), Y(0)], [X(q), Y(T)]], gc, 1); TW.text(x, +q.toFixed(3) + "", X(q), Y(0) + fs, tc, fs * .9, "center", 500); }
    TW.text(x, o.xl || "Distance from Earth (light-years)", X(L / 2), Y(0) + fs * 2.3, tc, fs * .95, "center"); x.save(); x.translate(ox - fs * 2.7, Y(T / 2)); x.rotate(-Math.PI / 2); TW.text(x, o.yl || "Time on Earth (years)", 0, 0, tc, fs * .95, "center"); x.restore();
    return { X, Y, fs, tc, invX: p => (p - ox) / sx, invY: p => (H - b - p) / sy, sx, sy };
  }
};
if (typeof module !== "undefined") module.exports = window.TW;
