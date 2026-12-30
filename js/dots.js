/* Single-particle hits drawn from the real double slit odds. Screen is [-1, 1]. */
window.QD = {
  /* envelope of one slit and the cosine of the two-slit phase. n = stripes across the half screen */
  env: (y, w = 1.6) => LX.sinc(y * w * 1.6) ** 2,
  /* odds, with the tallest stripe = 2. One slit alone gives half the light of two */
  P: (y, o) => { const e = QD.env(y, o.w), v = o.v ?? 1; return o.mode === "L" || o.mode === "R" ? e * .5 : e * (1 + v * Math.cos(2 * Math.PI * y * (o.n || 5) + (o.ph || 0))); },
  pick(o) { for (;;) { const y = Math.random() * 2 - 1; if (Math.random() * 2 < QD.P(y, o)) return y; } },
  /* a bank of dots kept on its own canvas, so 70,000 stay cheap */
  bank(bins = 120) {
    const cv = document.createElement("canvas"), x = cv.getContext("2d"), b = { cv, n: 0, hist: new Float32Array(bins), W: 0, H: 0, pts: [],
      size(W, H) { const d = Math.max(1, devicePixelRatio || 1); if (b.W === W && b.H === H) return; b.W = W; b.H = H; cv.width = W * d; cv.height = H * d; x.setTransform(d, 0, 0, d, 0, 0); b.pts.forEach(p => b.put(p)); },
      put(p) { const r = p[3] || (b.n > 8000 ? 1.1 : b.n > 1500 ? 1.5 : 2.6) * Math.max(.55, Math.min(1, b.W / 620)); x.globalAlpha = b.n > 20000 ? .4 : b.n > 4000 ? .6 : .95; x.fillStyle = p[2] || "#e9dcff"; x.beginPath(); x.arc((p[0] + 1) / 2 * b.W, p[1] * b.H, r, 0, 7); x.fill(); x.globalAlpha = 1; },
      add(y, c, r) { const p = [y, .03 + .94 * Math.random(), c, r]; b.n++; b.hist[Math.min(bins - 1, Math.floor((y + 1) / 2 * bins))]++; if (b.pts.length < 9000) b.pts.push(p); if (b.W) b.put(p); return p; },
      clear() { b.n = 0; b.pts = []; b.hist.fill(0); x.clearRect(0, 0, b.W, b.H); } };
    return b;
  },
  bars(x, h, X, Y, W, H, c, k = 1) { let m = 1; for (const q of h) m = Math.max(m, q); m = Math.max(m, 6) * k; const w = W / h.length; x.fillStyle = c; h.forEach((q, i) => { const t = Math.min(H, q / m * H); x.fillRect(X + i * w, Y + H - t, w - .6, t); }); return m; }
};
