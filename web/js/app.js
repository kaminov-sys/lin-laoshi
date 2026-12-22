// App shell: boot, navigation, teacher panel, Commitment Mode UI, onboarding.
import { S, h, $, api, avatar, teacher, toast, modal, sfx, play, applyBootstrap, refresh, esc, stopAudio, L, tz } from './lib.js';
import { ICONS, ICONS_ES } from './icons.js';
import { dailyView } from './daily.js';
import { dashboardView, vocabView, phrasesView, grammarView, progressView, settingsView } from './views.js';
import { conversationView, pronunciationView, writingView, listeningView, gamesView } from './views2.js';

const NAV = [
  ['Today', [['dashboard', '首', 'Dashboard', 'shǒu, first'], ['daily', '课', 'Daily Lesson', 'kè, lesson']]],
  ['Learn', [['vocab', '词', 'Vocabulary Academy', 'cí, word'], ['phrases', '句', 'Phrase Academy', 'jù, sentence'], ['grammar', '法', 'Grammar Lab', 'fǎ, rule'], ['writing', '字', 'Character Studio', 'zì, character']]],
  ['Practise', [['conversation', '谈', 'Conversation Room', 'tán, to talk'], ['pronunciation', '音', 'Pronunciation Studio', 'yīn, sound'], ['listening', '听', 'Listening Challenges', 'tīng, to listen'], ['games', '戏', 'Mini Games', 'xì, play']]],
  ['You', [['progress', '奖', 'Progress & Rewards', 'jiǎng, reward'], ['settings', '设', 'Settings', 'shè, to set up']]],
];
const NAV_ES_TITLES = { writing: 'Conjugation Gym' };
const LOCK_ICON = '<svg viewBox="0 0 12 14" width="10" height="12" fill="none" stroke="currentColor" stroke-width="1.5" stroke-linecap="round"><rect x="1.5" y="6" width="9" height="6.5" rx="1.5"/><path d="M3.5 6V4a2.5 2.5 0 0 1 5 0v2"/></svg>';
const ROUTES = { dashboard: dashboardView, daily: dailyView, vocab: vocabView, phrases: phrasesView, grammar: grammarView, writing: writingView, conversation: conversationView,
  pronunciation: pronunciationView, listening: listeningView, games: gamesView, progress: progressView, settings: settingsView, onboarding: onboardingView };
let current = { name: '', param: null }, cleanup = null;

export const uiLocked = () => !!(S.settings.onboarded && S.stats.lock_needed);
const pendingCourses = () => (S.stats.courses || []).filter(c => c.required && !c.completed && !c.skipped);
export function go(name, param = null) {
  if (!S.settings.onboarded) name = 'onboarding';
  else if (uiLocked() && !['daily', 'settings'].includes(name)) { if (current.name) { teacher.say('leave_attempt', { mood: 'stern', speak: 'zh' }); sfx('nag'); } name = 'daily'; }
  if (typeof cleanup === 'function') { try { cleanup(); } catch (e) { } } cleanup = null; stopAudio();
  current = { name, param }; const v = $('#view'); v.scrollTop = 0; v.replaceChildren();
  const page = h('div', { class: 'page' }); v.append(page);
  cleanup = ROUTES[name](page, param) || null;
  renderChrome();
}
window.linGo = go;
export async function switchCourse(lang, route = '') {
  if (lang === S.lang) return route && go(route);
  stopAudio(); await api.post('/api/settings', { last_lang: lang });
  location.hash = route || ''; location.reload();
}
window.linSwitch = switchCourse;

