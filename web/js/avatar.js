// Teacher Lin — hand-drawn, parametric SVG avatar. Expressions are eased every frame,
// the mouth is driven by the real audio amplitude (see audio.js) for lip-sync.
const SVG = `
<svg viewBox="0 0 300 280" xmlns="http://www.w3.org/2000/svg" aria-label="Teacher Lin">
  <defs>
    <clipPath id="av-eyeL"><ellipse id="av-clipL" cx="121" cy="147" rx="12.5" ry="10"/></clipPath>
    <clipPath id="av-eyeR"><ellipse id="av-clipR" cx="179" cy="147" rx="12.5" ry="10"/></clipPath>
    <clipPath id="av-mouthclip"><path id="av-mouthclip-p" d=""/></clipPath>
    <linearGradient id="av-hairg" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#34303F"/><stop offset="1" stop-color="#1D1A24"/></linearGradient>
  </defs>
  <g id="av-all">
    <g id="av-body">
      <path d="M74 132 C62 52 238 52 226 132 C236 176 234 214 222 238 L78 238 C66 214 64 176 74 132Z" fill="url(#av-hairg)"/>
      <path d="M133 196 h34 v40 h-34z" fill="#EBC0A8"/>
      <path d="M133 214 q17 12 34 0 v-10 h-34z" fill="#DDAA90" opacity=".7"/>
      <path d="M40 284 C42 244 92 228 132 224 L150 246 L168 224 C208 228 258 244 260 284Z" fill="#2B3A67"/>
      <path d="M132 224 L150 246 L168 224 L172 232 L150 258 L128 232Z" fill="#22305A"/>
      <path d="M129 220 C132 232 142 242 150 247 C158 242 168 232 171 220 L176 226 C172 240 160 250 150 256 C140 250 128 240 124 226Z" fill="#D5402E"/>
      <circle cx="150" cy="262" r="4.5" fill="#D5402E"/><path d="M150 266 v14" stroke="#D5402E" stroke-width="2.5"/>
      <path d="M96 262 q10 -8 22 -6 M204 262 q-10 -8 -22 -6" stroke="#3A4B80" stroke-width="2" fill="none" opacity=".7"/>
    </g>
    <g id="av-head">
      <g id="av-bun"><circle cx="150" cy="56" r="27" fill="url(#av-hairg)"/>
        <path d="M112 44 L190 66" stroke="#C4912A" stroke-width="4" stroke-linecap="round"/><circle cx="110" cy="43" r="6" fill="#D5402E"/><circle cx="110" cy="43" r="2.2" fill="#F3B9AE"/>
        <path d="M132 44 q18 -12 36 0" stroke="#4A4558" stroke-width="2" fill="none" opacity=".6"/></g>
      <ellipse cx="93" cy="152" rx="9" ry="13" fill="#EBC0A8"/><ellipse cx="207" cy="152" rx="9" ry="13" fill="#EBC0A8"/>
      <circle cx="91" cy="169" r="3.6" fill="#C4912A"/><circle cx="209" cy="169" r="3.6" fill="#C4912A"/>
      <path d="M94 132 C94 84 206 84 206 132 C206 174 186 207 150 209 C114 207 94 174 94 132Z" fill="#F7DAC7"/>
      <path d="M100 160 C106 190 126 206 150 209 C174 206 194 190 200 160 C194 184 174 198 150 199 C126 198 106 184 100 160Z" fill="#EFC7B0" opacity=".55"/>
      <ellipse id="av-blushL" cx="113" cy="169" rx="11" ry="6.5" fill="#F08C7E" opacity=".25"/><ellipse id="av-blushR" cx="187" cy="169" rx="11" ry="6.5" fill="#F08C7E" opacity=".25"/>
      <!-- eyes -->
      <g clip-path="url(#av-eyeL)"><rect x="105" y="132" width="34" height="32" fill="#fff"/><g id="av-irisL"><circle cx="121" cy="148" r="7.6" fill="#4B2E26"/><circle cx="121" cy="148" r="3.6" fill="#1B1210"/><circle cx="123.6" cy="144.6" r="2.3" fill="#fff"/></g></g>
      <g clip-path="url(#av-eyeR)"><rect x="161" y="132" width="34" height="32" fill="#fff"/><g id="av-irisR"><circle cx="179" cy="148" r="7.6" fill="#4B2E26"/><circle cx="179" cy="148" r="3.6" fill="#1B1210"/><circle cx="181.6" cy="144.6" r="2.3" fill="#fff"/></g></g>
      <path id="av-lashL" d="" fill="none" stroke="#221E2A" stroke-width="3.2" stroke-linecap="round"/><path id="av-lashR" d="" fill="none" stroke="#221E2A" stroke-width="3.2" stroke-linecap="round"/>
      <path id="av-browL" d="M107 128 Q120 121 135 126" fill="none" stroke="#2A2532" stroke-width="3.4" stroke-linecap="round"/>
      <path id="av-browR" d="M165 126 Q180 121 193 128" fill="none" stroke="#2A2532" stroke-width="3.4" stroke-linecap="round"/>
      <path d="M147 166 q3 4 7 1" fill="none" stroke="#D9A58C" stroke-width="2.2" stroke-linecap="round"/>
      <!-- mouth -->
      <path id="av-mouth" d="" fill="#6B2222"/>
      <g clip-path="url(#av-mouthclip)"><rect id="av-teeth" x="132" y="170" width="36" height="9" rx="2" fill="#fff"/><ellipse id="av-tongue" cx="150" cy="200" rx="10" ry="6" fill="#E7867C"/></g>
      <path id="av-lips" d="" fill="none" stroke="#C4453B" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/>
      <!-- fringe -->
      <path d="M88 140 C80 84 126 60 150 60 C176 60 222 84 212 140 C208 116 196 100 178 92 C164 108 132 116 108 106 C98 114 91 126 88 140Z" fill="url(#av-hairg)"/>
      <path d="M90 132 C84 164 87 192 97 210 C92 184 94 154 100 130Z M210 132 C216 164 213 192 203 210 C208 184 206 154 200 130Z" fill="url(#av-hairg)"/>
      <path d="M118 78 q30 -14 64 0" stroke="#5A5468" stroke-width="2.4" fill="none" opacity=".5" stroke-linecap="round"/>
      <path id="av-sweat" d="M218 104 q7 11 0 15 q-7 -4 0 -15z" fill="#8FC7E8" opacity="0"/>
      <g id="av-spark" opacity="0" fill="#C4912A"><path d="M66 96 l3 8 l8 3 l-8 3 l-3 8 l-3 -8 l-8 -3 l8 -3z"/><path d="M236 78 l2.4 6 l6 2.4 l-6 2.4 l-2.4 6 l-2.4 -6 l-6 -2.4 l6 -2.4z"/><path d="M246 150 l2 5 l5 2 l-5 2 l-2 5 l-2 -5 l-5 -2 l5 -2z"/></g>
    </g>
  </g>
</svg>`;

