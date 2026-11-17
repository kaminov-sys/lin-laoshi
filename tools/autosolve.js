// Test helper: paste into the page console. window.linSolve(n, wrongRate) answers n exercises.
window.linSolve = async function (n = 1, wrongRate = 0) {
  const sl = ms => new Promise(r => setTimeout(r, ms)), log = [];
  for (let k = 0; k < n; k++) {
    await sl(250);
    const c = window.__linCur; const body = document.querySelector('.ex-body');
    if (!c || !body || !body.isConnected) { log.push('no-exercise'); break; }
    const wrong = Math.random() < wrongRate;
    const w = c.word;
    const opts = [...body.querySelectorAll('.opts:not(.locked) .opt')];
    if (c.type === 'mc_custom') { const i = c.options.findIndex(o => wrong ? !o.ok : o.ok); opts[i].click(); }
    else if (opts.length && c.type !== 'match') {
      const norm = s => (s || '').replace(/^\d/, '').trim();
      const want = [w.english, w.hanzi, w.pinyin, w.ex_english];
      let i = opts.findIndex(o => want.includes(norm(o.textContent)));
      if (i < 0) { log.push('nomatch:' + c.type + ':' + w.hanzi); i = 0; }
      if (wrong) i = (i + 1) % opts.length;
      opts[i].click();
    } else if (c.type === 'build') {
      const target = w.ex_seg.split(' ').filter(t => /[一-鿿]/.test(t));
      const bank = [...body.querySelectorAll('.tiles:not(.slotline) .tile')];
      for (const t of target) { const b = bank.find(x => x.textContent === t && !x.classList.contains('used')); b.click(); await sl(30); }
      body.querySelector('.btn.red').click();
    } else if (c.type === 'type_pinyin') {
      const inp = body.querySelector('input'); inp.value = wrong ? 'xxx' : w.pinyin; body.querySelector('.btn.red').click();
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