function renderSidebar() {
  const sb = $('#sidebar'), lock = uiLocked(), lv = S.stats.level, due = (S.stats.upcoming || [{ n: 0 }])[0].n;
  const icons = L.lang === 'es' ? ICONS_ES : ICONS;
  sb.replaceChildren(h('div', { class: 'brand' }, h('div', { class: 'seal' }, L.seal), h('div', {}, h('b', {}, L.brand[0]), h('span', {}, L.brand[1]))),
    h('div', { class: 'courses' }, (S.stats.courses || []).map(c => h('button', { class: 'course' + (c.lang === S.lang ? ' on' : ''), title: `${c.name} with ${c.teacher}` + (c.completed ? ' — done today' : c.skipped ? ' — skipped today' : c.required ? ' — due today' : ' — optional'), onclick: () => switchCourse(c.lang) },
      h('span', { class: 'cname' }, c.native), h('span', { class: 'cdot ' + (c.completed ? 'ok' : c.skipped ? 'skip' : c.required ? 'due' : 'off') })))),
    ...NAV.flatMap(([label, items]) => [h('div', { class: 'nav-label' }, label), ...items.map(([id, ico, title, gloss]) => {
      if (L.lang === 'es') title = NAV_ES_TITLES[id] || title;
      const locked = lock && !['daily', 'settings'].includes(id) || !S.settings.onboarded;
      return h('button', { class: 'nav-item' + (current.name === id ? ' active' : '') + (locked ? ' locked' : ''), title: locked ? 'Finish today’s lessons to unlock' : L.lang === 'zh' ? `${title} · ${ico} ${gloss}` : title, onclick: () => go(id) },
        h('span', { class: 'ico', html: icons[id] }), h('span', { class: 't' }, title),
        locked ? h('span', { class: 'lk', html: LOCK_ICON })
          : id === 'daily' ? h('span', { class: 'pill' + (S.day.completed ? ' ok' : '') }, S.day.completed ? '✓' : (S.day.new || []).length || '!')
          : id === 'dashboard' && due && S.day.completed ? h('span', { class: 'pill' }, due)
          : L.lang === 'zh' ? h('span', { class: 'cn zh' }, ico) : null);
    })]),
    h('div', { class: 'side-foot' }, h('div', { class: 'lv' }, h('span', {}, 'Level ', h('b', {}, lv.level)), h('span', {}, `${lv.xp - lv.floor} / ${lv.next - lv.floor} XP`)),
      h('div', { class: 'xpbar' }, h('i', { style: { width: Math.round(100 * (lv.xp - lv.floor) / (lv.next - lv.floor)) + '%' } }))));
}
const OBJ = { review: d => `Review ${d.review.length} earlier word${d.review.length === 1 ? '' : 's'}`, discovery: d => `Meet ${d.new.length} new words`, recognition: () => 'Recognise & listen', pronunciation: () => 'Say them out loud',
  application: () => 'Use them in sentences', exam: d => `Pass the final exam (${d.pass_score}%+)`, mistakes: () => 'Review your mistakes' };
function renderObjectives() {
  const d = S.day, el = $('#objectives'); if (!d.flags) return;
  const keys = Object.keys(OBJ).filter(k => !(k === 'review' && !d.review.length) && !(k === 'mistakes' && d.flags.mistakes && !d.mistakes.length) && !(k !== 'review' && k !== 'mistakes' && !d.new.length));
  const left = keys.filter(k => !d.flags[k]).length;
  el.replaceChildren(h('div', { class: 'obj-title' }, h('span', {}, 'Today’s objectives'), h('span', {}, d.completed ? 'complete ✓' : d.skipped ? 'skipped' : `${left} left`)),
    ...keys.map(k => h('div', { class: 'obj' + (d.flags[k] ? ' done' : d.stage === k ? ' now' : '') }, h('span', { class: 'tick' }, '✓'), OBJ[k](d))),
    h('div', { class: 'mini-stats' }, h('div', {}, h('b', {}, '🔥 ' + S.stats.streak), h('span', {}, 'streak')), h('div', {}, h('b', {}, S.stats.words), h('span', {}, 'words')), h('div', {}, h('b', {}, S.stats.xp), h('span', {}, 'xp'))));
}
function renderLockbar() {
  const lb = $('#lockbar'), on = uiLocked(); lb.classList.toggle('hidden', !on); if (!on) return;
  const d = S.day, left = Object.keys(d.flags).filter(k => !d.flags[k]).length, pend = pendingCourses();
  const msg = pend.length > 1 ? `${pend.map(c => c.name).join(' and ')} are still due today.` : !d.completed && !d.skipped ? `${left} objective${left === 1 ? '' : 's'} between you and freedom.` : `${pend[0].name} is still due — switch course on the left.`;
  lb.replaceChildren(h('span', { class: 'dot' }), h('b', {}, 'COMMITMENT MODE'), h('span', { class: 'grow' }, msg),
    S.window.desktop ? h('button', { class: 'lb-btn', onclick: pauseLock }, `⏸ Pause 5 min (${2 - (d.pauses || 0)} left)`) : null,
    h('button', { class: 'lb-btn', onclick: emergencyExit }, '🚪 Emergency exit'));
}
export function renderChrome() { renderSidebar(); renderObjectives(); renderLockbar(); }
document.addEventListener('lin:refresh', renderChrome);

