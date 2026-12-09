'use strict';
/* Luyện thi Trạng Nguyên Tiếng Việt lớp 2 – làm bài, chấm điểm, xem lời giải kiểu Azota */
const TOP = window.TOPICS, EX = window.EXAMS;
const app = document.getElementById('app');
const LS = 'tnc1:';
const load = k => { try { return JSON.parse(localStorage.getItem(LS + k)); } catch (e) { return null; } };
const save = (k, v) => localStorage.setItem(LS + k, JSON.stringify(v));
const esc = s => String(s).replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
const fmt = s => esc(s).replace(/\*\*(.+?)\*\*/g, '<b>$1</b>').replace(/\n/g, '<br>');
const ABC = 'ABCDEFGH';
const PTS = 10;
const optHTML = (o, names) => typeof o === 'string' ? fmt(o)
  : `<span class="emo">${o.e}</span>${names ? `<small>${esc(o.n)}</small>` : ''}`;
const optText = o => typeof o === 'string' ? o : o.e + ' ' + o.n;
const topicOf = id => TOP.find(t => t.id === id);
const TYPE = { mc: 'Trắc nghiệm', multi: 'Chọn nhiều đáp án', order: 'Sắp xếp', fill: 'Điền vào chỗ trống',
  select: 'Chọn từ điền vào chỗ trống', match: 'Nối', group: 'Phân loại' };
const LVCLS = { 3: 'hard', 2: 'mid', 1: 'easy' };

/* ---------- chuẩn hoá câu trả lời gõ phím (hoà = hòa) ---------- */
const TONEFIX = [];
['oa', 'oe', 'uy'].forEach(b => ['̀', '́', '̉', '̃', '̣'].forEach(m => {
  TONEFIX.push([new RegExp((b[0] + b[1] + m).normalize('NFC') + '(?!\\p{L})', 'gu'), (b[0] + m + b[1]).normalize('NFC')]);
}));
function norm(s, cs) {
  s = String(s || '').normalize('NFC').trim().replace(/\s+/g, ' ').replace(/[.。]$/, '');
  if (!cs) s = s.toLowerCase();
  TONEFIX.forEach(([re, to]) => { s = s.replace(re, to); });
  return s;
}

/* ---------- chấm ---------- */
const blanks = q => q.parts.filter(p => typeof p !== 'string');
function answered(q, a) {
  if (a == null) return false;
  switch (q.t) {
    case 'mc': return true;
    case 'multi': return a.length > 0;
    case 'order': return a.length === q.items.length;
    case 'fill': case 'select': return blanks(q).every((_, b) => a[b] != null && a[b] !== '');
    case 'match': return q.L.every((_, i) => a[i] != null);
    case 'group': return q.items.every((_, i) => a[i] != null);
  }
  return false;
}
function started(q, a) {
  if (a == null) return false;
  if (Array.isArray(a)) return a.some(x => x != null && x !== '');
  return true;
}
function isRight(q, a) {
  if (!answered(q, a)) return false;
  switch (q.t) {
    case 'mc': return a === q.a;
    case 'multi': return a.length === q.a.length && q.a.every(x => a.includes(x));
    case 'order': return a.map(i => q.items[i]).join('\u0001') === q.a.join('\u0001');
    case 'fill': return blanks(q).every((p, b) => p.some(acc => norm(acc, q.cs) === norm(a[b], q.cs)));
    case 'select': return blanks(q).every((p, b) => p.a.includes(+a[b]));
    case 'match': case 'group': return q.a.every((x, i) => a[i] === x);
  }
  return false;
}
function blankOk(q, p, v) {
  if (v == null || v === '') return false;
  return q.t === 'fill' ? p.some(acc => norm(acc, q.cs) === norm(v, q.cs)) : p.a.includes(+v);
}

