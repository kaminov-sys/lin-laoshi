// The daily session: review -> discovery -> recognition -> pronunciation -> application -> exam -> mistakes.
import { S, h, $, api, W, teacher, avatar, sfx, play, playBtn, wordSentence, confetti, celebrateUnlocks, reloadWords, modal, toast, sleep, shuffle, pick, stopAudio, L, wTokens, tz } from './lib.js';
import { runExercises, mixFor, build, adaptiveType, speakWidget } from './exercises.js';

const STAGES = [['review', '🔁', 'Review'], ['discovery', '🌱', 'Discover'], ['recognition', '👂', 'Recognise'], ['pronunciation', '🎙️', 'Speak'], ['application', '🧩', 'Apply'], ['exam', '📝', 'Exam'], ['mistakes', '🩹', 'Fix']];

export function dailyView(el) {
  let widget = null, alive = true;
  const words = () => S.day.new.map(W);
  const head = (kicker, title, sub) => h('div', { class: 'page-head' }, h('div', {}, h('div', { class: 'kicker' }, kicker), h('h1', {}, title), sub ? h('p', {}, sub) : null));
  const stepper = () => h('div', { class: 'stepper' }, STAGES.filter(([k]) => !(k === 'review' && !S.day.review.length) && !(k === 'mistakes' && S.day.flags.mistakes && !S.day.mistakes.length)).map(([k, ico, t]) =>
    h('div', { class: 'step' + (S.day.flags[k] ? ' done' : S.day.stage === k ? ' now' : '') }, h('div', { class: 'dotc' }, S.day.flags[k] ? '✓' : ico), t)));
  async function complete(stage, data) {
    const r = await api.post('/api/day/stage', { stage, data }); if (r.day) S.day = r.day; await reloadWords(); celebrateUnlocks(r.unlocked); return r;
  }
  const set = (...nodes) => { if (alive) { el.replaceChildren(...nodes); $('#view').scrollTop = 0; } };

  function intro() {
    const d = S.day;
    if (d.completed) return doneScreen(false);
    const started = Object.entries(d.flags).some(([k, v]) => v && k !== 'review') && d.new.length > 0 || !!(d.flags.review && d.review.length);
    set(head(`${tz('每日一课', 'Lección del día')} · ${new Date().toLocaleDateString(undefined, { weekday: 'long', month: 'long', day: 'numeric' })}`, started ? 'Let’s pick up where you stopped.' : 'Today’s lesson',
      d.new.length ? `${d.new.length} new words${d.review.length ? `, after a review of ${d.review.length} earlier one${d.review.length === 1 ? '' : 's'}` : ''}. About ${10 + d.review.length}–${15 + d.review.length * 2} minutes.` : 'You have learned every word in the current curriculum — today is a pure review day.'),
      h('div', { class: 'card' }, stepper(),
        h('div', { class: 'row', style: { justifyContent: 'center', gap: '14px', margin: '10px 0 22px' } }, d.new.map((hz, i) => h('div', { class: 'card flat center', style: { width: '130px', padding: '16px 8px' } },
          h('div', { style: { fontSize: '30px' } }, d.flags.discovery ? W(hz).emoji : '❔'), h('div', { class: 'zh', style: { fontSize: '30px' } }, d.flags.discovery ? hz : '？'), h('div', { class: 'small muted' }, d.flags.discovery ? W(hz).english : `new word ${i + 1}`)))),
        h('div', { class: 'center' }, h('button', { class: 'btn red lg', onclick: () => { sfx('click'); runStage(); } }, started ? 'Continue the lesson' : tz('开始 · Start', '¡Vamos! · Start')))),
      d.skipped ? h('div', { class: 'notice mt' }, 'Today was marked as skipped — but you can still finish the lesson and save the day.') : null);
    teacher.say(started ? tz('我们继续。Let’s continue — you were doing fine.', '{¡Seguimos!} Back into the ring — you were doing fine.') : (S.stats.yesterday_missed ? 'greet_streak_lost' : `{${L.hi(S.settings.name)}} Ready? ${d.new.length || 'No'} new words today. I’ll go easy on you. …No, I won’t.`), { mood: 'happy' });
  }

  async function runStage() {
    if (!alive) return; widget && widget.cleanup && widget.cleanup(); widget = null;
    const st = S.day.stage;
    if (st === 'done' || S.day.completed) return doneScreen(true);
    return ({ review, discovery, recognition, pronunciation, application, exam, mistakes })[st]();
  }

  // ---------------- review (spaced repetition)
  async function review() {
    await reloadWords();
    const todo = S.day.review.map(W).filter(w => w && w.card && w.card.last_review !== S.stats.today);
    if (todo.length) {
      teacher.say('stage_review', { mood: 'thinking' });
      const list = []; for (const w of shuffle(todo)) { list.push(build(adaptiveType(w), w)); if (w.card.leech) list.push(build(pick(['mc_audio', 'mc_pinyin', 'fill']), w)); }
      const box = h('div'); set(box);
      const res = await runExercises(box, list, { context: 'review', stage: 'Review · spaced repetition' }); if (!alive) return;
      const pct = res.total ? Math.round(100 * res.correct / res.total) : 100;
      teacher.say(pct >= 85 ? 'review_good' : `${pct}% on the review. The words you missed will be back tomorrow. I never forget.`, { mood: pct >= 85 ? 'proud' : 'smirk' });
    }
    await complete('review', {}); runStage();
  }

  // ---------------- stage 1: discovery
  async function discovery() {
    teacher.say('stage_discovery', { mood: 'happy' });
    let i = 0;
    const card = async () => {
      if (!alive) return; const ws = words(); if (i >= ws.length) return recap();
      const w = ws[i]; let listened = false;
      const next = h('button', { class: 'btn red lg', disabled: true, onclick: () => { i++; card(); } }, i === ws.length - 1 ? 'I’ve got them' : 'Next word →');
      const listen = async (slow, btn) => { await play(w.hanzi, { slow, btn }); listened = true; next.disabled = false; };
      const b1 = h('button', { class: 'icon-btn', title: 'Listen', onclick: e => listen(false, e.currentTarget) }, '🔊'), b2 = h('button', { class: 'icon-btn', title: 'Slow', onclick: e => listen(true, e.currentTarget) }, '🐢');
      const sayBox = h('div');
      set(h('div', { class: 'ex-wrap' },
        h('div', { class: 'ex-top' }, h('div', { class: 'stage' }, `Discovery · new word ${i + 1} of ${ws.length}`), h('div', { class: 'bar' }, h('i', { style: { width: (100 * i / ws.length) + '%' } }))),
        h('div', { class: 'card ex-body' },
          h('div', { class: 'bigword' }, h('div', { class: 'illus' }, w.emoji), h('div', { class: 'hz', title: L.strokes ? 'Click to see the stroke order' : '', onclick: () => L.strokes && strokeModal(w.hanzi) }, w.hanzi), h('div', { class: 'py', html: L.pronHTML(w.pinyin) }), h('div', { class: 'en' }, w.english),
            h('div', { class: 'row', style: { justifyContent: 'center', margin: '14px 0 4px' } }, b1, b2, h('span', { class: 'chip indigo' }, L.level(w.hsk)), h('span', { class: 'chip' }, S.categories[w.category].emoji + ' ' + S.categories[w.category].title))),
          h('div', { class: 'col mt' },
            h('div', { class: 'tonebox' }, h('div', { style: { fontSize: '20px' } }, '🎵'), h('div', {}, h('b', {}, L.notesTitle), h('ul', { html: L.notes(w).map(n => `<li>${n}</li>`).join('') }))),
            wordSentence(w),
            h('div', { class: 'row' }, h('button', { class: 'btn ghost sm', onclick: e => { e.currentTarget.remove(); const sw = speakWidget(w.hanzi, w.pinyin, { english: w.english }); widget = sw; sayBox.append(h('div', { class: 'card flat mt' }, sw)); } }, '🎙️ Repeat after me'),
              h('span', { class: 'grow' }), h('button', { class: 'btn ghost sm', onclick: () => knownCheck(w) }, 'I already know this word'))), sayBox),
        h('div', { class: 'row mt-lg', style: { justifyContent: 'space-between' } }, i > 0 ? h('button', { class: 'btn ghost', onclick: () => { i--; card(); } }, '← Back') : h('span'), next)));
      avatar.set('happy', 2500);
      teacher.say('new_word', { speak: false }); await sleep(350); if (!alive || words()[i] !== w) return;
      await listen(true, b2); await sleep(250); if (alive && words()[i] === w) await listen(false, b1);
    };
    const knownCheck = async w => {
      stopAudio(); teacher.say('known_check', { mood: 'smirk', speak: false });
      const box = h('div'); const m = modal(box, { wide: true, closable: false });
      const res = await runExercises(box, [build('mc_hanzi', w), build('type_pinyin', w)], { context: 'practice', requeue: false, stage: 'Prove it' });
      m.close();
      if (res.correct === 2) { const r = await api.post('/api/day/known', { hanzi: w.hanzi }); if (r.ok) { S.day = r.day; await reloadWords(); teacher.say('known_pass', { mood: 'surprised', speak: false }); toast('Word marked as known. Here is a replacement.'); } }
      else teacher.say('known_fail', { mood: 'smirk', speak: false });
      card();
    };
    const recap = () => {
      const ws = words();
      set(head('Discovery complete', 'Your four words for today', 'Tap each one more time. Then we find out what your memory is made of.'),
        h('div', { class: 'grid g4' }, ws.map(w => h('div', { class: 'card click wcard', onclick: () => play(w.hanzi) }, h('div', { class: 'em' }, w.emoji), h('div', { class: 'hz' }, w.hanzi), h('div', { class: 'py', html: L.pronHTML(w.pinyin) }), h('div', { class: 'en' }, w.english)))),
        h('div', { class: 'center mt-lg' }, h('button', { class: 'btn red lg', onclick: async e => { e.currentTarget.disabled = true; await complete('discovery', {}); runStage(); } }, 'Test me →')));
      teacher.say(tz('好！Four new words. Now let’s see how many survive the next five minutes.', '{¡Muy bien!} Four new words. Now let’s see how many survive the next five minutes.'), { mood: 'smirk' });
    };
    card();
  }

  // ---------------- stage 2: recognition
  async function recognition() {
    teacher.say('stage_recognition', { mood: 'smirk' });
    const box = h('div'); set(box);
    const res = await runExercises(box, mixFor(words(), ['mc_meaning', 'mc_audio', 'mc_hanzi']), { context: 'daily', stage: 'Stage 2 · Recognition' }); if (!alive) return;
    const r = await complete('recognition', { listening: Math.max(res.listening, words().length) }); if (!r.ok) toast(r.error || 'Stage incomplete'); runStage();
  }

  // ---------------- stage 3: pronunciation
  async function pronunciation() {
    teacher.say('stage_pronunciation', { mood: 'happy' });
    const ws = words(); let i = 0, skipped = 0;
    const one = () => {
      if (!alive) return; widget && widget.cleanup && widget.cleanup();
      if (i >= ws.length) return complete('pronunciation', { skipped }).then(runStage);
      const w = ws[i]; const next = h('button', { class: 'btn red lg', disabled: true, onclick: () => { i++; one(); } }, i === ws.length - 1 ? 'Finish speaking' : 'Next word →');
      const sw = speakWidget(w.hanzi, w.pinyin, { english: w.english, onResult: (r, n) => { if (r.error !== 'silent' && (r.text == null || r.verdict !== 'bad' || n >= 3)) next.disabled = false; } }); widget = sw;
      set(h('div', { class: 'ex-wrap' }, h('div', { class: 'ex-top' }, h('div', { class: 'stage' }, `Stage 3 · Pronunciation ${i + 1} of ${ws.length}`), h('div', { class: 'bar' }, h('i', { style: { width: (100 * i / ws.length) + '%' } }))),
        h('div', { class: 'card ex-body' }, sw),
        h('div', { class: 'row mt-lg', style: { justifyContent: 'space-between' } }, h('button', { class: 'btn ghost sm', onclick: () => { skipped++; i++; one(); } }, 'I can’t use a microphone right now'), next),
        h('div', { class: 'small muted mt center' }, 'Recognition runs locally on this computer (Whisper). The button unlocks after a successful attempt, or after three tries.')));
      play(w.hanzi, { slow: true });
    };
    one();
  }

  // ---------------- stage 4: application
  async function application() {
    teacher.say('stage_application', { mood: 'thinking' });
    const ws = words(), box = h('div'); set(box);
    const list = [{ type: 'match', words: ws, skill: 'meaning' }, ...mixFor(ws, ['fill', 'build']), ...shuffle(ws).slice(0, 2).map(w => build('type_pinyin', w)), ...shuffle(ws).slice(0, 2).map(w => build('translate', w))];
    await runExercises(box, list, { context: 'daily', stage: 'Stage 4 · Application' }); if (!alive) return;
    await complete('application', {}); runStage();
  }

  // ---------------- stage 5: final exam
  async function exam() {
    const ws = words(), d = S.day, missed = new Set(d.mistakes), retry = d.exam_attempts > 0;
    const start = async () => {
      let list;
      if (!retry) list = mixFor(ws, ['mc_hanzi', 'audio_meaning', 'x'], { perWord: (w, t) => t === 'x' ? pick(['fill', 'mc_pinyin', 'translate']) : t });
      else list = shuffle(ws.flatMap(w => missed.has(w.hanzi) ? [build('mc_meaning', w), build('mc_audio', w), build(pick(['fill', 'mc_pinyin']), w)] : [build(pick(['mc_hanzi', 'audio_meaning']), w)]));
      const box = h('div'); set(box);
      const res = await runExercises(box, list, { context: 'daily', stage: retry ? 'Final exam · retake' : 'Final exam', requeue: false, exam: true }); if (!alive) return;
      const score = Math.round(100 * res.correct / Math.max(1, res.total));
      const r = await complete('exam', { score, wrong: res.wrong });
      if (r.passed) {
        sfx('win'); confetti(80); avatar.hop(); teacher.say('exam_pass', { mood: 'joy' });
        set(h('div', { class: 'card celebrate' }, h('div', { class: 'big' }, tz('通过', '¡Aprobado!')), h('h1', {}, `Exam passed — ${score}%`), h('p', { class: 'muted' }, S.day.mistakes.length ? `One last thing: ${S.day.mistakes.length} word${S.day.mistakes.length === 1 ? '' : 's'} gave you trouble today. We fix that now.` : 'A clean run. No mistakes to review.'),
          h('button', { class: 'btn red lg mt', onclick: runStage }, S.day.stage === 'done' || S.day.completed ? 'Finish the day' : 'Review my mistakes →')));
      } else {
        teacher.say('exam_fail', { mood: 'frustrated' });
        set(h('div', { class: 'card celebrate' }, h('div', { class: 'big', style: { color: 'var(--ink-3)' } }, tz('再来', '¡Otra vez!')), h('h1', {}, `${score}% — you need ${d.pass_score}%`), h('p', { class: 'muted' }, 'The retake focuses on the words you missed: ', h('span', { class: 'zh', style: { fontSize: '20px' } }, res.wrong.join(' · '))),
          h('div', { class: 'grid g4 mt', style: { textAlign: 'left' } }, res.wrong.map(hz => W(hz)).map(w => h('div', { class: 'card flat wcard click', onclick: () => play(w.hanzi) }, h('div', { class: 'hz' }, w.hanzi), h('div', { class: 'py', html: L.pronHTML(w.pinyin) }), h('div', { class: 'en' }, w.english)))),
          h('button', { class: 'btn red lg mt-lg', onclick: runStage }, 'Retake the exam')));
      }
    };
    set(h('div', { class: 'card celebrate' }, h('div', { style: { fontSize: '54px' } }, '📝'), h('h1', {}, retry ? 'Exam retake' : 'Final exam'),
      h('p', { class: 'muted' }, `${retry ? 'Extra questions on the words you missed. ' : 'Twelve questions, every word, three formats. '}No hints, no second chances inside the exam. You need ${d.pass_score}%.`),
      h('button', { class: 'btn red lg mt', onclick: start }, retry ? 'Start the retake' : 'Start the exam')));
    teacher.say('stage_exam', { mood: 'stern' });
  }

  // ---------------- mistakes review
  async function mistakes() {
    const ws = S.day.mistakes.map(W).filter(Boolean);
    const go = async () => {
      const box = h('div'); set(box);
      await runExercises(box, mixFor(ws, ['mc_meaning', 'mc_audio', 'mc_hanzi']), { context: 'practice', stage: 'Mistake review' }); if (!alive) return;
      await complete('mistakes', {}); runStage();
    };
    set(head('Almost free', 'Let’s look at what went wrong', 'These words tripped you up today. Read them, hear them, then prove you have them.'),
      h('div', { class: 'col' }, ws.map(w => h('div', { class: 'card row' }, h('div', { style: { fontSize: '34px' } }, w.emoji), h('div', { style: { minWidth: '150px' } }, h('div', { class: 'zh', style: { fontSize: '34px', lineHeight: 1.1 } }, w.hanzi), h('div', { class: 'py', html: L.pronHTML(w.pinyin) }), h('div', { class: 'small muted' }, w.english)), playBtn(w.hanzi), h('div', { class: 'grow' }, wordSentence(w))))),
      h('div', { class: 'center mt-lg' }, h('button', { class: 'btn red lg', onclick: go }, 'I’m ready')));
    teacher.say('stage_mistakes', { mood: 'thinking' });
  }

  // ---------------- done
  async function doneScreen(fresh) {
    await reloadWords(); const d = S.day, s = S.stats, todayXp = s.week[s.week.length - 1].xp;
    if (fresh) { sfx('win'); confetti(220); avatar.hop(); teacher.say('day_complete', { mood: 'joy', ms: 6000 }); api.post('/api/window', { action: 'unlock' }).then(r => { S.window = r.window; document.dispatchEvent(new CustomEvent('lin:refresh')); }); }
    else teacher.say('greet_done', { mood: 'proud' });
    const other = (s.courses || []).find(c => c.lang !== S.lang && c.required && !c.completed && !c.skipped);
    set(h('div', { class: 'card celebrate' }, h('div', { class: 'big' }, tz('完成', '¡Olé!')), h('h1', {}, fresh ? 'Today’s objectives are complete.' : 'Today is already done.'),
      h('p', { class: 'muted' }, other ? `${other.name} is still due today — the rest of the app unlocks after that lesson too.` : 'Everything is unlocked. These words come back tomorrow for their first review.'),
      other ? h('div', { class: 'notice info mt', style: { display: 'flex', alignItems: 'center', gap: '14px', textAlign: 'left' } }, h('div', { class: 'grow' }, h('b', {}, `${other.teacher} is waiting.`), ` Your ${other.name} lesson: ${other.new} new words.`),
        h('button', { class: 'btn red', onclick: () => window.linSwitch(other.lang, 'daily') }, `Go to ${other.name} →`)) : null,
      h('div', { class: 'grid g4 mt' }, d.new.map(W).map(w => h('div', { class: 'card flat wcard click', onclick: () => play(w.hanzi) }, h('div', { class: 'em' }, w.emoji), h('div', { class: 'hz' }, w.hanzi), h('div', { class: 'py', html: L.pronHTML(w.pinyin) }), h('div', { class: 'en' }, w.english)))),
      h('div', { class: 'row mt-lg', style: { justifyContent: 'center', gap: '34px' } },
        h('div', { class: 'stat' }, h('div', { class: 'n' }, '🔥 ' + s.streak), h('div', { class: 'l' }, 'day streak')), h('div', { class: 'stat' }, h('div', { class: 'n' }, s.words), h('div', { class: 'l' }, 'words learned')),
        h('div', { class: 'stat' }, h('div', { class: 'n' }, '+' + todayXp), h('div', { class: 'l' }, 'XP today')), h('div', { class: 'stat' }, h('div', { class: 'n' }, d.exam_best + '%'), h('div', { class: 'l' }, 'exam score'))),
      h('div', { class: 'row mt-lg', style: { justifyContent: 'center' } }, h('button', { class: 'btn red lg', onclick: () => window.linGo('dashboard') }, 'Go to the dashboard'), h('button', { class: 'btn ghost lg', onclick: () => window.linGo('games') }, '🎮 Play a game'))));
  }

  intro();
  return () => { alive = false; widget && widget.cleanup && widget.cleanup(); };
}

export function strokeModal(text) {
  const chars = [...text].filter(c => c >= '一' && c <= '鿿'); const row = h('div', { class: 'row wrap', style: { justifyContent: 'center' } });
  modal(h('div', { class: 'col center' }, h('h2', {}, 'Stroke order'), row, h('div', { class: 'small muted' }, 'Click a character to replay.')), { wide: chars.length > 2 });
  chars.forEach((c, i) => { const box = h('div', { class: 'writer', style: { width: '200px', height: '200px', backgroundSize: '100% 100px, 100px 100%, 100% 100%, 100% 100%', backgroundPosition: '0 99px, 99px 0, 0 0, 0 0', cursor: 'pointer' } }); row.append(box);
    const wr = HanziWriter.create(box, c, { width: 200, height: 200, padding: 12, strokeColor: '#1E2230', radicalColor: '#D5402E', delayBetweenStrokes: 180, charDataLoader: (ch, ok, err) => fetch(`/hanzi/${ch.codePointAt(0).toString(16).padStart(4, '0')}.json`).then(r => r.json()).then(ok).catch(err) });
    setTimeout(() => wr.animateCharacter(), 300 + i * 900); box.onclick = () => wr.animateCharacter(); });
}