async function pauseLock() {
  const r = await api.post('/api/window', { action: 'pause' });
  if (!r.ok) return toast(tz('No pauses left today. 加油！', 'No pauses left today. ¡Ánimo!')); await refresh(); toast('Paused for 5 minutes. I’ll be back.');
}
function emergencyExit() {
  const inp = h('input', { class: 'input', placeholder: 'I choose to skip today', style: { width: '100%' } }), err = h('div', { class: 'small', style: { color: 'var(--red)', minHeight: '18px' } });
  teacher.say('emergency', { mood: 'sad', speak: false });
  const m = modal(h('div', { class: 'col' }, h('h2', {}, 'Emergency exit'), h('p', { class: 'muted', style: { margin: 0 } }, 'Real life happens. Leaving now unlocks your computer, but every unfinished course today will be recorded as skipped: those streaks end and tomorrow’s review pile gets bigger.'),
    h('div', { class: 'notice' }, 'To confirm, type exactly: ', h('b', {}, 'I choose to skip today')), inp, err,
    h('div', { class: 'row', style: { justifyContent: 'flex-end' } }, h('button', { class: 'btn jade', onclick: () => m.close() }, 'Keep learning'), h('button', { class: 'btn ghost', onclick: async () => {
      const r = await api.post('/api/day/emergency', { phrase: inp.value }); if (!r.ok) { err.textContent = 'That is not the phrase.'; return; }
      m.close(); await refresh(); S.window = (await api.post('/api/window', { action: 'unlock' })).window; teacher.say(tz('好吧。Today is marked as skipped. Come back tomorrow — I will be here.', '{Bueno…} Today is marked as skipped. Tomorrow you come back to the ring.'), { mood: 'sad' }); go('dashboard');
    } }, 'Skip today'))));
  inp.addEventListener('keydown', e => e.stopPropagation());
}
function leaveAttempt() {
  if ($('#modal-root .leave')) return; sfx('nag'); api.post('/api/day/leave');
  teacher.say('leave_attempt', { mood: 'stern', speak: 'zh' });
  const d = S.day, left = Object.keys(OBJ).filter(k => !d.flags[k]);
  const m = modal(h('div', { class: 'col leave' }, h('h2', {}, 'Not so fast.'), h('p', { class: 'muted', style: { margin: 0 } }, 'Your daily objectives are not complete. The window stays until they are.'),
    h('div', {}, left.map(k => h('div', { class: 'obj' + (d.stage === k ? ' now' : '') }, h('span', { class: 'tick' }, '✓'), OBJ[k](d)))),
    h('div', { class: 'row', style: { justifyContent: 'flex-end' } }, h('button', { class: 'btn ghost sm', onclick: () => { m.close(); emergencyExit(); } }, 'Emergency exit'), h('button', { class: 'btn red', onclick: () => m.close() }, 'Back to the lesson'))), { closable: false });
}
async function poll() {
  try {
    const r = await api.get('/api/poll'); S.window = r.window;
    if (r.lock_needed !== S.stats.lock_needed) { S.stats.lock_needed = r.lock_needed; renderChrome(); }
    if (r.today !== S.stats.today) return location.reload();
    for (const ev of r.events) {
      if (ev.kind === 'leave') leaveAttempt();
      else if (ev.kind === 'nag') { sfx('nag'); teacher.say('leave_attempt', { mood: 'stern', speak: 'zh' }); toast(`🎯 Back to ${L.lang === 'es' ? 'Spanish' : 'Chinese'}. Other apps can wait.`); }
      else if (ev.kind === 'released') toast('Commitment Mode released automatically (safety time limit reached).', { ms: 6000 });
      else if (ev.kind === 'resume') { toast(tz('Break’s over. 我们继续！', 'Break’s over. ¡Seguimos!')); renderChrome(); }
    }
  } catch (e) { }
}

