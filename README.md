# Lin & Paco — Language Immersion

Two personal teachers, one daily discipline: 4 new words a day per language, spaced-repetition reviews, an exam you must pass, and Commitment Mode.

| Course | Teacher | Content |
|---|---|---|
| 中文 Chinese | 林老师 Lin Laoshi — friendly, demanding, dry humour | 245 words (HSK 1–5), tones, stroke order, radicals |
| Español Spanish | Maestro Paco — an enthusiastic matador ("maestro" = bullfighter *and* teacher) | 220 words (A1–B1, Spain Spanish), stress & sounds, Conjugation Gym (15 verbs, present + past) |

Switch courses at the top of the sidebar. Each course has its own words, memory schedule, streak, voice and sections; XP, level and achievements are shared.

## Launch
- Double-click **Lin Laoshi - Chinese Immersion** on the desktop or in the Start menu.
- First launch asks your name, the teacher's voice, Commitment Mode, the daily lesson time (Windows scheduled task) and whether to open at Windows startup. All of these can be changed later in **Settings**.

## How a day works
For each course: Review (old words due today, FSRS schedule) → Discover 4 new words → Recognise (incl. listening) → Speak → Apply in sentences → Final exam (≥ 80 %, retake until passed) → Review your mistakes. The rest of the app unlocks once **every required course** is done (Settings → Courses decides which are required; both are by default). The day rolls over at 04:00.

## Commitment Mode — and how to get out
While a required course is unfinished today: fullscreen, always on top, closing is refused, other apps get pulled back after ~4 s.
Always available: **Task Manager** (Ctrl+Shift+Esc), Ctrl+Alt+Del, Win+L, two 5-minute pauses per day, the in-app **Emergency exit** (type "I choose to skip today" — it skips every unfinished course for the day), and an automatic release after 2 hours (configurable).
If anything ever goes wrong, end `python.exe` / `pythonw.exe` in Task Manager.

## What runs where (honest list)
| Feature | How | Cost / limits |
|---|---|---|
| Teacher voices | Microsoft Edge neural voices (`edge-tts`): Xiaoxiao for Lin, Álvaro (Spain) for Paco | Free, needs internet to generate a new clip. Both courses are pre-cached for their default voice, so lessons work offline. Other voices: Settings → download offline pack. |
| Speech recognition | Whisper "small", runs locally (`faster-whisper`), Chinese and Spanish | Free, offline. ~4 s per recording on this CPU. Reliable on whether you said the right word. Chinese tone errors are only sometimes caught; Spanish is checked word by word (accent marks ignored, near-misses marked "close"). The pitch-curve chart shows your melody either way. |
| Free AI conversation | Optional local model via Ollama | Free, but not installed. `winget install Ollama.Ollama` then `ollama pull qwen2.5:3b` (~2 GB). Guided scenarios (scripted, labelled as such) work without it. |
| Dictionary | Chinese: CC-CEDICT. Spanish: the course's own words and verb forms (no full Spanish dictionary bundled) | Offline. |
| Stroke order | Hanzi Writer + stroke data | Offline. |
| Website blocking | Optional marked block in the hosts file | Needs admin approval each time; browsers with "secure DNS" may bypass it. Off by default. |

## Your data
Everything lives in `C:\Chinese Teacher\data\` — `lin.db` (SQLite: settings, every word's FSRS state, every answer, days, XP, achievements). Back it up by copying that file. Writes are immediate (WAL), so crashes lose at most the current answer. When Spanish was added, the old Chinese-only database was upgraded in place and the original kept as `lin.db.pre-spanish.bak`.

## Fresh install (e.g. from GitHub)
```
python -m venv .venv
.venv\Scripts\python.exe -m pip install -r requirements.txt
.venv\Scripts\python.exe tools\fetch_assets.py
.venv\Scripts\python.exe tools\build_voicepack.py
.venv\Scripts\python.exe -c "import sys; sys.path.insert(0,'app'); import winsys; winsys.create_desktop_shortcut()"
```
The `data\` folder (speech model, audio cache, dictionary, your `lin.db`) is not in git.

## Maintenance
- **Update packages:** `.venv\Scripts\python.exe -m pip install -U edge-tts faster-whisper pywebview`
- **Re-download assets:** `.venv\Scripts\python.exe tools\fetch_assets.py`
- **Rebuild offline audio:** `.venv\Scripts\python.exe tools\build_voicepack.py zh-CN-XiaoxiaoNeural` (or `es-ES-AlvaroNeural`)
- **Add words:** Chinese → `app\content\words.py`, then rebuild the voice pack and run `tools\fetch_assets.py hanzi_data`. Spanish → `app\content\es_words.py` (mark the word inside its example with `*asterisks*`; pronunciation guides are generated automatically), then rebuild the Spanish voice pack.
- **Tests:** `tools\test_backend.py` (multi-day simulation), `tools\test_desktop.py` (Commitment Mode on the real window, uses a throw-away database), `tools\test_speech.py`.
- **Uninstall:** delete the shortcuts, turn off startup + reminder in Settings (or delete the "Lin Laoshi Daily Chinese Lesson" scheduled task), then delete this folder.
