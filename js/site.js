/* Shared frame for chapter pages: top bar, contents rail, chapter tabs, next/back. */
(function () {
  const esc = s => s.replace(/[&<>"]/g, c => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  const root = document.body.dataset.root || "", here = document.body.dataset.page;
  const page = SITE.pages.find(p => p.url === here); if (!page) return;
  const href = p => p.url ? root + p.url : root + "index.html#" + p.part.id;
  document.documentElement.style.setProperty("--c", page.part.color);
  const seen = JSON.parse(localStorage.getItem("seen") || "[]"); if (!seen.includes(here)) { seen.push(here); try { localStorage.setItem("seen", JSON.stringify(seen)); } catch (e) {} }

  const main = document.querySelector("main"), shell = document.createElement("div"); shell.className = "shell";
  main.before(shell);
  const heads = [...main.querySelectorAll("[data-nav]")];
  shell.innerHTML = `<nav class="rail" id="rail" aria-label="Table of contents">` + SITE.parts.map(p => `
    <details class="p" style="--c:${p.color}" ${p === page.part ? "open" : ""}><summary><i></i>${esc(p.title)}</summary><div class="k">` + p.ch.map(c => `
      <details ${c === page.ch ? "open" : ""}><summary>${c.n} ${esc(c.title)}</summary><div class="k">` + c.pages.map(g => `
        <a href="${href(g)}" class="${g.url ? "" : "plan"}" ${g === page ? 'aria-current="page"' : ""}>${seen.includes(g.url) && g !== page ? "✓ " : ""}${esc(g.title)}</a>` + (g === page ? `<div class="here">${heads.map(h => `<a href="#${h.id}">${esc(h.dataset.nav)}</a>`).join("")}</div>` : "")).join("") + `</div></details>`).join("") + `</div></details>`).join("") + `</nav>`;
  shell.append(main);

  const top = document.createElement("header"); top.className = "top";
  top.innerHTML = `<button class="btn alt" id="menu" aria-expanded="false" aria-controls="rail">Contents</button><a class="name" href="${root}index.html">Physics Explained</a>
    <form class="find"><input id="q" type="search" placeholder="Find a law, idea, or experiment" aria-label="Search" autocomplete="off" list="all"><datalist id="all">${SITE.items.map(i => `<option value="${esc(i.name)}">`).join("")}</datalist></form>
    <div class="seg"><a href="${root}index.html#${page.part.id}">Table of contents</a></div>`;
  shell.before(top);
  top.querySelector("form").onsubmit = e => { e.preventDefault(); const v = q.value.trim(), it = SITE.items.find(i => i.name.toLowerCase() === v.toLowerCase()); location.href = root + "index.html#" + (it ? it.id : "find-" + SITE.slug(v)); };
  menu.onclick = () => menu.setAttribute("aria-expanded", rail.classList.toggle("open"));
  rail.onclick = e => { if (e.target.closest("a")) rail.classList.remove("open"); };
  const cur = rail.querySelector("[aria-current]"); if (cur) rail.scrollTop = cur.offsetTop - 260;

  const bar = document.createElement("div"); bar.className = "chap wrap";
  bar.innerHTML = `<b>${page.ch.n} ${esc(page.ch.title.replace(/^Deep dive: the (.)/, (_, c) => c.toUpperCase()))}</b><nav aria-label="Pages in this chapter">${page.ch.pages.filter((g, n, l) => l.length < 7 || Math.abs(n - Math.max(2, Math.min(l.length - 3, l.indexOf(page)))) < 3).map(g => `<a href="${href(g)}" ${g === page ? 'aria-current="page"' : ""}>${esc(g.title)}</a>`).join("")}</nav>`;
  main.prepend(bar);
  const i = page.ch.pages.indexOf(page), a = page.ch.pages[i - 1], b = page.ch.pages[i + 1], nx = document.createElement("nav"); nx.className = "next"; nx.setAttribute("aria-label", "Next and previous");
  nx.innerHTML = (a ? `<a href="${href(a)}"><small>Back</small><b>${esc(a.title)}</b></a>` : `<a href="${root}index.html#${page.part.id}"><small>Back</small><b>Table of contents</b></a>`) + (b ? `<a href="${href(b)}"><small>Next</small><b>${esc(b.title)}</b></a>` : `<a href="${root}index.html#${page.part.id}"><small>Finished</small><b>Pick another topic</b></a>`);
  main.append(nx);
})();
/* canvas that stays sharp and redraws when resized */
window.stage = function (cv, draw) {
  const x = cv.getContext("2d"); let W = 0, H = 0;
  const go = () => { const d = Math.max(1, devicePixelRatio || 1); W = cv.clientWidth; H = cv.clientHeight; if (cv.width !== Math.round(W * d) || cv.height !== Math.round(H * d)) { cv.width = Math.round(W * d); cv.height = Math.round(H * d); } x.setTransform(d, 0, 0, d, 0, 0); x.clearRect(0, 0, W, H); draw(x, W, H); };
  new ResizeObserver(go).observe(cv); document.fonts && document.fonts.ready.then(go); return go;
};

/* run fn(dt seconds) every frame while the element is on screen */
window.anim = function (el, fn) {
  if (matchMedia("(prefers-reduced-motion:reduce)").matches) return; let on = false, last = 0;
  const go = n => { if (!on) return; fn(Math.max(0, Math.min(.05, (n - last) / 1000))); last = n; requestAnimationFrame(go); };
  new IntersectionObserver(e => { const v = e[e.length - 1].isIntersecting; if (v && !on) { on = true; last = performance.now(); requestAnimationFrame(go); } on = v; }).observe(el);
};