/* ---------- đáp án dạng chữ ---------- */
const ordSep = q => q.layout === 'letters' ? '' : q.layout === 'col' ? '\n' : ' ';
function correctText(q) {
  switch (q.t) {
    case 'mc': return optText(q.opts[q.a]);
    case 'multi': return q.a.map(i => optText(q.opts[i])).join(', ');
    case 'order': return q.a.join(ordSep(q));
    case 'fill': case 'select': return q.parts.map(p => typeof p === 'string' ? p : q.t === 'fill' ? p[0] : p.o[p.a[0]]).join('');
    case 'match': return q.L.map((l, i) => l + ' – ' + q.R[q.a[i]]).join('\n');
    case 'group': return q.groups.map((g, gi) => g + ': ' + q.items.filter((_, i) => q.a[i] === gi).join(', ')).join('\n');
  }
}

/* ---------- toast / modal / giọng đọc ---------- */
function toast(msg) {
  const t = document.getElementById('toast');
  t.textContent = msg; t.classList.remove('hidden');
  clearTimeout(toast.h); toast.h = setTimeout(() => t.classList.add('hidden'), 2600);
}
function modal(html) {
  const m = document.getElementById('modal');
  m.innerHTML = `<div class="mbox">${html}</div>`; m.classList.remove('hidden');
}
function closeModal() { document.getElementById('modal').classList.add('hidden'); }
function speak(text) {
  if (!('speechSynthesis' in window)) return toast('Trình duyệt không hỗ trợ đọc.');
  const u = new SpeechSynthesisUtterance(text);
  u.lang = 'vi-VN'; u.rate = 0.8;
  const v = speechSynthesis.getVoices().find(v => /^vi/i.test(v.lang));
  if (v) u.voice = v; else toast('Máy chưa có giọng đọc tiếng Việt – có thể đọc chưa chuẩn.');
  speechSynthesis.cancel(); speechSynthesis.speak(u);
}