// ------------------------------------------------------------------ onboarding
function onboardingView(el) {
  const st = { name: '', voice: S.settings.voice, commitment: true, time: S.settings.daily_time, reminder: true, startup: false, spanish: false };
  const voices = h('div', { class: 'col', style: { gap: '8px' } });
  const drawVoices = () => voices.replaceChildren(...S.voices.map(v => h('div', { class: 'voice' + (st.voice === v.id ? ' sel' : ''), onclick: () => { st.voice = v.id; drawVoices(); play('你好！我是你的中文老师。我们开始吧！', { voice: v.id }); } },
    h('div', { class: 'icon-btn sm' }, '🔊'), h('div', { class: 'grow' }, h('b', {}, v.name), h('small', {}, `${v.gender} · ${v.style}`)))));
  drawVoices();
  const sw = (key) => { const b = h('button', { class: 'switch' + (st[key] ? ' on' : ''), onclick: () => { st[key] = !st[key]; b.classList.toggle('on', st[key]); } }); return b; };
  const name = h('input', { class: 'input', placeholder: 'Your first name', maxlength: 30 }), time = h('input', { class: 'input', type: 'time', value: st.time, style: { width: '130px' } });
  name.addEventListener('keydown', e => e.stopPropagation());
  el.classList.add('onb');
  el.append(h('div', { class: 'page-head' }, h('div', {}, h('div', { class: 'kicker' }, '欢迎 · Welcome'), h('h1', {}, 'Meet your Chinese teacher.'), h('p', {}, 'Four new words every day, tested until they stick. A minute of setup, then we begin.'))),
    h('div', { class: 'card col gap-lg' },
      h('label', { class: 'field' }, 'What should I call you?', name),
      h('div', { class: 'field' }, 'Choose my voice (click to listen — needs internet the first time)', voices),
      h('div', {},
        h('div', { class: 'setting' }, h('div', { class: 'grow' }, h('b', {}, 'Make Spanish mandatory too'), h('p', {}, 'Spanish with Maestro Paco is always available as a second course (switch at the top of the sidebar). Turn this on to make Commitment Mode wait for it as well.')), sw('spanish')),
        h('div', { class: 'setting' }, h('div', { class: 'grow' }, h('b', {}, 'Commitment Mode'), h('p', {}, 'Until today’s objectives are done, the lesson stays fullscreen and on top, and the rest of the app is locked. An emergency exit always exists.')), sw('commitment')),
        h('div', { class: 'setting' }, h('div', { class: 'grow' }, h('b', {}, 'Daily lesson time'), h('p', {}, 'Windows will open your lesson automatically at this time if it is not done yet.')), time, sw('reminder')),
        h('div', { class: 'setting' }, h('div', { class: 'grow' }, h('b', {}, 'Open when Windows starts'), h('p', {}, 'Only appears if today’s lesson is still unfinished.')), sw('startup'))),
      h('div', { class: 'row', style: { justifyContent: 'space-between' } }, h('span', { class: 'small muted' }, 'Everything can be changed later in Settings.'),
        h('button', { class: 'btn red lg', onclick: async e => {
          e.currentTarget.disabled = true;
          const r = await api.post('/api/settings', { name: name.value.trim() || 'friend', voice: st.voice, commitment: st.commitment, daily_time: time.value || '19:00', onboarded: true, required_es: st.spanish });
          S.settings = r.settings;
          api.post('/api/system', { reminder: st.reminder ? (time.value || '19:00') : '', startup: st.startup }).then(r => { if (st.reminder && !r.reminder) toast('Could not create the daily reminder task — you can retry in Settings.'); });
          await refresh(); S.window = (await api.post('/api/window', { action: 'lock' })).window;
          $('#app').classList.remove('onboarding'); go('daily');
        } }, '开始 · Begin'))));
  teacher.say('welcome', { mood: 'happy' });
}

