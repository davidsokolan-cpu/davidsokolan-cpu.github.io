(() => {
  const root = document.documentElement;
  if (matchMedia('(prefers-reduced-motion: reduce)').matches) return;   // the plain page stands on its own
  root.classList.add('cine');

  const $ = (s, el = document) => el.querySelector(s), $$ = (s, el = document) => [...el.querySelectorAll(s)];
  const clamp = (v, a = 0, b = 1) => Math.min(b, Math.max(a, v));
  const ease = t => t * t * (3 - 2 * t), lerp = (a, b, t) => a + (b - a) * t;
  const film = $('.film'), screen = $('.screen'), table = $('.table'), tplate = $('.tplate'), suits = $$('.table .suit'), live = $('.table .live');
  const scenes = $$('.scene'), parts = $$('.scene.part'), fin = $('.scene.fin'), organs = parts.map(s => $('.organ', s));
  const pins = $$('.pin:not(.twin)'), marks = $$('.table .mark'), dots = $$('.dot'), barNow = $('.bar-now'), wires = $$('.wire'), tags = $$('.table .tag');
  const N = parts.length, iA = parts.findIndex(s => s.id === 'agents'), iD = parts.findIndex(s => s.id === 'data');
  const xy = el => [parseFloat(el.style.left), parseFloat(el.style.top)];
  const pin = pins.map(xy), twins = pins.map((p, i) => $(`.pin.twin[data-k="${i}"]`)), pin2 = twins.map(t => t && xy(t));
  const mach = marks.map(xy);                                                   // the machine each part lives in: a spot on the wide shot, in percent
  const org = parts.map(s => s.dataset.at.split(',').map(Number));              // where the organ of each part sits in the figure: the camera goes in there, and the organ comes out from there
  const side = parts.map(s => s.classList.contains('lt') ? -1 : 1);            // which side of it that machine stands on; its column opens on the same side
  const FACE = [52.1, 30.3], FACE_H = 10.2;                                     // the middle of its face on the wide shot, and how tall it is there, in percent
  const lens = scenes.map(s => +s.dataset.len), starts = [];
  let total = 0; lens.forEach(l => { starts.push(total); total += l; });
  let unit = 1, filmTop = 0, cur = 0, target = 0, raf = 0, narrow = false, farDy = 0;
  let P0 = { cx: 0, cy: 0, w: 1, h: 1 }, T0 = { l: 0, t: 0, r: 1, b: 1, w: 1, h: 1 }, home = [];
  let WHOLE = [50, 50], zFar = 1, zIn = 5.5, inAt = FACE, zEnd = 5.5, endAt = FACE;

  const cache = new WeakMap();
  const set = (el, name, val) => { let m = cache.get(el); if (!m) cache.set(el, m = {}); if (m[name] !== val) { m[name] = val; el.style.setProperty(name, val); } };
  const flag = (el, name, on) => { if (el.classList.contains(name) !== on) el.classList.toggle(name, on); };
  // where a point on the wide shot (in percent) sits on screen for a given camera
  const proj = (pt, z, f, dy = 0) => [P0.cx + z * (pt[0] - f[0]) / 100 * P0.w, P0.cy + dy + z * (pt[1] - f[1]) / 100 * P0.h];
  // the camera while a part is open: right in on the figure, on the place its organ sits
  const camOf = i => ({ z: narrow ? 2.7 : 2.4 * Math.max(zFar, .8), f: org[i] });

  /* ---- geometry: the shots, where each organ stands once it is out, and the lines from its pieces to their names ---- */
  function layout() {
    narrow = matchMedia('(max-width: 860px)').matches;
    unit = (film.offsetHeight - screen.offsetHeight) / total;
    filmTop = film.getBoundingClientRect().top + scrollY;
    // measure the room at rest: no zoom, band at its working height, every organ out at its full size
    const was = ['far'].filter(c => screen.classList.contains(c));
    table.style.transition = 'none';
    screen.classList.remove('far'); screen.classList.add('measuring');
    ['--tz', '--fx', '--fy'].forEach(v => tplate.style.removeProperty(v)); cache.delete(tplate);
    const sr = screen.getBoundingClientRect();
    const box = el => { const r = el.getBoundingClientRect(); return { l: r.left - sr.left, t: r.top - sr.top, r: r.right - sr.left, b: r.bottom - sr.top, w: r.width, h: r.height, cx: r.left - sr.left + r.width / 2, cy: r.top - sr.top + r.height / 2 }; };
    const tb = box(table), pl = box(tplate), barH = parseFloat(getComputedStyle(root).getPropertyValue('--bar')) || 52;
    P0 = pl; T0 = tb;
    screen.classList.add('far'); const farH = table.getBoundingClientRect().height; farDy = narrow ? (farH - tb.h) / 2 : 0; screen.classList.remove('far');
    // the two shots right in on its face: its face fills most of the height, and the close-up of it fills the screen
    const faceH = FACE_H / 100 * pl.h, cover = 6.5 * tb.w / pl.w;
    // the whole room, from the top of the picture to the soles of its feet near the foot of it
    const stageH = narrow ? farH : tb.h, RIG = [0, 0], FEET = 95.5;
    zFar = Math.min(1, stageH * 100 / ((FEET - RIG[0]) * pl.h));
    WHOLE = [narrow ? 52 : 50, stageH * 50 / (zFar * pl.h) + RIG[0]];
    if (narrow) screen.style.removeProperty('--tt'); else screen.style.setProperty('--tt', ((RIG[1] - RIG[0]) / 100 * zFar * pl.h + .013 * tb.h).toFixed(1) + 'px');
    if (narrow) {
      zIn = zEnd = clamp(.58 * farH / faceH, 3, 7); inAt = endAt = FACE;
    } else {
      zIn = clamp(.62 * tb.h / faceH, 3, 7.5);
      inAt = [FACE[0] - .15 * tb.w * 100 / (zIn * pl.w), FACE[1] + .02 * tb.h * 100 / (zIn * pl.h)];        // at the start it stands right of the middle, clear of the words
      zEnd = clamp(Math.max(.6 * tb.h / faceH, cover), 3, .8 * tb.h / faceH);
      endAt = [FACE[0], FACE[1] + .07 * tb.h * 100 / (zEnd * pl.h)];                                       // at the end it is in the middle, a little high, over the last line
    }
    // each title runs right across the screen, as big as it can be on one line (on a phone: the term on one line, the name on the next)
    parts.forEach(s => {
      const h = $('.ptitle', s), t = $('h2', h), cs = getComputedStyle(h);
      t.style.removeProperty('--fs');
      // (on a phone the title may run past the plate it stands on, as far as the edge of the screen)
      const room = narrow ? innerWidth - 2 * parseFloat(cs.paddingLeft) : $('.trow', h).clientWidth, w = Math.max(t.scrollWidth, ...$$('span', t).map(e => e.getBoundingClientRect().width), narrow ? 0 : t.getBoundingClientRect().width);
      if (w > room + .5) t.style.setProperty('--fs', (Math.floor(parseFloat(getComputedStyle(t).fontSize) * room / w * 10) / 10) + 'px');
      s.style.setProperty('--hh', h.offsetHeight + 'px');
    });
    parts.forEach((s, i) => {
      const ob = box(organs[i]);
      home[i] = [ob.cx, ob.cy];
      // a line from each name to its piece of the organ: out of the inner edge of the name, level for a little, then straight to the spot
      $('.lines', s).innerHTML = narrow ? '' : $$('.call', s).map(c => {
        const b = box(c), sp = box($(`.spot[data-j="${c.dataset.j}"]`, s)), L = c.classList.contains('L');
        const x0 = L ? b.r : b.l, x1 = x0 + (L ? 22 : -22);
        return `<path class="k draw" pathLength="1" style="--a:${c.style.getPropertyValue('--a')};--d:.05;--z:${c.style.getPropertyValue('--z')};--zd:.04" d="M${x0.toFixed(1)},${b.cy.toFixed(1)}H${x1.toFixed(1)}L${sp.cx.toFixed(1)},${sp.cy.toFixed(1)}"/>`;
      }).join('');
    });
    was.forEach(c => screen.classList.add(c)); screen.classList.remove('measuring');
    table.offsetWidth; table.style.transition = '';
  }

  // a move between the whole room (t = 0) and a close shot (t = 1): the zoom runs evenly, and the aim travels in step with it so nothing swings
  const dolly = (z1, at, t) => {
    const z = zFar * Math.exp(Math.log(z1 / zFar) * t), w = z1 > zFar * 1.001 ? (1 - zFar / z) / (1 - zFar / z1) : t;
    return [z, [lerp(WHOLE[0], at[0], w), lerp(WHOLE[1], at[1], w)]];
  };
  // how far its close-up is opened up: only its head while the room is in view, the whole frame once the camera is right in on it
  const iris = (z, z1) => 1.5 + ease(clamp((z - 1.6) / (z1 * .6 - 1.6))) + 5 * ease(clamp((z - z1 * .62) / (z1 * .26)));

  /* ---- one number drives everything: how far through the film we are ---- */
  function apply(U) {
    const P = scenes.map((s, i) => clamp((U - starts[i]) / lens[i]));
    const ph = P[0], pf = P[P.length - 1];
    scenes.forEach((s, i) => { set(s, '--p', P[i].toFixed(4)); flag(s, 'on', P[i] > 0 && (P[i] < 1 || s === fin)); });
    let now = -1, built = 0;
    parts.forEach((s, i) => {
      const p = P[i + 1], linked = p >= .86;                           // a part is activated once its organ is back in and the camera has pulled back
      flag(pins[i], 'lit', linked); if (twins[i]) flag(twins[i], 'lit', linked);
      // then the green liquid runs from its machine through the hoses on the floor and into the figure
      const hl = ease(clamp((p - .88) / .1));
      set(wires[i], '--hl', hl.toFixed(3)); flag(wires[i], 'on', hl > .985);
      flag(marks[i], 'lit', linked); flag(tags[i], 'lit', linked);
      flag(dots[i], 'done', linked);
      if (p > 0) now = i;
      if (linked) built++;
      set(suits[i], '--s', clamp((p - .86) / .08).toFixed(3));
    });
    const far = pf > 0 || now < 0;
    if (pf > 0) now = -1;
    set(tplate, '--fo', ease(clamp((pf - .04) / .16)).toFixed(3));        // it is finished: whole face, and the technicians step back
    if (live && live.src) { flag(live, 'out', pf > .24); if (pf > .24) live.pause(); else if (live.paused) live.play().catch(() => {}); }
    // from the moment it can act alone until what it's fed is clean, it is under glass: the tube comes down round it and fills, and lifts again once the data part is activated
    const td = ease(clamp((P[iA + 1] - .87) / .07)) * (1 - ease(clamp((P[iD + 1] - .93) / .06)));
    const tl = ease(clamp((P[iA + 1] - .9) / .09)) * (1 - ease(clamp((P[iD + 1] - .87) / .07)));
    set(tplate, '--td', td.toFixed(3)); set(tplate, '--tl', tl.toFixed(3));
    set(table, '--p', pf.toFixed(4)); set(table, '--hp', ph.toFixed(4));
    flag(screen, 'far', far);

    // the camera
    const pn = now >= 0 ? P[now + 1] : 0, back = 1 - ease(clamp((pn - .84) / .08));
    const near = now < 0 ? 0 : ease(clamp((pn - .06) / .15)) * back;                                   // in on the figure, and out again
    const out = now < 0 ? 0 : ease(clamp((pn - .19) / .12)) * (1 - ease(clamp((pn - .78) / .07)));     // how far the organ of this part is out of the figure
    const pull = ease(clamp((ph - .05) / .27));                               // the opening: from right in on its face out to the whole room
    const push = ease(clamp((pf - .63) / .22));                              // the end: back in on its face
    let f = WHOLE, tz = zFar, fk = 1.5;
    if (pf > 0) { [tz, f] = dolly(zEnd, endAt, push); fk = iris(tz, zEnd); }
    else if (now >= 0) { const c = camOf(now); [tz, f] = dolly(c.z, c.f, near); }
    else { [tz, f] = dolly(zIn, inAt, 1 - pull); fk = iris(tz, zIn); }
    set(tplate, '--fx', f[0].toFixed(2)); set(tplate, '--fy', f[1].toFixed(2)); set(tplate, '--tz', tz.toFixed(3)); set(tplate, '--fk', fk.toFixed(3));
    set(table, '--tk', (pf > 0 ? 1 - ease(clamp((pf - .56) / .06)) : now >= 0 ? (1 - ease(clamp((pn - .03) / .09))) + (1 - back) : ph >= .96 ? 1 : 0).toFixed(3));
    set(tplate, '--sf', out.toFixed(3));                                       // the room goes soft behind an organ that is out

    // the organ comes out of the place it sits in the figure, wherever the camera has put that, and grows to its full size in the middle of the screen
    if (now >= 0) {
      const o = organs[now], [x, y] = proj(org[now], tz, f);
      set(o, '--ox', ((x - home[now][0]) * (1 - out)).toFixed(1) + 'px'); set(o, '--oy', ((y - home[now][1]) * (1 - out)).toFixed(1) + 'px');
      set(o, '--os', lerp(.05, 1, out).toFixed(4)); set(o, '--oo', clamp(out * 5).toFixed(3));
    }
    // each machine has a lamp, and a line to the figure
    const gone = pf > 0 ? clamp(push * 2.4) : 0;
    set(tplate, '--pk', (1 - gone).toFixed(3));        // its lamps go out of the last shot too: it is only its face
    marks.forEach((m, i) => {
      // at the start the lamps come on one by one as the room comes into view; right in on its face at the end they are out of the picture
      const up = (ph >= 1 ? 1 : ease(clamp((ph - (.69 + i * .014)) / .05))) * (1 - gone);
      set(m, '--up', up.toFixed(3)); flag(m, 'now', i === now);
      set(wires[i], '--wo', ((now >= 0 && i !== now ? .72 : 1) * (1 - gone)).toFixed(3));
    });
    dots.forEach((d, i) => flag(d, 'now', i === now));
    const label = now < 0 ? '' : `${parts[now].dataset.name}, part ${now + 1} of ${N}`;
    if (barNow.textContent !== label) barNow.textContent = label;
    set(root, '--v', (pf > 0 ? 100 : built * 100 / N).toFixed(1));
  }

  function tick() {
    raf = 0;
    const d = target - cur;
    cur = Math.abs(d) < .0008 ? target : cur + d * .13;
    apply(cur);
    if (cur !== target) raf = requestAnimationFrame(tick);
  }
  function onScroll() {
    target = clamp((scrollY - filmTop) / unit, 0, total);
    if (!raf) raf = requestAnimationFrame(tick);
  }

  /* ---- controls ---- */
  const spot = i => filmTop + (starts[i + 1] + lens[i + 1] * .5) * unit;
  document.addEventListener('click', e => {
    const a = e.target.closest('a[href^="#"]');
    if (!a) return;
    const id = a.getAttribute('href').slice(1), i = parts.findIndex(s => s.id === id);
    if (i >= 0) { e.preventDefault(); scrollTo({ top: spot(i), behavior: 'smooth' }); }
    else if (id === 'top') { e.preventDefault(); scrollTo({ top: 0, behavior: 'smooth' }); }
  });
  /* ---- the technicians never stop: a short take of them at work, looped, over the still wherever something moves. If it can't play, the still room stays ---- */
  if (live) {
    const roll = () => { live.addEventListener('playing', () => live.classList.add('on'), { once: true }); live.src = live.dataset.src; live.play().catch(() => {}); };
    if (document.readyState === 'complete') roll(); else addEventListener('load', roll);
  }

  let pending = 0;
  const relayout = () => { clearTimeout(pending); pending = setTimeout(() => { layout(); onScroll(); apply(cur); }, 80); };
  addEventListener('scroll', onScroll, { passive: true });
  addEventListener('resize', relayout);
  addEventListener('load', relayout);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(relayout);

  layout();
  const start = parts.findIndex(s => '#' + s.id === location.hash);
  if (start >= 0) scrollTo(0, spot(start));
  cur = target = clamp((scrollY - filmTop) / unit, 0, total);
  apply(cur);
})();