const MOODS = {
  neutral:    { brow: 0, tiltB: 0, asym: 0, eye: 1, joy: 0, wink: 0, smile: .38, open: 0, w: 13, blush: .25, sweat: 0, spark: 0, head: 0, px: 0, py: 0 },
  happy:      { brow: -2.5, eye: 1, smile: .9, open: .22, w: 16, blush: .7 },
  joy:        { brow: -4.5, joy: 1, smile: 1, open: .75, w: 18, blush: 1, spark: 1, head: -3 },
  proud:      { brow: -1.5, eye: .72, smile: .75, w: 15, blush: .5, head: -5, asym: 2 },
  sad:        { brow: 1, tiltB: 13, eye: .82, smile: -.65, w: 11, py: 2.5, head: 5, blush: .1 },
  frustrated: { brow: 2.5, tiltB: -12, eye: .66, smile: -.4, w: 10, sweat: 1, head: 3, blush: .45 },
  surprised:  { brow: -7, eye: 1.28, smile: 0, open: .6, w: 8.5, blush: .4 },
  thinking:   { brow: -1, asym: 5, eye: .92, smile: .1, w: 9, px: 4.5, py: -3.5, head: -5 },
  smirk:      { brow: -1, asym: 6, eye: .8, wink: 1, smile: .6, w: 13, head: 4, blush: .5 },
  listening:  { brow: -2.5, eye: 1.12, smile: .32, w: 12, head: 5 },
  stern:      { brow: 2, tiltB: -8, eye: .78, smile: -.15, w: 11, head: 0, blush: .1 },
};

let root, els = {}, cur = { ...MOODS.neutral }, target = { ...MOODS.neutral }, base = 'neutral';
let talk = 0, talkSmooth = 0, blink = 1, nextBlink = 0, revertAt = 0, bounce = 0, gaze = { x: 0, y: 0 }, fakeTalkUntil = 0;

function moodOf(name) { return { ...MOODS.neutral, ...(MOODS[name] || {}) }; }

export function mount(el) {
  root = el; el.innerHTML = SVG;
  for (const id of ['all', 'head', 'body', 'clipL', 'clipR', 'irisL', 'irisR', 'lashL', 'lashR', 'browL', 'browR', 'mouth', 'lips', 'mouthclip-p', 'teeth', 'tongue', 'blushL', 'blushR', 'sweat', 'spark', 'bun'])
    els[id] = el.querySelector('#av-' + id);
  window.addEventListener('mousemove', e => {
    const r = el.getBoundingClientRect();
    gaze.x = Math.max(-1, Math.min(1, (e.clientX - (r.left + r.width / 2)) / 500));
    gaze.y = Math.max(-1, Math.min(1, (e.clientY - (r.top + r.height / 2)) / 400));
  });
  requestAnimationFrame(frame);
}
export function setBase(name) { base = name; if (!revertAt) target = moodOf(name); }
export function set(name, ms = 2600) { target = moodOf(name); revertAt = ms ? performance.now() + ms : 0; if (!ms) base = name; }
export function setTalk(v) { talk = v; }
export function fakeTalk(ms) { fakeTalkUntil = performance.now() + ms; }
export function hop() { bounce = 1; }
export function moods() { return Object.keys(MOODS); }

