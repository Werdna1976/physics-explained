/* Scenery and props for exhibits: rooms, hills, crowds, the couch and its cat. */
window.SC = (() => {
  const INK = "#141a33", rnd = i => { const s = Math.sin(i * 127.1 + 311.7) * 43758.5; return s - Math.floor(s); };
  const box = (x, X, Y, w, h, r, c) => { x.fillStyle = c; x.beginPath(); x.roundRect(X, Y, w, h, r); x.fill(); };
  const blob = (x, X, Y, a, b, c, r = 0) => { x.fillStyle = c; x.beginPath(); x.ellipse(X, Y, a, b, r, 0, 7); x.fill(); };
  const fade = (x, X, Y, w, h, a, b) => { const g = x.createLinearGradient(0, Y, 0, Y + h); g.addColorStop(0, a); g.addColorStop(1, b); x.fillStyle = g; x.fillRect(X, Y, w, h); };
  /* call f(screenX, index) for things spaced `gap` apart, scrolled by cam */
  const each = (W, gap, cam, f) => { for (let i = Math.floor((cam - gap) / gap); i <= (cam + W + gap) / gap; i++) f(i * gap - cam, i); };
  const hills = (x, W, base, cam, amp, c, seed = 0) => { x.fillStyle = c; x.beginPath(); x.moveTo(0, base); for (let i = 0; i <= 60; i++) { const X = i / 60 * W, u = (X + cam) / W; x.lineTo(X, base - amp * (.55 + .3 * Math.sin(u * 5.1 + seed) + .15 * Math.sin(u * 13.7 + seed * 2))); } x.lineTo(W, base); x.fill(); };
  const peaks = (x, W, base, cam, h, c, snow) => each(W, h * 1.5, cam, (X, i) => { const k = h * (.6 + .4 * rnd(i)); x.fillStyle = c; x.beginPath(); x.moveTo(X - k * .95, base); x.lineTo(X, base - k); x.lineTo(X + k * .95, base); x.fill(); x.fillStyle = snow; x.beginPath(); x.moveTo(X, base - k); x.lineTo(X + k * .29, base - k * .7); x.lineTo(X + k * .1, base - k * .76); x.lineTo(X - k * .06, base - k * .67); x.lineTo(X - k * .28, base - k * .71); x.fill(); });
  const pine = (x, X, Y, s, c = "#2f7a52", snow) => { box(x, X - s * .06, Y - s * .2, s * .12, s * .2, 1, "#6a4024"); for (let i = 0; i < 3; i++) { const y = Y - s * (.15 + i * .26), w = s * (.36 - i * .08); x.fillStyle = c; x.beginPath(); x.moveTo(X - w, y); x.lineTo(X, y - s * .42); x.lineTo(X + w, y); x.fill(); if (snow) { x.fillStyle = "#fff"; x.beginPath(); x.moveTo(X - w * .42, y - s * .245); x.lineTo(X, y - s * .42); x.lineTo(X + w * .42, y - s * .245); x.fill(); } } };
  /* couch centred on X, feet at Y, s = half its width. scare 0..1 = how alarmed the cat is */
  const couch = (x, X, Y, s, scare = 0, t = 0, cat = true) => {
    x.save(); x.translate(X, Y); x.scale(s / 100, s / 100);
    for (const q of [-82, 82]) box(x, q - 6, -16, 12, 16, 3, "#6a3d1c");
    box(x, -88, -92, 176, 66, 18, "#0f7d70"); box(x, -80, -86, 78, 46, 12, "#1a978a"); box(x, 2, -86, 78, 46, 12, "#1a978a");
    if (cat) { const j = scare > .5 ? Math.sin(t * 40) * 1.5 : 0, k = "#1d2233"; x.save(); x.translate(18 + j, -44 - scare * 5);
      TW.line(x, scare > .3 ? [[-24, -14], [-42, -34], [-46, -64 - scare * 14]] : [[-24, -8], [-44, -4], [-54, -14]], k, scare > .3 ? 11 : 7);
      blob(x, 0, -17, 27, 21, k); blob(x, 24, -40, 18, 16, k); for (const q of [14, 33]) { x.fillStyle = k; x.beginPath(); x.moveTo(q - 7, -48); x.lineTo(q + (q > 20 ? 4 : -3), -66); x.lineTo(q + 7, -49); x.fill(); }
      const e = 4 + scare * 3.5; for (const q of [18, 31]) { blob(x, q, -41, e, e, "#ffe45c"); blob(x, q, -41, scare > .3 ? 1.6 : 1.4, scare > .3 ? 2 : 3.6, INK); }
      if (scare > .3) { TW.line(x, [[-18, 0], [-24, 8]], k, 6); TW.line(x, [[18, 0], [26, 8]], k, 6); blob(x, 26, -30, 3, 3.6, "#e8748a"); for (let i = 0; i < 5; i++) TW.line(x, [[-20 + i * 9, -34], [-24 + i * 9, -42]], k, 3); }
      x.restore(); }
    box(x, -92, -44, 184, 30, 10, "#13897c"); box(x, -104, -68, 26, 56, 12, "#0c6b60"); box(x, 78, -68, 26, 56, 12, "#0c6b60"); x.restore();
  };
  const penguin = (x, X, Y, s, up, scarf) => { x.save(); x.translate(X, Y - (up ? s * .22 : 0)); blob(x, 0, -s * .5, s * .3, s * .5, INK); blob(x, s * .04, -s * .42, s * .2, s * .36, "#fff"); for (const q of [-1, 1]) { x.save(); x.translate(q * s * .27, -s * .66); x.rotate(q * (up ? -2.2 : -.25)); blob(x, 0, s * .16, s * .07, s * .2, INK); x.restore(); blob(x, q * s * .1, -s * .8, s * .045, s * .05, "#fff"); blob(x, q * s * .1, -s * .8, s * .022, s * .028, INK); blob(x, q * s * .12, 0, s * .11, s * .04, "#ff9a2e"); } x.fillStyle = "#ff9a2e"; x.beginPath(); x.moveTo(-s * .06, -s * .74); x.lineTo(s * .06, -s * .74); x.lineTo(0, -s * .64); x.fill(); if (scarf) box(x, -s * .25, -s * .63, s * .5, s * .09, 3, scarf); x.restore(); };
  /* balls-of-people crowd, hopping when cheer is true */
  const crowd = (x, W, Y, s, t, cheer) => { const C = ["#e4572e", "#2050c0", "#ffb52e", "#2f8f4e", "#92307d"], S = ["#e8a87c", "#c98a5a", "#8a5a3a", "#f2c6a0"]; for (let i = 0; i <= W / (s * 1.15); i++) { const X = i * s * 1.15 + rnd(i) * s * .3, y = Y - (cheer ? Math.abs(Math.sin(t * 6 + i * 1.7)) * s * .4 : 0); blob(x, X, y, s * .5, s * .55, C[i * 7 % 5]); if (cheer) for (const q of [-1, 1]) TW.line(x, [[X + q * s * .4, y - s * .1], [X + q * s * .6, y - s * .95]], C[i * 7 % 5], s * .16); blob(x, X, y - s * .72, s * .33, s * .33, S[i * 3 % 4]); } };
  /* wooden double pendulum ball, brass by default */
  const brass = (x, X, Y, r, a = "#fff2c0", b = "#e0a83a", c = "#7a4a10") => { const g = x.createRadialGradient(X - r * .35, Y - r * .4, r * .08, X, Y, r); g.addColorStop(0, a); g.addColorStop(.45, b); g.addColorStop(1, c); x.fillStyle = g; x.beginPath(); x.arc(X, Y, r, 0, 7); x.fill(); };
  return { rnd, box, blob, fade, each, hills, peaks, pine, couch, penguin, crowd, brass };
})();
