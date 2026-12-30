/* Light-wave helpers for the double slit pages. Lengths in millimeters unless noted. */
window.LX = {
  /* approximate screen color for a wavelength in nanometers, as 0..1 RGB */
  rgb(n) {
    let r = 0, g = 0, b = 0;
    if (n < 440) { r = (440 - n) / 60; b = 1; } else if (n < 490) { g = (n - 440) / 50; b = 1; } else if (n < 510) { g = 1; b = (510 - n) / 20; } else if (n < 580) { r = (n - 510) / 70; g = 1; } else if (n < 645) { r = 1; g = (645 - n) / 65; } else r = 1;
    const f = n < 420 ? .35 + .65 * (n - 380) / 40 : n > 680 ? .35 + .65 * (750 - n) / 70 : 1; return [r, g, b].map(c => Math.max(0, Math.min(1, c * f)));
  },
  css(n, k = 1) { return "rgb(" + LX.rgb(n).map(c => Math.round(255 * Math.pow(c * k, .8))).join(",") + ")"; },
  name: n => n < 450 ? "violet" : n < 490 ? "blue" : n < 505 ? "blue-green" : n < 565 ? "green" : n < 590 ? "yellow" : n < 625 ? "orange" : "red",
  sinc: u => Math.abs(u) < 1e-6 ? 1 : Math.sin(u) / u,
  /* brightness at y mm on a screen L mm away: slit gap d, slit width a, wavelength nm. One open slit in the middle = 1 */
  bright(y, o) {
    const l = o.nm * 1e-6, s = y / Math.hypot(y, o.L), e = LX.sinc(Math.PI * o.a * s / l) ** 2; if (o.one) { const s1 = (y - o.one * o.d / 2) / o.L; return LX.sinc(Math.PI * o.a * s1 / l) ** 2; }
    return 4 * e * Math.cos(Math.PI * o.d * s / l) ** 2;
  },
  stripe: o => o.nm * 1e-6 * o.L / o.d,
  /* paint the screen strip into a rectangle. half = half-width shown, mm */
  strip(x, X, Y, W, H, half, o, scale = 4) {
    const n = Math.max(2, Math.round(W)), im = LX._c || (LX._c = document.createElement("canvas")); im.width = n; im.height = 1; const c = im.getContext("2d"), D = c.createImageData(n, 1), sp = o.white ? [420, 445, 470, 495, 520, 545, 570, 595, 620, 645, 670] : [o.nm];
    const w = [0, 0, 0]; sp.forEach(q => LX.rgb(q).forEach((v, i) => w[i] += v));
    for (let i = 0; i < n; i++) { const y = (i + .5) / n * 2 * half - half, s = [0, 0, 0]; for (const q of sp) { const I = LX.bright(y, { ...o, nm: q }) / scale; LX.rgb(q).forEach((v, j) => s[j] += v * I); } for (let j = 0; j < 3; j++) D.data[i * 4 + j] = 255 * Math.pow(Math.min(1, o.white ? s[j] / w[j] : s[j]), .62); D.data[i * 4 + 3] = 255; }
    c.putImageData(D, 0, 0); x.imageSmoothingEnabled = true; x.drawImage(im, 0, 0, n, 1, X, Y, W, H);
  },
  /* live ripple field on a small grid. sources: [x, y] in wavelengths */
  tank(nx, ny) {
    const cv = document.createElement("canvas"); cv.width = nx; cv.height = ny; const c = cv.getContext("2d"), D = c.createImageData(nx, ny), re = new Float32Array(nx * ny), im = new Float32Array(nx * ny);
    return { cv, re, im,
      /* wx, wy: size of the view in units; wall at x = wx0; slits: list of y; lam */
      solve({ wx, wy, wall, slits, lam, lamp = true }) {
        const k = 2 * Math.PI / lam; re.fill(0); im.fill(0);
        for (let j = 0; j < ny; j++) for (let i = 0; i < nx; i++) { const X = (i + .5) / nx * wx, Y = (j + .5) / ny * wy, p = j * nx + i; if (X < wall) { re[p] = Math.cos(k * (X - wall)); im[p] = Math.sin(k * (X - wall)); continue; }
          for (const s of slits) { const dx = X - wall, dy = Y - s, r = Math.hypot(dx, dy) + .02 * lam, a = 1.15 * (.45 + .55 * dx / r) / Math.sqrt(1 + r / lam * .55); re[p] += a * Math.cos(k * r); im[p] += a * Math.sin(k * r); } }
      },
      paint(ph, col = [0x1f, 0x8f, 0xe0], avg = false) { const C = Math.cos(ph), S = Math.sin(ph), d = D.data; for (let p = 0, q = 0; p < re.length; p++, q += 4) { let h = avg ? (re[p] * re[p] + im[p] * im[p]) * .62 : re[p] * C + im[p] * S; const t = avg ? Math.min(1, h) : Math.max(-1, Math.min(1, h * .9)); for (let j = 0; j < 3; j++) { const dk = [8, 22, 66][j], hi = [214, 240, 255][j]; d[q + j] = avg ? dk + (col[j] - dk) * Math.sqrt(t) : t >= 0 ? col[j] + (hi - col[j]) * t : col[j] + (dk - col[j]) * -t; } d[q + 3] = 255; } c.putImageData(D, 0, 0); }
    };
  }
};
if (typeof module !== "undefined") module.exports = window.LX;