function frame(t) {
  requestAnimationFrame(frame);
  if (!root || !root.isConnected) return;
  if (revertAt && t > revertAt) { revertAt = 0; target = moodOf(base); }
  for (const k in target) cur[k] += (target[k] - cur[k]) * 0.16;
  // blinking
  if (t > nextBlink) { blink = 0; nextBlink = t + 2200 + Math.random() * 3800; setTimeout(() => blink = 1, 110 + Math.random() * 60); }
  let tv = talk;
  if (t < fakeTalkUntil) tv = Math.max(tv, .25 + .45 * Math.abs(Math.sin(t / 70) * Math.sin(t / 173)));
  talkSmooth += (tv - talkSmooth) * 0.45;
  const sway = Math.sin(t / 1900) * 1.3, breathe = Math.sin(t / 1500) * 1.4;
  bounce *= 0.9;
  const hopY = -Math.abs(Math.sin(t / 90)) * 16 * bounce;
  els.all.setAttribute('transform', `translate(0 ${6 + hopY})`);
  els.body.setAttribute('transform', `translate(0 ${breathe * .5})`);
  els.head.setAttribute('transform', `translate(0 ${breathe}) rotate(${cur.head + sway + talkSmooth * Math.sin(t / 140) * 1.2} 150 210)`);
  // eyes
  const eyeL = Math.max(.04, cur.eye * blink * (1 - cur.joy)), eyeR = Math.max(.04, cur.eye * blink * (1 - cur.joy) * (1 - cur.wink));
  els.clipL.setAttribute('ry', 10 * Math.min(1.3, eyeL)); els.clipR.setAttribute('ry', 10 * Math.min(1.3, eyeR));
  const px = cur.px + gaze.x * 3.2, py = cur.py + gaze.y * 2.4;
  els.irisL.setAttribute('transform', `translate(${px} ${py})`); els.irisR.setAttribute('transform', `translate(${px} ${py})`);
  const lash = (cx, open, flip) => {
    const o = Math.min(1.3, open), top = 147 - 10 * o, curve = o < .2 ? (cur.joy > .5 || cur.wink > .5 ? -7 : 3) : -4 * o;
    const y = o < .2 ? 148 : top + 4.5;
    return `M${cx - 13.5} ${y + (o < .2 ? 0 : 3)} Q${cx} ${y + curve * (o < .2 ? 1 : 1.6)} ${cx + 13.5} ${y + (o < .2 ? 0 : 3)}` + (o >= .2 ? ` l${flip * 3.5} -3` : '');
  };
  els.lashL.setAttribute('d', lash(121, eyeL, -1)); els.lashR.setAttribute('d', lash(179, eyeR, 1));
  // brows
  els.browL.setAttribute('transform', `translate(0 ${cur.brow - cur.asym}) rotate(${-cur.tiltB} 121 126)`);
  els.browR.setAttribute('transform', `translate(0 ${cur.brow + cur.asym * .4}) rotate(${cur.tiltB} 179 126)`);
  // mouth
  const cx = 150 + cur.wink * 2.5, cy = 185, w = cur.w + talkSmooth * 1.5, open = Math.min(1, cur.open + talkSmooth * .85), sm = cur.smile * (1 - talkSmooth * .25);
  const yc = cy - sm * 4, up = yc + sm * 9 * (1 - open * .6) - open * 3, lo = yc + sm * 10 + open * 24;
  const d = `M${cx - w} ${yc} Q${cx} ${up} ${cx + w} ${yc} Q${cx} ${lo} ${cx - w} ${yc}Z`;
  els.mouth.setAttribute('d', d); els['mouthclip-p'].setAttribute('d', d); els.lips.setAttribute('d', d);
  els.mouth.setAttribute('opacity', open > .06 ? 1 : 0);
  els.teeth.setAttribute('y', (yc + up) / 2 - 6); els.teeth.setAttribute('opacity', open > .15 ? 1 : 0);
  els.tongue.setAttribute('cy', (yc + lo) / 2 + 5); els.tongue.setAttribute('opacity', open > .3 ? 1 : 0);
  els.blushL.setAttribute('opacity', cur.blush * .6); els.blushR.setAttribute('opacity', cur.blush * .6);
  els.sweat.setAttribute('opacity', cur.sweat); els.sweat.setAttribute('transform', `translate(0 ${(t / 60) % 14 * cur.sweat * .4})`);
  els.spark.setAttribute('opacity', cur.spark * (.6 + .4 * Math.sin(t / 120)));
  els.bun.setAttribute('transform', `rotate(${sway * .8} 150 80)`);
}
