// Shared drawing engine: turns one step of a problem into shapes, and moves shapes between steps.
const Draw = (() => {
  const W = 640, MID = W / 2, FULL = 600;
  const themes = {
    light: { bg:'#ffffff', ink:'#14161a', soft:'#5d6673', cell:'#f1f3f6', edge:'#aab2bd', line:'#7a8491',
      a:['#ffd23f','#14161a','#c79a00'], g:['#1b8a55','#ffffff','#136b41'], r:['#d93d3d','#ffffff','#a82a2a'],
      b:['#b9d6ff','#14161a','#4b86d6'], p:['#dccbff','#14161a','#8a63d2'], d:['#fafbfc','#a3abb6','#dde1e6'], win:'#4b86d6' },
    dark: { bg:'#1b2026', ink:'#f1f3f5', soft:'#a9b3bf', cell:'#2b323b', edge:'#5b6673', line:'#8b96a3',
      a:['#ffd23f','#14161a','#ffe58a'], g:['#2fae72','#07130d','#7fe0b0'], r:['#e85b5b','#1a0505','#ffa3a3'],
      b:['#35639f','#ffffff','#7fb2f5'], p:['#67489f','#ffffff','#b598ee'], d:['#20262d','#66717e','#343c46'], win:'#7fb2f5' }
  };
  let C = themes.light;
  const FONT = "Inter, 'Helvetica Neue', Arial, sans-serif";
  const tw = (s, fs) => { let n = 0; for (const c of String(s)) n += /[iljI.,:;'|!()\[\] ]/.test(c) ? .34 : /[mwMW→✓]/.test(c) ? .9 : .6; return n * fs; };
  const col = h => h && C[h] ? { fill: C[h][0], tc: C[h][1], stroke: C[h][2] } : { fill: C.cell, tc: C.ink, stroke: C.edge };

  function layout(frame) {
    const P = new Map();
    const put = o => { P.set(o.k, o); return o; };
    const box = (k, x, y, w, h, text, hl, fs, o = {}) => put({ k, z: 2, x, y, w, h, r: 7, text: String(text), fs: Math.min(fs, text === '' ? fs : fs * Math.min(1, (w - 6) / tw(text, fs))), ...col(hl), bold: 1, al: 1, ...o });
    const text = (k, x, y, s, fs, tc, o = {}) => put({ k, z: 3, x, y, w: 0, h: 0, r: 0, text: String(s), fs, tc: tc || C.soft, al: 1, ...o });
    const line = (k, x1, y1, x2, y2, c, o = {}) => put({ k, z: 0, line: 1, x1, y1, x2, y2, bend: 0, c: c || C.line, lw: 2, al: 1, ...o });
    const label = (row, cx, w, y) => { if (!row.label) return y; text(row.id + ':label', cx - w / 2, y + 8, row.label, 14, C.soft, { left: 1 }); return y + 23; };

    const D = {
      arr(o, cx, w, y) {
        const n = o.v.length, fs0 = 19;
        const need = Math.max(o.cs, ...o.v.map(s => tw(s, fs0) + 16));
        const cs = Math.min(need, w / Math.max(n, 1)), h = Math.min(44, Math.max(cs, 34));
        const x0 = cx - cs * n / 2;
        y = label(o, cx, o.label ? Math.max(cs * n, Math.min(w, tw(o.label, 14) + 4), 90) : 0, y);
        if (!n) { put({ k: o.id + ':empty', z: 1, x: cx, y: y + h / 2, w: Math.min(90, w), h, r: 7, text: 'empty', fs: 14, fill: C.bg, stroke: C.edge, dash: 1, tc: C.soft, al: 1 }); }
        o.v.forEach((v, i) => box(o.keys ? o.keys[i] : `${o.id}:${i}`, x0 + cs * (i + .5), y + h / 2, cs - 4, h - 2, v, o.hl[i], fs0));
        if (o.w && o.w[1] >= o.w[0]) put({ k: o.id + ':w', z: 4, x: x0 + cs * (o.w[0] + o.w[1] + 1) / 2, y: y + h / 2, w: cs * (o.w[1] - o.w[0] + 1) + 5, h: h + 9, r: 10, text: '', fs: 1, stroke: C.win, lw: 3, al: 1 });
        y += h;
        if (o.idx && n) { o.v.forEach((_, i) => text(`${o.id}:i${i}`, x0 + cs * (i + .5), y + 14, i, 12)); y += 22; }
        return pointers(o, i => x0 + cs * (Math.max(-1, Math.min(n, i)) + .5), y);
      },
      bars(o, cx, w, y) {
        const n = o.v.length, cs = Math.min(56, w / n), H = 150, m = Math.max(...o.v), x0 = cx - cs * n / 2, u = (H - 22) / m, base = y + H;
        if (o.area) { const [a, b, v] = o.area; put({ k: o.id + ':area', z: 1, x: x0 + cs * (a + b + 1) / 2, y: base - v * u / 2, w: cs * (b - a), h: v * u, r: 0, text: '', fs: 1, fill: C.b[0], stroke: C.b[0], al: .75 }); }
        o.v.forEach((v, i) => { const c = col(o.hl[i]);
          put({ k: `${o.id}:${i}`, z: 2, x: x0 + cs * (i + .5), y: base - v * u / 2, w: cs * .56, h: v * u, r: 4, text: '', fs: 1, ...c, al: 1 });
          text(`${o.id}:t${i}`, x0 + cs * (i + .5), base - v * u - 11, v, 17, o.hl[i] === 'd' ? C.d[1] : C.ink, { bold: 1 });
          text(`${o.id}:i${i}`, x0 + cs * (i + .5), base + 12, i, 12); });
        return pointers(o, i => x0 + cs * (i + .5), base + 20);
      },
      map(o, cx, w, y) {
        const h = 38, g = 8, lines = [[]]; let used = 0;
        for (const [k, v] of o.items) { const s = v === null ? k : `${k} → ${v}`, bw = Math.max(44, tw(s, 18) + 22);
          if (used + bw > w * .9 && used) { lines.push([]); used = 0; } lines.at(-1).push([k, s, bw]); used += bw + g; }
        y = label(o, cx, o.items.length ? Math.max(...lines.map(L => L.reduce((a, b) => a + b[2] + g, -g)), 90) : 90, y);
        if (!o.items.length) put({ k: o.id + ':empty', z: 1, x: cx, y: y + h / 2, w: 90, h, r: 7, text: 'empty', fs: 14, fill: C.bg, stroke: C.edge, dash: 1, tc: C.soft, al: 1 });
        lines.forEach((L, j) => { let x = cx - (L.reduce((a, b) => a + b[2] + g, -g)) / 2;
          for (const [k, s, bw] of L) { box(`${o.id}:${k}`, x + bw / 2, y + j * (h + 7) + h / 2, bw, h, s, o.hl[k], 18, { r: 19 }); x += bw + g; } });
        return y + lines.length * (h + 7) - 3;
      },
      txt(o, cx, w, y) { const c = o.c && C[o.c]; const bw = tw(o.s, 19) + 30;
        put({ k: o.id + ':txt', z: 2, x: cx, y: y + 18, w: Math.min(w, bw), h: 36, r: 6, text: o.s, fs: Math.min(19, 19 * (w - 10) / bw), bold: 1, fill: c ? c[0] : C.bg, stroke: c ? c[2] : C.bg, tc: c ? c[1] : C.ink, al: 1 }); return y + 38; },
      grid(o, cx, w, y) {
        y = label(o, cx, o.v[0].length * o.cs, y);
        const R = o.v.length, K = o.v[0].length, s = o.cs, x0 = cx - s * K / 2;
        if (o.cl) { o.cl.forEach((t, c) => text(`${o.id}:cl${c}`, x0 + s * (c + .5), y + 9, t, 17, C.soft, { bold: 1 })); y += 22; }
        if (o.rl) o.rl.forEach((t, r) => text(`${o.id}:rl${r}`, x0 - 16, y + s * (r + .5), t, 17, C.soft, { bold: 1 }));
        o.v.forEach((row, r) => row.forEach((v, c) => box(o.keys ? o.keys[r][c] : `${o.id}:${r},${c}`, x0 + s * (c + .5), y + s * (r + .5), s - 4, s - 4, v, o.hl[`${r},${c}`], 20, { r: 6 })));
        return y + s * R + 2;
      },
      tree(o, cx, w, y) {
        y = label(o, cx, w * .5, y);
        const lv = o.lv || 1 + Math.max(...o.n.map(n => Math.floor(Math.log2(n[2] + 1)))), pos = {}, gap = o.gap;
        const span = Math.min(w, lv >= 4 ? 520 : 420);
        for (const [k, , i] of o.n) { const d = Math.floor(Math.log2(i + 1)), m = 2 ** d; pos[i] = [cx - span / 2 + span * (i - m + 1 + .5) / m, y + 22 + d * gap, k]; }
        for (const [k, v, i] of o.n) { const [x, yy] = pos[i]; if (i) { const p = pos[(i - 1) >> 1]; if (p) line(`${o.id}:e${k}`, p[0], p[1], x, yy); }
          box(`${o.id}:${k}`, x, yy, 42, 42, v, o.hl[k], 18, { r: 21 });
          if (o.tags[k] !== undefined) { const s = o.tags[k], bw = tw(s, 14) + 12; const below = lv - 1 === Math.floor(Math.log2(i + 1)) || span / 2 ** Math.floor(Math.log2(i + 1)) < 150;
            put({ k: `${o.id}:tag${k}`, z: 3, x: below ? x : i % 2 ? x - 25 - bw / 2 : x + 25 + bw / 2, y: below ? yy + 32 : yy - 12, w: bw, h: 20, r: 4, text: s, fs: 14, bold: 1, fill: C.bg, tc: C.ink, al: 1 }); } }
        return y + 44 + (lv - 1) * gap + (Object.keys(o.tags).length ? 20 : 2);
      },
      ll(o, cx, w, y) {
        y = label(o, cx, w, y);
        const s = Math.min(100, w / o.cols), H = 78, x0 = cx - s * o.cols / 2, pos = {}, top = y + 34;
        for (const [k, v, c, r] of o.n) { pos[k] = [x0 + s * (c + .5), top + r * H + 20, r, c]; box(`${o.id}:${k}`, ...pos[k].slice(0, 2), 46, 42, v, o.hl[k], 19, { r: 21 }); }
        for (const [a, b] of o.e) { const A = pos[a], B = pos[b]; if (!A || !B) continue; const near = A[2] === B[2] && Math.abs(A[3] - B[3]) === 1;
          if (A[2] !== B[2]) { const dx = B[0] - A[0], dy = B[1] - A[1], l = Math.hypot(dx, dy); line(`${o.id}:>${a}`, A[0] + dx / l * 24, A[1] + dy / l * 24, B[0] - dx / l * 26, B[1] - dy / l * 26, C.ink, { arrow: 1 }); }
          else if (near) { const d = Math.sign(B[0] - A[0]); line(`${o.id}:>${a}`, A[0] + d * 24, A[1], B[0] - d * 26, B[1], C.ink, { arrow: 1 }); }
          else line(`${o.id}:>${a}`, A[0], A[1] - 23, B[0], B[1] - 24, C.ink, { arrow: 1, bend: -52 }); }
        const seen = {};
        o.p.forEach(([name, k]) => { const q = pos[k]; if (!q) return; const j = seen[k] = (seen[k] ?? -1) + 1; text(`${o.id}:p:${name}`, q[0], q[1] + 32 + j * 16, (j ? '' : '▲ ') + name, 14, C.win, { bold: 1 }); });
        return top + o.lr * H - 10;
      },
      graph(o, cx, w, y) {
        y = label(o, cx, w * .9, y);
        const pos = {}, r = o.r, iw = Math.min(w, 560) - 2 * r - 8, ih = o.h - 2 * r;
        for (const [k, , x, yy] of o.n) pos[k] = [cx - iw / 2 + x * iw, y + r + yy * ih];
        for (const [a, b] of o.e) { const A = pos[a], B = pos[b]; if (!A || !B) continue; const dx = B[0] - A[0], dy = B[1] - A[1], l = Math.hypot(dx, dy) || 1, hl = o.ehl[`${a}>${b}`];
          line(`${o.id}:${a}>${b}`, A[0] + dx / l * r, A[1] + dy / l * r, B[0] - dx / l * (r + 3), B[1] - dy / l * (r + 3), hl === 'd' ? C.d[2] : hl ? C[hl][2] : C.line, { arrow: o.dir, lw: hl && hl !== 'd' ? 4 : 2, bend: o.dir && Math.abs(dy) < 5 && o.n.some(([k, , x, yy]) => k !== a && k !== b && Math.abs(pos[k][1] - A[1]) < 5 && (pos[k][0] - A[0]) * (pos[k][0] - B[0]) < 0) ? -46 : 0 }); }
        for (const [k, v] of o.n) { box(`${o.id}:${k}`, ...pos[k], 2 * r, 2 * r, v, o.hl[k], r > 19 ? 18 : 16, { r });
          if (o.tags[k] !== undefined) text(`${o.id}:tag${k}`, pos[k][0] + (o.tags[k] === 'end' ? r + 17 : 0), pos[k][1] + (o.tags[k] === 'end' ? 0 : r + 11), o.tags[k], 13, C.soft, { bold: 1 }); }
        return y + o.h + (Object.values(o.tags).some(t => t !== 'end') ? 16 : 4);
      },
      iv(o, cx, w, y) {
        const x = v => cx - w * .45 + (v - o.lo) / (o.hi - o.lo) * w * .9, h = 32, H = o.rows * h;
        for (let v = o.lo; v <= o.hi; v++) { line(`${o.id}:g${v}`, x(v), y, x(v), y + H, C.d[2], { lw: 1 }); text(`${o.id}:n${v}`, x(v), y + H + 12, v, 13); }
        for (const [k, s, e, c, r] of o.items) box(`${o.id}:${k}`, (x(s) + x(e)) / 2, y + (r + .5) * h, x(e) - x(s), 26, `${s}–${e}`, c, 15, { r: 5 });
        if (o.cur !== null) line(`${o.id}:cur`, x(o.cur), y - 6, x(o.cur), y + H + 2, C.r[0], { lw: 3, dash: 1, z: 3 });
        return y + H + 24;
      },
      h(o, cx, w, y) { const n = o.r.length; return Math.max(...o.r.map((r, i) => D[r.t](r, cx - w / 2 + w * (i + .5) / n, w / n - 14, y))); }
    };
    function pointers(o, X, y) {
      const put_ = []; let deep = 0;
      o.p.forEach(([name, i]) => { const w = tw(name, 15) + 26, x = X(i); let j = 0; while (put_.some(q => q.j === j && Math.abs(q.x - x) < (q.w + w) / 2)) j++;
        put_.push({ x, w, j }); deep = Math.max(deep, j + 1); text(`${o.id}:p:${name}`, x, y + 9 + j * 16, '▲ ' + name, 15, C.win, { bold: 1 }); });
      return y + (o.p.length ? Math.max(20, deep * 17) : 0);
    }
    let y = 14;
    for (const r of frame.rows) y = D[r.t](r, MID, FULL, y) + 14;
    return { P, h: y };
  }

  const hex = c => [1, 3, 5].map(i => parseInt(c.slice(i, i + 2), 16));
  const mix = (a, b, t) => !a || !b ? (t < .5 ? a : b) : a === b ? a : '#' + hex(a).map((v, i) => Math.round(v + (hex(b)[i] - v) * t).toString(16).padStart(2, '0')).join('');
  const nums = ['x', 'y', 'w', 'h', 'r', 'fs', 'al', 'x1', 'y1', 'x2', 'y2', 'bend', 'lw'];
  function between(A, B, t, fly) {
    if (t >= 1 || !A) return [...B.values()];
    const e = t < .5 ? 4 * t ** 3 : 1 - ((-2 * t + 2) ** 3) / 2, out = [];
    for (const [k, b] of B) {
      let a = A.get(k);
      if (!a && fly[k] && A.get(fly[k])) a = { ...b, x: A.get(fly[k]).x, y: A.get(fly[k]).y };
      if (!a) { out.push({ ...b, al: b.al * Math.max(0, e * 2 - 1) }); continue; }
      const m = { ...b };
      for (const n of nums) if (typeof a[n] === 'number' && typeof b[n] === 'number') m[n] = a[n] + (b[n] - a[n]) * e;
      for (const n of ['fill', 'stroke', 'tc', 'c']) m[n] = mix(a[n], b[n], e);
      if (e < .5) m.text = a.text;
      out.push(m);
    }
    for (const [k, a] of A) if (!B.has(k)) out.push({ ...a, al: a.al * Math.max(0, 1 - e * 2) });
    return out;
  }
  function paint(g, list) {
    for (const o of [...list].sort((a, b) => a.z - b.z)) {
      if (o.al <= 0) continue;
      g.globalAlpha = o.al;
      if (o.line) {
        g.strokeStyle = g.fillStyle = o.c; g.lineWidth = o.lw; g.setLineDash(o.dash ? [6, 5] : []);
        const mx = (o.x1 + o.x2) / 2, my = (o.y1 + o.y2) / 2 + o.bend * 1.4;
        g.beginPath(); g.moveTo(o.x1, o.y1); g.quadraticCurveTo(mx, my, o.x2, o.y2); g.stroke(); g.setLineDash([]);
        if (o.arrow) { const a = Math.atan2(o.y2 - my, o.x2 - mx); g.beginPath(); g.moveTo(o.x2, o.y2); g.lineTo(o.x2 - 11 * Math.cos(a - .45), o.y2 - 11 * Math.sin(a - .45)); g.lineTo(o.x2 - 11 * Math.cos(a + .45), o.y2 - 11 * Math.sin(a + .45)); g.fill(); }
        continue;
      }
      if (o.w > 0 && (o.fill || o.stroke)) {
        g.beginPath(); g.roundRect(o.x - o.w / 2, o.y - o.h / 2, o.w, o.h, Math.min(o.r, o.w / 2, o.h / 2));
        if (o.fill) { g.fillStyle = o.fill; g.fill(); }
        if (o.stroke) { g.strokeStyle = o.stroke; g.lineWidth = o.lw || 1.5; g.setLineDash(o.dash ? [5, 4] : []); g.stroke(); g.setLineDash([]); }
      }
      if (o.text !== '') { g.fillStyle = o.tc; g.font = `${o.bold ? 650 : 450} ${o.fs}px ${FONT}`; g.textAlign = o.left ? 'left' : 'center'; g.textBaseline = 'middle'; g.fillText(o.text, o.x, o.y + 1); }
    }
    g.globalAlpha = 1;
  }
  return { W, FONT, layout, between, paint, theme: n => { C = themes[n]; return C; } };
})();
