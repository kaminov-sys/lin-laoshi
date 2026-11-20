// Test helper: paste into the page console. window.linSolve(n, wrongRate) answers n exercises.
window.linSolve = async function (n = 1, wrongRate = 0) {
  const sl = ms => new Promise(r => setTimeout(r, ms)), log = [];
  for (let k = 0; k < n; k++) {
    await sl(250);
    const c = window.__linCur; const body = document.querySelector('.ex-body');
    if (!c || !body || !body.isConnected || c.done) { log.push('no-exercise'); break; }
    const wrong = Math.random() < wrongRate, w = c.word;
    const opts = [...body.querySelectorAll('.opts:not(.locked) .opt')];
    const items = c.type === 'mc_custom' ? c.options : c._items;
    if (items && opts.length) { const i = items.findIndex(o => wrong ? !o.ok : o.ok); opts[i].click(); }
    else if (c.type === 'build') {
      const toks = (w.ex_tokens || w.ex_seg.split(' ')).filter(t => /[\p{L}\d]/u.test(t));
      const bank = [...body.querySelectorAll('.tiles:not(.slotline) .tile')];
      for (const t of toks) { const b = bank.find(x => x.textContent === t && !x.classList.contains('used')); b.click(); await sl(30); }
      body.querySelector('.btn.red').click();
    } else if (c.type === 'type_pinyin') {
      const inp = body.querySelector('input'); inp.value = wrong ? 'xxx' : (/[一-鿿]/.test(w.hanzi) ? w.pinyin : w.hanzi); body.querySelector('.btn.red').click();
    } else if (c.type === 'match') {
      const L = [...body.querySelectorAll('.match .opt.zh')], R = [...body.querySelectorAll('.match .opt:not(.zh)')];
      for (const ww of c.words) { L.find(x => x.textContent === ww.hanzi).click(); await sl(30); R.find(x => x.textContent === ww.english).click(); await sl(60); }
    } else { log.push('unknown:' + c.type); break; }
    log.push(c.type + (wrong ? '✗' : '✓'));
    await sl(200);
    const cont = document.querySelector('.ex-foot .btn'); if (cont) cont.click();
  }
  return log.join(' ');
};
'ok';