/* ---------- router ---------- */
let timer = null, S = null;
function go(h) { location.hash = h; }
function route() {
  clearInterval(timer); timer = null; S = null; closeModal();
  if (window.speechSynthesis) speechSynthesis.cancel();
  const h = location.hash.replace(/^#\/?/, '').split('/');
  if (h[0] === 't' && topicOf(h[1])) viewTopic(h[1]);
  else if (h[0] === 'x' && EX[h[1]]) viewExam(h[1]);
  else if (h[0] === 'r' && EX[h[1]]) viewResult(h[1]);
  else viewHome();
  window.scrollTo(0, 0);
}
window.addEventListener('hashchange', route);

/* ---------- trang chủ ---------- */
function topicStats(t) {
  const bests = t.exams.map(id => load('best:' + id)).filter(Boolean);
  return { done: bests.length, avg: bests.length ? Math.round(bests.reduce((s, b) => s + b.score, 0) / bests.length) : null };
}
function viewHome() {
  const card = t => {
    return `<a class="tcard t-${t.id} ${t.main ? 'main' : ''}" href="#/t/${t.id}">
      <div class="ticon">${t.icon}</div>
      <div class="tbody"><div class="tsub">${esc(t.sub)}</div><h2>${esc(t.name)}</h2></div><div class="tgo">➜</div></a>`;
  };
  app.innerHTML = `<div class="page">
    <header class="hero"><span class="deco d1">🏮</span><span class="deco d2">📜</span><span class="deco d3">🎋</span><span class="deco d4">✨</span><div class="hero-in"><div class="logo">🏆</div><div>
      <h1>Luyện thi Trạng Nguyên Tiếng Việt</h1><div class="hello">Bộ đề thử thách – chinh phục danh hiệu Trạng Nguyên! 🏮</div></div></div></header>
    <section><h3 class="sec">⭐ Kì thi chính</h3>${card(TOP.find(t => t.main))}</section>
    <section><h3 class="sec">📚 Luyện đề theo chuyên đề</h3><div class="tgrid">${TOP.filter(t => !t.main).map(card).join('')}</div></section>
    <section class="howto"><h3 class="sec">📝 Cách làm bài</h3><ol>
      <li>Chọn chủ đề → chọn đề (Đề 1–4: Khó, Đề 5: Trung bình).</li>
      <li>Mỗi đề 30 câu, 30 phút, mỗi câu đúng 10 điểm (tối đa 300 điểm).</li>
      <li>Bấm các số ở bảng câu hỏi để chuyển câu. Bài làm được lưu tự động, thoát ra vẫn làm tiếp được.</li>
      <li>Bấm <b>Nộp bài</b> để xem điểm, đáp án đúng và lời giải từng câu.</li></ol></section>
  </div>`;
}

/* ---------- danh sách đề ---------- */
function viewTopic(tid) {
  const t = topicOf(tid);
  const rows = t.exams.map(id => {
    const E = EX[id], best = load('best:' + id), run = load('run:' + id);
    const doing = run && !run.done && run.ans.some((a, i) => started(E.qs[i], a));
    return `<div class="ecard ${LVCLS[E.lv]}">
      <div class="eno">Đề ${E.no}</div>
      <div class="elv">${E.level}</div>
      <div class="ebest">${best ? `<b>${best.score}</b>/300 điểm<br><small>${best.correct}/30 câu đúng</small>` : '<small>Chưa làm</small>'}</div>
      <div class="ebtn"><a class="btn primary" href="#/x/${id}">${doing ? 'Làm tiếp' : best ? 'Làm lại' : 'Làm bài'}</a>
      ${run && run.done ? `<a class="btn ghost" href="#/r/${id}">Xem lời giải</a>` : ''}</div></div>`;
  }).join('');
  app.innerHTML = `<div class="page">
    <div class="crumb"><a href="#/">← Trang chủ</a></div>
    <header class="thead t-${t.id}"><div class="ticon big">${t.icon}</div><div><div class="tsub">${esc(t.sub)}</div><h1>${esc(t.name)}</h1></div></header>
    <div class="legend"><span class="hard">Khó</span><span class="mid">Trung bình</span></div>
    <div class="egrid">${rows}</div></div>`;
}

/* ---------- làm bài ---------- */
function viewExam(id) {
  const E = EX[id];
  let run = load('run:' + id);
  if (!run || run.done) run = { ans: E.qs.map(() => null), idx: 0, el: 0 };
  save('run:' + id, run);
  S = { id, E, run, sel: null };
  app.innerHTML = `<div class="exam">
    <header class="bar"><a class="back" href="#/t/${E.topic}" title="Thoát">←</a>
      <div class="ttl">${esc(E.title)}<small class="${LVCLS[E.lv]}">${E.level}</small></div>
      <div class="timer" id="timer">--:--</div>
      <button class="btn submit" data-act="submit">Nộp bài</button></header>
    <div class="ewrap"><main id="qbox" class="qbox"></main><aside class="nav"><div class="navh">Câu hỏi</div><div id="nav" class="navg"></div>
      <div class="navl"><span class="d"></span>Đã làm <span class="p"></span>Đang làm <span class="n"></span>Chưa làm</div>
      <button class="btn submit wide" data-act="submit">Nộp bài</button></aside></div></div>`;
  renderQ(); renderNav(); tick();
  timer = setInterval(() => { S.run.el++; tick(); if (S.run.el % 5 === 0) persist(); }, 1000);
}
function persist() { if (S) save('run:' + S.id, S.run); }
function tick() {
  const left = S.E.minutes * 60 - S.run.el;
  const el = document.getElementById('timer');
  if (left <= 0) { el.textContent = '00:00'; submit(true); return; }
  el.textContent = String(Math.floor(left / 60)).padStart(2, '0') + ':' + String(left % 60).padStart(2, '0');
  el.classList.toggle('warn', left <= 300);
}
function renderNav() {
  document.getElementById('nav').innerHTML = S.E.qs.map((q, i) => {
    const a = S.run.ans[i];
    const c = answered(q, a) ? 'd' : started(q, a) ? 'p' : '';
    return `<button class="nb ${c} ${i === S.run.idx ? 'cur' : ''}" data-act="goto" data-i="${i}">${i + 1}</button>`;
  }).join('');
}
function renderQ() {
  const i = S.run.idx, q = S.E.qs[i], n = S.E.qs.length;
  document.getElementById('qbox').innerHTML = `
    <div class="qhead"><span class="qno">Câu ${i + 1}<small>/${n}</small></span><span class="qtype">${TYPE[q.t]}</span></div>
    ${qBody(q, S.run.ans[i], false)}
    <div class="qfoot"><button class="btn ghost" data-act="prev" ${i === 0 ? 'disabled' : ''}>← Câu trước</button>
      ${i < n - 1 ? '<button class="btn primary" data-act="next">Câu tiếp →</button>' : '<button class="btn submit" data-act="submit">Nộp bài</button>'}</div>`;
}
function setAns(v, rerender = true) {
  S.run.ans[S.run.idx] = v; persist();
  if (rerender) renderQ();
  renderNav();
}

/* ---------- vẽ câu hỏi (rev = xem lời giải) ---------- */
function qBody(q, a, rev) {
  let h = '';
  if (q.passage) h += `<div class="passage">${fmt(q.passage)}</div>`;
  h += `<div class="qtext">${fmt(q.q)}</div>`;
  if (q.pic) h += `<div class="pic">${q.pic}</div>`;
  if (q.say) h += `<button class="btn say" data-act="say" data-text="${esc(q.say)}">🔊 Nghe câu</button>`;
  return h + W[q.t](q, a, rev);
}
const W = {
  mc(q, a, rev) {
    return `<div class="opts ${q.pics ? 'pics' : ''}">` + q.opts.map((o, i) => {
      let c = a === i ? 'on' : '';
      if (rev) c = i === q.a ? 'ok' : a === i ? 'bad' : '';
      return `<button class="opt ${c}" ${rev ? 'disabled' : `data-act="mc" data-i="${i}"`}><b>${ABC[i]}</b><span>${optHTML(o, rev)}</span></button>`;
    }).join('') + '</div>';
  },
  multi(q, a, rev) {
    a = a || [];
    return `<div class="hint">(Có thể chọn nhiều đáp án)</div><div class="opts ${q.pics ? 'pics' : ''}">` + q.opts.map((o, i) => {
      let c = a.includes(i) ? 'on' : '';
      if (rev) c = q.a.includes(i) ? (a.includes(i) ? 'ok' : 'miss') : a.includes(i) ? 'bad' : '';
      return `<button class="opt chk ${c}" ${rev ? 'disabled' : `data-act="multi" data-i="${i}"`}><b>${a.includes(i) ? '✓' : ABC[i]}</b><span>${optHTML(o, rev)}</span></button>`;
    }).join('') + '</div>';
  },
  order(q, a, rev) {
    a = a || [];
    if (rev) {
      const ok = isRight(q, a);
      return `<div class="rv"><div class="rvl">Bài làm:</div><div class="ord ${q.layout} ro"><div class="slots ${ok ? 'ok' : 'bad'}">${a.length ? a.map(i => `<span class="chip">${esc(q.items[i])}</span>`).join('') : '<i>(chưa làm)</i>'}</div></div></div>`;
    }
    const used = new Set(a);
    return `<div class="ord ${q.layout}">
      <div class="slots">${a.length ? a.map((i, k) => `<button class="chip in" data-act="ordrm" data-k="${k}">${esc(q.items[i])}</button>`).join('') : '<i class="ph">Bấm lần lượt vào các ô bên dưới để sắp xếp</i>'}</div>
      <div class="tray">${q.items.map((t, i) => used.has(i) ? `<span class="chip ghost">${esc(t)}</span>` : `<button class="chip" data-act="ordadd" data-i="${i}">${esc(t)}</button>`).join('')}</div>
      ${a.length ? '<button class="link" data-act="ordclr">↺ Xếp lại từ đầu</button>' : ''}</div>`;
  },
  fill(q, a, rev) { return W._parts(q, a, rev); },
  select(q, a, rev) { return W._parts(q, a, rev); },
  _parts(q, a, rev) {
    a = a || [];
    let b = 0;
    return '<div class="sent">' + q.parts.map((p, pi) => {
      if (typeof p === 'string') return fmt(p);
      const k = b++, v = a[k];
      const nx = q.parts[pi + 1], g = typeof nx === 'string' && /^[^\s.,!?:;…]/.test(nx) ? ' glue' : '';
      if (rev) {
        const ok = blankOk(q, p, v);
        const txt = v == null || v === '' ? '…' : q.t === 'fill' ? v : p.o[v];
        const right = q.t === 'fill' ? p[0] : p.o[p.a[0]];
        return `<span class="bl${g} ${ok ? 'ok' : 'bad'}">${esc(txt)}</span>${ok ? '' : `<span class="fix">${esc(right)}</span>`}`;
      }
      if (q.t === 'fill') return `<input class="inp${g}" data-b="${k}" value="${esc(v || '')}" autocomplete="off" autocapitalize="off" spellcheck="false" size="${Math.max(4, (p[0] || '').length + 2)}">`;
      return `<select class="sel${g}" data-b="${k}"><option value="">…</option>${p.o.map((o, j) => `<option value="${j}" ${String(v) === String(j) ? 'selected' : ''}>${esc(o)}</option>`).join('')}</select>`;
    }).join('') + '</div>';
  },
  match(q, a, rev) {
    a = a || q.L.map(() => null);
    if (rev) return '<div class="rv"><div class="rvl">Bài làm:</div>' + q.L.map((l, i) => {
      const ok = a[i] === q.a[i];
      return `<div class="mrow ${ok ? 'ok' : 'bad'}">${ok ? '✓' : '✗'} ${esc(l)} → ${a[i] == null ? '…' : esc(q.R[a[i]])}</div>`;
    }).join('') + '</div>';
    const owner = r => a.findIndex(x => x === r);
    return `<div class="hint">Bấm một ô bên trái rồi bấm ô bên phải để nối. Bấm lại ô bên trái để bỏ nối.</div><div class="match">
      <div class="mcol">${q.L.map((l, i) => `<button class="mi ${S.sel === i ? 'sel' : ''} ${a[i] != null ? 'c' + i : ''}" data-act="ml" data-i="${i}">${a[i] != null ? `<em>${i + 1}</em>` : ''}${esc(l)}</button>`).join('')}</div>
      <div class="mcol">${q.R.map((r, j) => { const o = owner(j); return `<button class="mi ${o >= 0 ? 'c' + o : ''}" data-act="mr" data-i="${j}">${o >= 0 ? `<em>${o + 1}</em>` : ''}${esc(r)}</button>`; }).join('')}</div></div>`;
  },
  group(q, a, rev) {
    a = a || q.items.map(() => null);
    const box = gi => q.items.map((t, i) => a[i] === gi ? (rev
      ? `<span class="chip ${q.a[i] === gi ? 'ok' : 'bad'}">${esc(t)}</span>`
      : `<button class="chip in" data-act="gout" data-i="${i}">${esc(t)}</button>`) : '').join('');
    const pool = q.items.map((t, i) => a[i] == null ? (rev ? `<span class="chip bad">${esc(t)}</span>`
      : `<button class="chip ${S.sel === i ? 'sel' : ''}" data-act="gsel" data-i="${i}">${esc(t)}</button>`) : '').join('');
    return `${rev ? '<div class="rvl">Bài làm:</div>' : '<div class="hint">Bấm chọn một ô, rồi bấm vào nhóm muốn xếp vào. Bấm ô trong nhóm để lấy ra.</div>'}
      ${pool ? `<div class="gpool">${pool}</div>` : ''}
      <div class="groups g${q.groups.length}">${q.groups.map((g, gi) => `<div class="gbox" ${rev ? '' : `data-act="gput" data-g="${gi}"`}><div class="gname">${esc(g)}</div><div class="gitems">${box(gi)}</div></div>`).join('')}</div>`;
  },
};

/* ---------- sự kiện ---------- */
app.addEventListener('click', e => {
  const el = e.target.closest('[data-act]');
  if (!el) return;
  const act = el.dataset.act, i = +el.dataset.i;
  if (act === 'say') return speak(el.dataset.text);
  if (act === 'filter') { document.querySelector('.rlist').classList.toggle('onlybad', el.checked); return; }
  if (!S) return;
  const q = S.E.qs[S.run.idx];
  let a = S.run.ans[S.run.idx];
  switch (act) {
    case 'goto': S.run.idx = i; S.sel = null; persist(); renderQ(); renderNav(); window.scrollTo({ top: 0, behavior: 'smooth' }); break;
    case 'prev': if (S.run.idx > 0) { S.run.idx--; S.sel = null; persist(); renderQ(); renderNav(); } break;
    case 'next': if (S.run.idx < S.E.qs.length - 1) { S.run.idx++; S.sel = null; persist(); renderQ(); renderNav(); } break;
    case 'submit': askSubmit(); break;
    case 'mc': setAns(i); break;
    case 'multi': a = (a || []).slice(); a.includes(i) ? a.splice(a.indexOf(i), 1) : a.push(i); setAns(a); break;
    case 'ordadd': setAns((a || []).concat([i])); break;
    case 'ordrm': a = a.slice(); a.splice(+el.dataset.k, 1); setAns(a); break;
    case 'ordclr': setAns([]); break;
    case 'ml':
      a = (a || q.L.map(() => null)).slice();
      if (a[i] != null) { a[i] = null; S.sel = i; setAns(a); }
      else { S.sel = S.sel === i ? null : i; renderQ(); }
      break;
    case 'mr':
      if (S.sel == null) { toast('Hãy bấm chọn một ô ở cột bên trái trước.'); break; }
      a = (a || q.L.map(() => null)).map(x => x === i ? null : x);
      a[S.sel] = i; S.sel = null; setAns(a); break;
    case 'gsel': S.sel = S.sel === i ? null : i; renderQ(); break;
    case 'gput':
      if (S.sel == null) { toast('Hãy bấm chọn một ô trước rồi bấm vào nhóm.'); break; }
      a = (a || q.items.map(() => null)).slice(); a[S.sel] = +el.dataset.g;
      S.sel = a.findIndex(x => x == null); if (S.sel < 0) S.sel = null; setAns(a); break;
    case 'gout': e.stopPropagation(); a = a.slice(); a[i] = null; S.sel = i; setAns(a); break;
  }
});
app.addEventListener('input', e => {
  if (!S || !e.target.matches('.inp')) return;
  const a = (S.run.ans[S.run.idx] || []).slice(); a[+e.target.dataset.b] = e.target.value; setAns(a, false);
});
app.addEventListener('change', e => {
  if (!S || !e.target.matches('.sel')) return;
  const a = (S.run.ans[S.run.idx] || []).slice(); a[+e.target.dataset.b] = e.target.value === '' ? null : +e.target.value; setAns(a, false);
});
document.getElementById('modal').addEventListener('click', e => {
  const el = e.target.closest('[data-m]');
  if (!el) { if (e.target.id === 'modal') closeModal(); return; }
  if (el.dataset.m === 'yes') submit(false); else closeModal();
});
document.addEventListener('keydown', e => {
  if (!S || e.target.matches('input,select') || document.querySelector('#modal:not(.hidden)')) return;
  if (e.key === 'ArrowRight') app.querySelector('[data-act=next]')?.click();
  if (e.key === 'ArrowLeft') app.querySelector('[data-act=prev]')?.click();
});

/* ---------- nộp bài ---------- */
function askSubmit() {
  const left = S.E.qs.filter((q, i) => !answered(q, S.run.ans[i])).length;
  modal(`<h3>Nộp bài?</h3><p>${left ? `Em còn <b>${left}</b> câu chưa làm xong.` : 'Em đã làm hết các câu.'} Sau khi nộp sẽ không sửa được nữa.</p>
    <div class="mbtn"><button class="btn ghost" data-m="no">Làm tiếp</button><button class="btn submit" data-m="yes">Nộp bài</button></div>`);
}
function submit(auto) {
  if (!S) return;
  clearInterval(timer); timer = null;
  const { E, run, id } = S;
  const marks = E.qs.map((q, i) => isRight(q, run.ans[i]));
  const correct = marks.filter(Boolean).length;
  run.done = true; run.res = { correct, score: correct * PTS, time: run.el, at: Date.now() };
  save('run:' + id, run);
  const best = load('best:' + id);
  if (!best || run.res.score > best.score) save('best:' + id, { score: run.res.score, correct, time: run.el });
  if (auto) toast('Hết giờ! Bài đã được nộp tự động.');
  S = null; go('#/r/' + id);
}

/* ---------- kết quả + lời giải ---------- */
function viewResult(id) {
  const E = EX[id], run = load('run:' + id);
  if (!run || !run.done) return go('#/x/' + id);
  const marks = E.qs.map((q, i) => isRight(q, run.ans[i]));
  const blank = E.qs.filter((q, i) => !started(q, run.ans[i])).length;
  const correct = marks.filter(Boolean).length, wrong = E.qs.length - correct - blank;
  const best = load('best:' + id);
  const pct = correct / E.qs.length;
  const msg = pct >= .9 ? 'Xuất sắc! Em xứng danh Trạng Nguyên! 🏆' : pct >= .7 ? 'Giỏi lắm! Cố thêm chút nữa nhé! 🌟' : pct >= .5 ? 'Khá rồi! Xem lời giải để tiến bộ hơn nhé! 💪' : 'Đừng nản! Xem kĩ lời giải rồi làm lại nhé! 📖';
  const mm = s => Math.floor(s / 60) + ' phút ' + (s % 60) + ' giây';
  const list = E.qs.map((q, i) => {
    const ok = marks[i], st = started(q, run.ans[i]);
    return `<div class="rcard ${ok ? 'ok' : 'bad'}" id="q${i}">
      <div class="qhead"><span class="qno">Câu ${i + 1}</span><span class="qtype">${TYPE[q.t]}</span><span class="badge ${ok ? 'ok' : 'bad'}">${ok ? '✓ Đúng' : st ? '✗ Sai' : '– Chưa làm'}</span></div>
      ${qBody(q, run.ans[i], true)}
      ${q.t === 'mc' || q.t === 'multi' ? '' : `<div class="answer"><div class="rvl">Đáp án đúng:</div>${fmt(correctText(q))}</div>`}
      ${q.say ? `<div class="answer"><div class="rvl">Câu được đọc:</div>${fmt(q.say)}</div>` : ''}
      <div class="sol"><div class="soll">💡 Lời giải</div>${fmt(q.ex)}</div></div>`;
  }).join('');
  app.innerHTML = `<div class="page">
    <div class="crumb"><a href="#/t/${E.topic}">← ${esc(topicOf(E.topic).name)}</a></div>
    <div class="rsum">
      <div class="ring" style="--p:${pct * 360}deg"><div><b>${correct * PTS}</b><small>/ ${E.qs.length * PTS} điểm</small></div></div>
      <div class="rinfo"><h1>${esc(E.title)} <small class="${LVCLS[E.lv]}">${E.level}</small></h1><p class="msg">${msg}</p>
        <div class="stats"><span class="s ok">✓ Đúng: <b>${correct}</b></span><span class="s bad">✗ Sai: <b>${wrong}</b></span><span class="s none">– Chưa làm: <b>${blank}</b></span><span class="s">⏱ ${mm(run.res.time)}</span>${best ? `<span class="s">🏅 Cao nhất: <b>${best.score}</b></span>` : ''}</div>
        <div class="rbtn"><a class="btn primary" href="#/x/${id}">↺ Làm lại đề này</a><a class="btn ghost" href="#/t/${E.topic}">Chọn đề khác</a></div></div></div>
    <div class="rnav">${marks.map((m, i) => `<a class="nb ${m ? 'okb' : started(E.qs[i], run.ans[i]) ? 'badb' : 'noneb'}" href="javascript:void(document.getElementById('q${i}').scrollIntoView({behavior:'smooth'}))">${i + 1}</a>`).join('')}</div>
    <label class="filter"><input type="checkbox" data-act="filter"> Chỉ xem câu sai / chưa làm</label>
    <div class="rlist">${list}</div></div>`;
}

route();
