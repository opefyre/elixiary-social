// story.js: beats 2-10 of the Negroni reel, skinned by window.THEME (one per look). Runs after story-timing.js and timing.js.
// The hook (0-HOOK_END s) is the look's rendered sample clip (<video id="hook">); this file builds everything after it.
// THEME = { plates: {count, bar, hero, end?}, frames: {count: [[px,py,s],...], bar: [...], hero: [...]},
//           camEase, enter(tl, span, t, i), exitCap(tl, el, t), cut(tl, t), wrap(word) -> innerHTML, extras(tl, api) }
(function () {
  const TH = window.THEME, A = window.at, L = window.LINES, DUR = window.DUR, NS = "http://www.w3.org/2000/svg";
  const HOOK_END = TH.hookEnd || 5.8;
  const tl = gsap.timeline({ paused: true });
  // entrance styles, one per look family (kind = "word" | "tag" | "diagram")
  const ROT = [-4, 3, -2, 5, -3, 2];
  const ENTER = {
    slam: (tl, e, t, i, k) => tl.fromTo(e, { opacity: 0, y: k === "tag" ? 0 : 60, x: k === "tag" ? -40 : 0 }, { opacity: 1, y: 0, x: 0, duration: 0.12, ease: "expo.out" }, t),
    ink: (tl, e, t) => tl.fromTo(e, { opacity: 0, y: 26, filter: "blur(8px)" }, { opacity: 1, y: 0, filter: "blur(0px)", duration: 0.42, ease: "power3.out" }, t),
    pop: (tl, e, t) => tl.fromTo(e, { opacity: 0, y: 34, scale: 1.3 }, { opacity: 1, y: 0, scale: 1, duration: 0.3, ease: "expo.out" }, t),
    clay: (tl, e, t) => tl.fromTo(e, { opacity: 0, scaleX: 1.25, scaleY: 0.7, y: 30 }, { opacity: 1, scaleX: 1, scaleY: 1, y: 0, duration: 0.3, ease: "back.out(2.2)" }, t),
    scrap: (tl, e, t, i) => tl.fromTo(e, { opacity: 0, scale: 1.3, rotation: ROT[i % 6] * 3 }, { opacity: 1, scale: 1, rotation: ROT[i % 6], duration: 0.1, ease: "steps(2)" }, t),
    tab: (tl, e, t) => tl.fromTo(e, { opacity: 0, rotationX: -85, y: 20, transformPerspective: 900 }, { opacity: 1, rotationX: 0, y: 0, duration: 0.32, ease: "back.out(1.8)" }, t),
    paste: (tl, e, t) => tl.fromTo(e, { opacity: 0, y: -40, scaleY: 1.12 }, { opacity: 1, y: 0, scaleY: 1, duration: 0.2, ease: "power4.out" }, t),
    fold: (tl, e, t) => tl.fromTo(e, { opacity: 0, rotationX: 88, transformPerspective: 900, filter: "brightness(.6)" }, { opacity: 1, rotationX: 0, filter: "brightness(1)", duration: 0.3, ease: "back.out(1.6)" }, t),
    neon: (tl, e, t) => { [[0, .9], [0.03, .15], [0.07, 1], [0.1, .4], [0.13, 1]].forEach(([d, o]) => tl.set(e, { opacity: o }, t + d)); },
    stamp: (tl, e, t, i, k) => {
      tl.fromTo(e, { opacity: 0, scale: 1.18 }, { opacity: 1, scale: 1, duration: 0.16, ease: "power4.out" }, t);
      const pp = e.querySelector(".p"), cc = e.querySelector(".c");
      if (pp && cc) { tl.fromTo(pp, { x: -16, y: 9 }, { x: -3, y: 2, duration: 0.2, ease: "power3.out" }, t); tl.fromTo(cc, { x: 15, y: -10 }, { x: 3, y: -2, duration: 0.2, ease: "power3.out" }, t); }
    },
  };
  if (!TH.enter) TH.enter = ENTER[TH.style || "pop"];
  const story = document.getElementById("story");
  const mk = (tag, cls, parent = story, html = "") => { const e = document.createElement(tag); if (cls) e.className = cls; if (html) e.innerHTML = html; parent.appendChild(e); return e; };
  const svgEl = (tag, attrs, parent) => { const e = document.createElementNS(NS, tag); for (const k in attrs) e.setAttribute(k, attrs[k]); parent.appendChild(e); return e; };

  // ---------- hook hand-off ----------
  tl.set("#hook", { opacity: 0 }, HOOK_END);
  gsap.set(story, { opacity: 0 }); tl.set(story, { opacity: 1 }, HOOK_END);

  // ---------- plates and camera ----------
  const plates = {};
  for (const k of Object.keys(TH.plates)) { const d = mk("div", "plate"); d.id = "p-" + k; d.innerHTML = `<img src="${TH.plates[k]}" alt="">`; gsap.set(d, { opacity: 0 }); plates[k] = d; }
  const dim = mk("div", "dim"); dim.id = "dim"; gsap.set(dim, { opacity: 0 });
  // framing never shows past the plate's edge: the point is clamped so a scaled still always fills 1080x1920
  const fr = (f, cy = 1000) => {
    const s = f[2], cl = (v, a, b) => Math.min(Math.max(v, a), b);
    const px = s >= 1 ? cl(f[0], 540 / s, 1080 - 540 / s) : f[0], py = s >= 1 ? cl(f[1], cy / s, 1920 - (1920 - cy) / s) : f[1];
    return window.H.frame(px, py, s, 540, cy);
  };
  let live = null;
  // show plate k with framing n at t, drifting in for dur (camera push + a little truck), hard cut unless the theme adds a move
  // a paid clip (THEME.clips: {id, keys, start, dur, frame}) replaces the still plate for shots that fall inside its window
  // a clip plays in front of its still plate; when the clip runs out mid-shot the plate is already there behind it
  const clipAt = (k, t) => (TH.clips || []).find(c => c.keys.includes(k) && t >= c.start - 0.06 && t < c.start + c.dur - 0.4);
  let liveSet = [];
  function shot(k, n, t, dur, opts = {}) {
    const c = clipAt(k, t), cy = opts.cy || 1000, p = plates[k];
    const f = TH.frames[k][n % TH.frames[k].length], a = fr(f, cy);
    const push = opts.push ?? 1.06, dx = opts.dx ?? -18, dy = opts.dy ?? -30;
    const drift = g => fr([g[0] - dx / g[2], g[1] - dy / g[2], g[2] * push], cy);
    liveSet.forEach(e => { if (e !== p) tl.set(e, { opacity: 0 }, t); });
    tl.set(p, { opacity: 1, ...a }, t); tl.to(p, { ...drift(f), duration: dur, ease: TH.camEase || "none" }, t + 0.005);
    liveSet = [p]; live = p;
    if (c) {
      const v = document.getElementById(c.id), g = (c.frames || [[540, 960, 1.0]])[n % (c.frames || [0]).length];
      tl.set(v, { opacity: 1, ...fr(g, cy) }, t); tl.to(v, { ...drift(g), duration: dur, ease: TH.camEase || "none" }, t + 0.005);
      liveSet.push(v); live = v;
    }
    if (TH.cut && !opts.quiet) TH.cut(tl, t, live);
  }
  const dimTo = (o, t, d = 0.25) => tl.to(dim, { opacity: o, duration: d, ease: "power2.inOut" }, t);

  // ---------- type ----------
  const wrap = TH.wrap || (w => w);
  // a caption: words appear on their spoken times (times[] same length as words) or staggered from one time
  function cap(words, times, o = {}) {
    const c = mk("div", "cap " + (o.cls || "")); c.style.top = (o.y ?? 250) + "px"; c.style.fontSize = (o.size || 120) + "px";
    if (o.align) c.style.textAlign = o.align;
    const spans = [];
    (o.rows || [words.length]).reduce((i0, n) => {
      const row = mk("div", "row", c);
      words.slice(i0, i0 + n).forEach((w, j) => {
        const hot = w.startsWith("*"); const s = mk("span", "w" + (hot ? " hot" : ""), row, wrap(hot ? w.slice(1) : w)); spans.push(s);
        row.appendChild(document.createTextNode(" "));
      });
      return i0 + n;
    }, 0);
    spans.forEach((s, i) => { gsap.set(s, { opacity: 0 }); TH.enter(tl, s, Array.isArray(times) ? times[i] : times + i * 0.07, i); });
    if (o.out != null) (TH.exitCap || ((tl, e, t) => tl.to(e, { opacity: 0, duration: 0.12, ease: "power2.in" }, t - 0.12)))(tl, c, o.out);
    return c;
  }
  function tag(text, t, o = {}) {
    const g = mk("div", "tag " + (o.cls || ""), story, (TH.wrapTag || (w => w))(text)); g.style.left = (o.x ?? 90) + "px"; g.style.top = (o.y ?? 1300) + "px";
    gsap.set(g, { opacity: 0 }); TH.enter(tl, g, t, 0, "tag");
    if (o.out != null) tl.to(g, { opacity: 0, duration: 0.12 }, o.out - 0.12);
    return g;
  }
  const kick = (t, amt = 0.05) => { if (live) window.H.kick(tl, live, t, amt); };

  // ---------- B2: his name (l02) ----------
  shot("count", 0, HOOK_END, A("l02", "in") - HOOK_END, { quiet: true });
  cap(["Camillo", "*Negroni"], [A("l02", "camillo"), A("l02", "negroni")], { y: 260, size: 128, rows: [1, 1], out: A("l02", "in") - 0.05 });
  shot("count", 1, A("l02", "in") - 0.04, L.l03.s - A("l02", "in") + 0.4);
  tag("Florence", A("l02", "florence"), { x: 90, y: 300, out: A("l02", "they") + 0.2 });
  cap(["“the", "*Count”"], [A("l02", "the"), A("l02", "count")], { y: 280, size: 150, out: L.l03.s - 0.1 });
  kick(A("l02", "count") + 0.02);

  // ---------- B3: the legend (l03) ----------
  const p3 = L.l03.s - 0.12;
  shot("count", 2, p3, A("l03", "he") - p3);
  tag("Legend says", A("l03", "legend"), { x: 90, y: 260, out: A("l03", "he") });
  cap(["c.", "*1919"], [A("l03", "1919") - 0.08, A("l03", "1919")], { y: 360, size: 190, out: A("l03", "he") });
  shot("bar", 0, A("l03", "he") - 0.04, L.l04.s - A("l03", "he") + 0.2);
  cap(["his", "Americano"], [A("l03", "his"), A("l03", "americano")], { y: 260, size: 112, rows: [1, 1], out: L.l04.s - 0.15 });
  cap(["*stronger"], [A("l03", "stronger")], { y: 520, size: 150, out: L.l04.s - 0.15 });
  kick(A("l03", "stronger") + 0.02, 0.06);

  // ---------- B4: the Americano (l04): a drawn glass fills on the words ----------
  const g4 = L.l04.s - 0.1;
  dimTo(TH.dimLevel ?? 0.86, g4 - 0.05, 0.2);
  cap(["The", "*Americano"], [A("l04", "an"), A("l04", "americano")], { y: 230, size: 120, rows: [1, 1], out: L.l05.s - 0.12 });
  const dg = mk("div", "diagram"); dg.id = "glass1";
  const sv = svgEl("svg", { viewBox: "0 0 1080 1100", width: 1080, height: 1100 }, dg);
  // rocks glass interior x 330-750, y 260-860 (rim to base), drawn with the theme's line
  const defs = svgEl("defs", {}, sv); const cp = svgEl("clipPath", { id: "gin1" }, defs);
  svgEl("path", { d: "M 330 260 L 352 860 Q 354 880 376 880 L 704 880 Q 726 880 728 860 L 750 260 Z" }, cp);
  const liq = svgEl("g", { "clip-path": "url(#gin1)" }, sv);
  const layer = (y0, y1, fill, id) => svgEl("rect", { id, x: 300, y: y0, width: 480, height: y1 - y0, fill, class: "liq" }, liq);
  const lC = layer(680, 880, "var(--campari)", "lC"), lV = layer(480, 680, "var(--vermouth)", "lV"), lS = layer(330, 480, "var(--soda)", "lS");
  const bub = svgEl("g", {}, liq);
  [[400, 450], [455, 400], [520, 440], [590, 380], [640, 455], [700, 410], [430, 360], [560, 350]].forEach(([x, y], i) => svgEl("circle", { cx: x, cy: y, r: 9 + (i % 3) * 3, class: "bubble" }, bub));
  svgEl("path", { d: "M 330 260 L 352 860 Q 354 880 376 880 L 704 880 Q 726 880 728 860 L 750 260", class: "glassline", fill: "none" }, sv);
  svgEl("path", { d: "M 352 905 L 728 905", class: "glassline thin", fill: "none" }, sv);
  gsap.set(dg, { opacity: 0, top: 560 }); tl.set(dg, { opacity: 1 }, g4); TH.enter(tl, dg, g4, 0, "diagram");
  [lC, lV, lS].forEach(r => gsap.set(r, { scaleY: 0, transformOrigin: "50% 100%" }));
  gsap.set(bub, { opacity: 0 });
  tl.to(lC, { scaleY: 1, duration: 0.5, ease: "power2.out" }, A("l04", "camperi"));
  tl.to(lV, { scaleY: 1, duration: 0.5, ease: "power2.out" }, A("l04", "vermouth"));
  tl.to(lS, { scaleY: 1, duration: 0.45, ease: "power2.out" }, A("l04", "topped"));
  tl.to(bub, { opacity: 1, duration: 0.2 }, A("l04", "soda"));
  tl.fromTo(bub, { y: 20 }, { y: -40, duration: L.l05.s - A("l04", "soda"), ease: "none" }, A("l04", "soda"));
  const lab = (t, text, y) => tag(text, t, { x: 790, y: 560 + y - 30, cls: "dlabel", out: L.l05.s });
  lab(A("l04", "camperi"), "Campari", 770); lab(A("l04", "vermouth"), "vermouth", 570); lab(A("l04", "soda"), "soda", 395);
  tag("½ + ½", A("l04", "half"), { x: 90, y: 560 + 640, cls: "dlabel big", out: L.l05.s });
  tl.set(dg, { opacity: 0 }, L.l05.s - 0.1); dimTo(0, L.l05.s - 0.1, 0.01);

  // ---------- B5: the swap (l05) ----------
  shot("bar", 1, L.l05.s - 0.1, L.l06.s - L.l05.s + 0.1);
  cap(["the", "bartender"], [A("l05", "the"), A("l05", "bartender")], { y: 250, size: 104, out: A("l05", "soda") - 0.05 });
  const sw = cap(["soda"], [A("l05", "swapped")], { y: 420, size: 150, cls: "strike", out: L.l06.s - 0.1 });
  tl.fromTo(sw.querySelector(".w"), { "--strike": 0 }, { "--strike": 1, duration: 0.22, ease: "power2.out" }, A("l05", "soda"));
  cap(["→", "*gin"], [A("l05", "for"), A("l05", "gin")], { y: 600, size: 180, out: L.l06.s - 0.1 });
  kick(A("l05", "gin") + 0.02, 0.06);

  // ---------- B6: three bottles, one to one to one (l06) ----------
  const g6 = L.l06.s - 0.12;
  shot("bar", 2, g6, 25.85 - g6, { push: 1.04 });
  dimTo(TH.dimLevel6 ?? 0.78, g6, 0.2);
  const bt = mk("div", "diagram"); bt.id = "bottles";
  const sb = svgEl("svg", { viewBox: "0 0 1080 1000", width: 1080, height: 1000 }, bt);
  const BOT = "M -45 0 L -45 -250 Q -45 -300 -16 -330 L -16 -410 L 16 -410 L 16 -330 Q 45 -300 45 -250 L 45 0 Z";
  const bots = [["var(--gin)", "gin"], ["var(--campari)", "Campari"], ["var(--vermouth)", "vermouth"]].map(([fill, name], i) => {
    const g0 = svgEl("g", { transform: `translate(${300 + i * 240}, 640)` }, sb), g = svgEl("g", {}, g0);
    svgEl("path", { d: BOT, fill, class: "bottle" }, g);
    svgEl("rect", { x: -38, y: -190, width: 76, height: 90, class: "bottlelabel" }, g);
    gsap.set(g, { opacity: 0 }); return g;
  });
  gsap.set(bt, { opacity: 0, top: 380 }); tl.set(bt, { opacity: 1 }, g6);
  bots.forEach((g, i) => tl.fromTo(g, { opacity: 0, y: -60 }, { opacity: 1, y: 0, duration: 0.35, ease: TH.dropEase || "bounce.out" }, A("l06", "three") + i * 0.12));
  cap(["Three", "bottles."], [A("l06", "three"), A("l06", "bottles")], { y: 230, size: 120, out: A("l06", "one") - 0.05 });
  cap(["1", ":", "1", ":", "1"], [A("l06", "one", 1), A("l06", "to", 1), A("l06", "one", 2), A("l06", "to", 2), A("l06", "one", 3)], { y: 250, size: 170, cls: "ratio", out: 25.6 });
  ["gin", "Campari", "vermouth"].forEach((n, i) => tag(n, A("l06", "one", i + 1), { x: 300 + i * 240 - 110, y: 380 + 680, cls: "dlabel center", out: 25.6 }));
  // designed silence before the twist: the bottles hold, the light drops, nothing new arrives
  tl.to(bt, { opacity: 0, duration: 0.3, ease: "power2.in" }, 25.3);
  dimTo(TH.silenceDim ?? 0.94, 25.25, 0.45);

  // ---------- B7: the twist (l07) ----------
  const t7 = A("l07", "except");
  shot("bar", 3, t7 - 0.02, L.l08.s - t7);
  dimTo(0, t7 - 0.02, 0.01);
  cap(["*Except…"], [t7], { y: 250, size: 170, out: A("l07", "bartender") - 0.05 });
  kick(t7 + 0.02, 0.07);
  cap(["the", "bartender", "later", "said"], [A("l07", "the"), A("l07", "bartender"), A("l07", "later"), A("l07", "said")], { y: 250, size: 96, out: A("l07", "first") - 0.05 });
  tag("Fosco Scarselli, 1962 interview", A("l07", "later"), { x: 90, y: 1360, cls: "source", out: L.l08.s - 0.1 });
  cap(["the", "first", "one", "had", "just"], [A("l07", "the", 2), A("l07", "first"), A("l07", "one"), A("l07", "had"), A("l07", "just")], { y: 250, size: 96, out: A("l07", "a") - 0.02 });
  cap(["a", "few", "*drops", "of", "*gin"], [A("l07", "a"), A("l07", "few"), A("l07", "drops"), A("l07", "of"), A("l07", "gin")], { y: 250, size: 120, rows: [2, 3], out: L.l08.s - 0.1 });
  const dr = mk("div", "diagram"); dr.id = "drops";
  const sd = svgEl("svg", { viewBox: "0 0 1080 700", width: 1080, height: 700 }, dr);
  const DX = (TH.drops?.x ?? 540) - 540, DY = TH.drops?.y ?? 640;
  sd.style.transform = `translateX(${DX}px) scale(${TH.drops?.s ?? 1})`;
  svgEl("circle", { cx: 540, cy: 380, r: 230, class: "badge" }, sd);
  svgEl("path", { d: "M 440 330 L 452 560 L 628 560 L 640 330", class: "glassline", fill: "none" }, sd);
  const drops = [0, 1, 2].map(i => { const d = svgEl("path", { d: "M 0 -26 C 10 -10 16 0 16 8 A 16 16 0 0 1 -16 8 C -16 0 -10 -10 0 -26 Z", fill: "var(--gin)", class: "drop", transform: `translate(${520 + i * 22}, 180)` }, sd); gsap.set(d, { opacity: 0 }); return d; });
  gsap.set(dr, { opacity: 0, top: DY }); tl.set(dr, { opacity: 1 }, A("l07", "few") - 0.1); TH.enter(tl, dr, A("l07", "few") - 0.1, 0, "diagram");
  [A("l07", "few"), A("l07", "drops"), A("l07", "gin")].forEach((t, i) => {
    tl.set(drops[i], { opacity: 1 }, t);
    tl.fromTo(drops[i], { y: 0 }, { y: 330, duration: 0.42, ease: "power2.in" }, t);
    tl.to(drops[i], { opacity: 0, duration: 0.05 }, t + 0.42);
  });
  tl.to(dr, { opacity: 0, duration: 0.12 }, L.l08.s - 0.1);

  // ---------- B8: decades later (l08): a timeline ----------
  const t8 = L.l08.s - 0.1;
  dimTo(1, t8, 0.01);
  cap(["*Equal", "*parts"], [A("l08", "equal"), A("l08", "parts")], { y: 300, size: 150, rows: [1, 1] });
  cap(["only", "became", "the", "rule"], [A("l08", "only"), A("l08", "became"), A("l08", "the"), A("l08", "rule")], { y: 720, size: 84 });
  const tm = mk("div", "diagram"); tm.id = "timeline";
  const st = svgEl("svg", { viewBox: "0 0 1080 500", width: 1080, height: 500 }, tm);
  const axis = svgEl("path", { d: "M 140 250 L 940 250", class: "axis", fill: "none", "stroke-dasharray": 800, "stroke-dashoffset": 800 }, st);
  svgEl("circle", { cx: 140, cy: 250, r: 16, class: "tick" }, st); svgEl("circle", { cx: 940, cy: 250, r: 16, class: "tick" }, st);
  const mark = svgEl("circle", { cx: 140, cy: 250, r: 30, class: "marker" }, st);
  gsap.set(tm, { opacity: 0, top: 860 }); tl.set(tm, { opacity: 1 }, t8);
  tl.to(axis, { strokeDashoffset: 0, duration: 0.6, ease: "power2.inOut" }, t8 + 0.05);
  tl.fromTo(mark, { attr: { cx: 140 } }, { attr: { cx: 940 }, duration: 0.6, ease: "power3.inOut" }, A("l08", "decades"));
  tag("1919", t8 + 0.2, { x: 80, y: 860 + 300, cls: "year" });
  tag("1953", A("l08", "later"), { x: 840, y: 860 + 300, cls: "year hot" });
  cap(["*decades", "later"], [A("l08", "decades"), A("l08", "later")], { y: 1380, size: 100 });
  tag("UK Bartenders' Guide to Drinks", A("l08", "later") + 0.15, { x: 90, y: 1500, cls: "source" });
  const out8 = L.l09.s - 0.1;
  tl.to(story.querySelectorAll(".cap, .tag"), { opacity: 0, duration: 0.01 }, out8); // a clean slate (only already-hidden or B8 items remain visible at this point)
  tl.set(tm, { opacity: 0 }, out8); dimTo(0, out8, 0.01);

  // ---------- B9: today (l09) ----------
  shot("hero", 0, out8, A("l09", "stirred") - out8);
  tag("Today", A("l09", "today"), { x: 90, y: 260, cls: "big" });
  cap(["30", "ml", "*each"], [A("l09", "thirty"), A("l09", "milliliters"), A("l09", "each")], { y: 360, size: 140, rows: [2, 1] });
  shot("hero", 1, A("l09", "stirred") - 0.04, L.l10.s - A("l09", "stirred") + 0.1);
  tag("gin · Campari · vermouth", A("l09", "each") + 0.1, { x: 90, y: 760, cls: "dlabel" });
  tag("stirred over ice", A("l09", "stirred"), { x: 90, y: 1250, cls: "dlabel big" });
  tag("+ an orange slice", A("l09", "orange"), { x: 90, y: 1360, cls: "dlabel big hot" });

  // ---------- B10: the ask (l10) ----------
  const t10 = L.l10.s - 0.15;
  tl.to(story.querySelectorAll(".cap, .tag"), { opacity: 0, duration: 0.01 }, t10);
  dimTo(1, t10, 0.25);
  cap(["Want", "one", "made", "for", "your", "*mood?"], [A("l10", "want"), A("l10", "one"), A("l10", "made"), A("l10", "for"), A("l10", "your"), A("l10", "mood")], { y: 400, size: 96, rows: [3, 3] });
  const lg = mk("div", "logo", story, `<img src="assets/logo.png" alt="">`); gsap.set(lg, { opacity: 0 });
  tl.fromTo(lg, { opacity: 0, scale: 0.6, rotation: -8 }, { opacity: 1, scale: 1, rotation: 0, duration: 0.5, ease: "back.out(2)" }, L.l10.e + 0.25);  // lands with the sonic logo, after the voice
  cap(["Ask", "*Elixiary"], [A("l10", "ask"), A("l10", "elixirie")], { y: 1210, size: 112, cls: "ask" });
  tag("elixiary.com", A("l10", "elixirie") + 0.5, { x: 0, y: 1400, cls: "url" });

  if (TH.extras) TH.extras(tl, { mk, tag, cap, shot, plates, kick, A, L, story });
  tl.to({}, { duration: DUR }, 0);
  window.STORY_TL = tl;
})();