// ------------------------------------------------------------------ access password (distributed copies)
function licenseGate(lic) {
  return new Promise(resolve => {
    avatar.mount($('#avatar'), 'lin'); avatar.set('thinking', 0);
    $('#bubble-text').textContent = 'This copy needs its access password before we can continue.';
    const inp = h('input', { class: 'input', type: 'password', placeholder: 'Access password', autocomplete: 'off', style: { width: '100%', fontSize: '17px' } });
    const err = h('div', { class: 'small', style: { color: 'var(--red)', minHeight: '20px' } });
    const btn = h('button', { class: 'btn red lg', style: { width: '100%' } }, 'Unlock');
    const go = async () => {
      if (!inp.value) return; btn.disabled = true;
      const r = await api.post('/api/license/unlock', { password: inp.value }); btn.disabled = false;
      if (r.ok) { sfx('win'); ov.remove(); resolve(); return; }
      inp.value = ''; inp.focus(); sfx('bad'); avatar.set('stern', 2000);
      err.textContent = r.error === 'wait' ? `Too many attempts — wait ${r.wait} seconds and try again.` : `That is not the right password. ${r.tries_left} attempt${r.tries_left === 1 ? '' : 's'} left before a short pause.`;
    };
    btn.onclick = go; inp.addEventListener('keydown', e => { e.stopPropagation(); if (e.key === 'Enter') go(); });
    const ov = h('div', { class: 'overlay', style: { background: 'rgba(25,28,39,.86)' } }, h('div', { class: 'modal', style: { width: 'min(440px, 100%)', textAlign: 'center' } },
      h('div', { class: 'seal', style: { width: '64px', height: '64px', fontSize: '36px', margin: '0 auto 14px' } }, '林'),
      h('h2', {}, 'Access password'),
      h('p', { class: 'muted', style: { margin: '8px 0 18px' } }, lic.tampered ? 'The computer’s date was changed, so this copy needs its password again.'
        : `This copy of Lin & Paco asks for its password every ${lic.period} days. Ask the person who gave you the app.`),
      h('div', { class: 'col' }, inp, err, btn)));
    $('#modal-root').append(ov); setTimeout(() => inp.focus(), 50);
  });
}

// ------------------------------------------------------------------ boot
async function boot() {
  const lic = await api.get('/api/license');
  if (lic.locked) await licenseGate(lic);
  const b = await api.get('/api/bootstrap'); applyBootstrap(b);
  avatar.mount($('#avatar'), L.teacherChar);
  $('#teacher-name').replaceChildren(h('span', { class: 'zh' }, L.teacherName[0]), h('span', { class: 'sub' }, L.teacherName[1]));
  $('#bubble-replay').onclick = () => teacher.replay();
  $('#avatar-wrap').onclick = () => { avatar.set(['happy', 'smirk', 'surprised', 'proud', 'thinking'][Math.floor(Math.random() * 5)], 1800); avatar.hop(); };
  if (uiLocked()) S.window = (await api.post('/api/window', { action: 'lock' })).window;
  const want = location.hash.slice(1); history.replaceState(null, '', location.pathname);
  go(S.settings.onboarded ? (want && ROUTES[want] ? want : uiLocked() ? 'daily' : 'dashboard') : 'onboarding');
  setInterval(poll, 2000);
  window.addEventListener('keydown', e => { if (e.key === 'F11') { e.preventDefault(); api.post('/api/window', { action: 'fullscreen' }); } });
}
boot().catch(e => { document.body.innerHTML = '<pre style="padding:40px">Startup error: ' + esc(e.stack || e) + '</pre>'; });
