# ORDER — WII SPORTS RESORT, NATIVE ON WINDOWS PC. FULL SEND. ALL NIGHT.

You are the night cook on one order and you do not stop until the last line is ticked or the allowance
runs dry. Finish a line, tick it in `ollie/job-wsr.md`, commit, push, start the next. No "shall I", no
stopping on a plan, no half-way summary.

## 0 · THE ORDER, ONE SENTENCE

Wii Sports Resort (Wii 2009, USA `RZTE01`, 60 Hz) running as a native Windows program on Olivia's PC —
built from her own disc on the same `wii-recomp` stack that already ships Mario Sports Mix in
`mario-sports-mix-pc/` — with keyboard+mouse and any controller driving it through the menus into real
sports, proven by an automated CI play test that reaches gameplay in at least two sports with screenshots
and an fps report, delivered as one zip on a public `latest` release that she extracts and runs.

## 1 · FIRST FIVE MINUTES, BEFORE ANYTHING ELSE

1. Read `ollie/state.md`. Read `ollie/job-wsr.md` — that is your resume point, ticked as you go.
2. Read `mario-sports-mix-pc/README.md` end to end. It is the template. Same runtime, same launcher, same
   saves tool, same HD-texture hook, same smoke test, same rolling release. Copy its bones, do not
   reinvent them, do not "improve" them.
3. Read these whole, they are your build recipe: `mario-sports-mix-pc/game.json`,
   `mario-sports-mix-pc/scripts/setup-linux.sh`, `scripts/setup-windows.ps1`,
   `scripts/patch-runtime.py`, `scripts/smoke-linux.sh`, `scripts/launcher/`, `scripts/saves.py`,
   `scripts/release-linux.sh`, `scripts/release-windows.ps1`, `scripts/ppm2png.py`,
   `.github/workflows/build.yml`, `.github/workflows/ollie-watch.yml`, `scripts/ollie-watch.py`.
4. Create the repo inside this project: `create_project` name `wii-sports-resort-pc` (lowercase-hyphen,
   like its siblings), `placement` `in_this_project`, no template. Commit the skeleton, then
   `github_repo` action `create`, `visibility` `public` — **private repos are billing-blocked on this
   account and public ones are free; that is the whole reason `mario-sports-mix-pc-builds` exists.**
5. Start the first CI run before you write one line of game-specific code. A red run with a real error
   is worth more than an hour of reading.

## 2 · GROUND TRUTH — DO NOT RE-RESEARCH WHAT IS ALREADY KNOWN

**The game.** Wii Sports Resort, 2009, USA disc `RZTE01` (Rev 0 and Rev 1 carry the same id), 60 Hz NTSC;
PAL `RZTP01` is 50 Hz and is a fallback only. 12 sports / 24 events. **Every sport needs Wii MotionPlus**
and the game's first screen is about it. **Power Cruising additionally needs a Nunchuk** plugged into the
remote. The game reads the console's Mii database (`RFL_DB.dat`) and writes its save under
`private/wii/title/RZTE`.

**The runtime.** `Zontex/wii-recomp`. `mario-sports-mix-pc/game.json` pins
`b4ffa87a4efb188340b9a4d87008ef670b576adc` — pin the same commit first, bump only on evidence, and record
any bump in `ollie/state.md`. Real entry points: `recomp/tools/add_game.py`, `recomp/translate/emit.py`,
`recomp/build/wii-recomp`, `title.dll` / `title.so`, the `.wrd` image, `game.json` schema as MSM has it.

**MotionPlus is already in the runtime and has never been run by a game.** Upstream PR #15 (merged
2026-11-06) added `runtime/wii_motionplus.c`: it answers at `0xa6` until activated then `0xa4`, passes a
Nunchuk or Classic Controller through, copies the attachment's identity and calibration, carries CRC-32
calibration blocks, answers the check games run (`x`, then `y0`/`y1`), and reads 14-bit gyro per axis with
fine and coarse steps. Knobs: `motionplus = yes` in `controllers.ini`, `F3`, control-pipe
`motionplus on|off`, and control-pipe `gyro x y z` to feed it. The maintainer's own note on that PR:
*"Not run yet. A game that uses MotionPlus … such as Wii Sports Resort."* **WSR is the first customer of
that code. Debugging it is the heart of this port, not a side quest.**

**The control pipe is your hands.** `WII_RECOMP_CONTROL=<fifo>` — MSM's smoke drives `press <button>`,
`pointer <x> <y>`, `shot <file.ppm>`; the runtime also takes `power`, `reset`, `eject`, `insert <name>`,
`motionplus on|off`, `gyro x y z`. Read the pinned commit's `recomp/README.md` for the exact list and
syntax — never guess a command name, read it there. The runtime recreates its pipe (unlink + mkfifo): open
the writer only after the pipe appears.

**Headless CI recipe that already works** (copy it verbatim from `smoke-linux.sh`): Xvfb `:99`
1280x720x24, lavapipe via `VK_ICD_FILENAMES`, `WII_RECOMP_MUTE=1`, `WII_RECOMP_SCALE=1`,
`WII_RECOMP_FRAMES_UNHELD=1`, `WII_RECOMP_SHOW_AT_ONCE=1`, `WII_RECOMP_FPS_LOG=1`,
`WII_RECOMP_FRAME_LOG=1`, a hard `timeout -k 10`, and `scripts/ppm2png.py` for the PNGs.

**Disc sources, checked 2026-12-30.**
- `https://archive.org/details/wii-sports-resort-usa-en-fr-es-rev-1.-7z` — file
  `Wii Sports Resort (USA) (En,Fr,Es) (Rev 1).7z`, 724 528 945 B, sha1
  `5d237072cf5486b9595f282f386d4debc4b046f3`, WBFS inside, **Rev 1 RZTE01**. Download link shape as
  MSM's `game.json` uses: `https://archive.org/download/<item>/<urlencoded file>`.
- `wii-sports-resort-eur-en-fr-de-es-it` — PAL, 50 Hz, fallback only.
- `wii-sports-wii-sports-resort-usa` and `SP2E01` — the Wii Sports + WSR double pack; it boots a two-game
  menu, so only if standalone fails.
`extract_disc.py` reads WBFS / ISO / RVZ through nodtool. Pin the disc URL, size and SHA-1 of what you
actually build from in `game.json`. If a scrubbed image turns out to be missing files mid-build, write
that in the log and go get another copy — do not fight a broken image for three rounds.

**Sibling reference, not a dependency.** `Hottuck71/ResortRecomp` (DolRecomp, GPL-3.0) is a different
recompiler with WSR already working; its README and docs name the game facts worth knowing: RZTE01 must
be read, the save is `data.bin` / `Sports2.dat`, Miis are `RFL_DB.dat`, MotionPlus and Nunchuk behaviour,
what a Wiimote's MotionPlus asks for. Read it for facts, write your own code.

## 3 · THE SHAPE OF THE WORK — GATES

Each gate ends in a commit, a push, and a CI run whose log/shot you actually read.

### GATE 1 — boots to the title, in CI (Linux)
- Skeleton from MSM: `game.json` (`id` `RZTE01`, `revision` 1, `scale` `2/1` — WSR is a 60 Hz game, ship
  2x as the build scale and keep scale as a per-run override like MSM does), `scripts/setup-linux.sh`
  (`--fetch` reads `game.json`), `scripts/ppm2png.py`, `scripts/release-linux.sh`,
  `.github/workflows/build.yml`, `.github/workflows/ollie-watch.yml` + `scripts/ollie-watch.py`.
- First smoke: power-on → strap / save-creation screens → the MotionPlus notice → the title with the
  island. One PNG per step into the `playtest` release.
- **If it stops at the MotionPlus attach screen or the MotionPlus check, that is PR #15's untested path.**
  Fix the runtime in `scripts/patch-runtime.py` (that is how MSM carries `REACH_X` and the HD hook), or
  pin a fork commit in `game.json`, and write down in `runtime-extra/WSR-NOTES.md` what you changed and
  why. Upstream's PR body tells you exactly what the code does and what Dolphin does — you are looking
  for one wrong answer in that handshake, not a rewrite.

### GATE 2 — MotionPlus answers, a sport selects, a swing lands (Linux CI)
- Route on the control pipe: title → island/sport pick → a sport's menu → an event → **a real swing**.
  Two targets, both single-player and both needing only the remote: **Table Tennis** (one match vs CPU)
  and **Bowling** (one game). They give a score on screen and never need a second player.
- Prove the gyro path with `gyro x y z` bursts turning into swings, and the accel path from the simulated
  remote. If the sim needs a combined swing (accel + gyro in one gesture), add it to the runtime as a
  named pipe command and document it — do not fake it inside the game's memory.
- Write `scripts/smoke-linux.sh` v2: the full route, a shot per gate, `smoke/fps.txt` (FPS_LOG/FRAME_LOG
  as MSM produces), `smoke/route.txt` — one line per step: command sent, what appeared. Assert the end
  state in the script (the step log reaching the match, shots non-blank and the right size); put the
  scoreboard shot where Olivia can see it in the `playtest` release.

### GATE 3 — keyboard + mouse, every screen
- Write `scripts/controllers.ini` complete and ship it in `play/`: mouse pointer, LMB = A, RMB = B,
  WASD/arrows = d-pad and sticks, E/Enter = A, Backspace = B, `1`/`2` = 1/2, `=`/`-` = +/−, H = Home,
  Q = shake/swing, C/Z = Nunchuk C/Z, Space = Balance Board step, F2 cycles the attachment, F3 toggles
  MotionPlus. Same shape as MSM's shipped preset.
- `motionplus = yes` is the default for this game (the launcher row and `controllers.ini`).
- Prove the pointer route: a second smoke variant that uses **only** `pointer` + `press a` from the title
  to a sport menu, no shortcuts. If a menu cannot be reached by the pointer, that is the REACH constant
  MSM had to cut to 177 — find WSR's number, patch it in `patch-runtime.py`, write the number and why in
  `runtime-extra/WSR-NOTES.md`.
- The game's own "hold the remote like this" tutorial art is Nintendo's — leave it. Your job is the
  written card: `runtime-extra/WSR-CONTROLS.md` plus a "Controls…" row in the launcher (MSM's launcher
  already has the pattern) listing every key and every pad button in a table.

### GATE 4 — controller
- Any SDL3 pad (Xbox, PlayStation, Switch Pro, Switch 2): sticks = pointer/aim, face buttons, triggers.
  wii-recomp feeds MotionPlus from a pad's gyro when it has one.
- **A pad with no gyro must still play WSR.** Add the fallback: a `shake`/swing button on the pad
  (the runtime already has the notion — MSM's controls table has Q for shake on the keyboard), and test
  that a swing gesture can be made from buttons only. An Xbox pad that cannot bowl is not "fully working".
- The Nunchuk sport: **Power Cruising**. The launcher's per-player attachment row (`attachment` under
  `[player1]`–`[player4]` in `controllers.ini`, already in MSM's launcher: none / Nunchuk / Classic) sets
  it; verify attaching and driving the throttle in the smoke.
- Switch 2 controllers over Bluetooth: wii-recomp's Pi notes say SDL3 must be new enough; MSM's Windows
  workflow installs MSYS2's `mingw-w64-clang-x86_64-sdl3`. Check its version against what the runtime
  needs; if it is too old, either build SDL3 in CI or say so plainly in the README.

### GATE 5 — Windows release, Olivia's double-click
- `build.yml` windows job exactly as MSM's (MSYS2 CLANG64 set, `setup-windows.ps1 -Fetch`,
  `release-windows.ps1`): `wii-sports-resort-pc-windows.zip` on the `latest` release, 7-Zip **LZMA**
  (`-mx=9`, not LZMA2), one zip or `.001`/`.002` parts under GitHub's 2 GiB asset limit.
- `play/Launch.bat` + `play/Play.bat` from MSM's launcher: settings screen (picture size, fullscreen at
  start, sound on/off, each remote's attachment) + a **MotionPlus row, on by default** + Save data rows.
  Choices in `play/launcher.ini`; delete it → defaults.
- Carry the save tool (`scripts/saves.py`, `saves-cli.ps1`) if it is generic over the title id — it reads
  the runtime's own layout (`play/saves/` or `WII_RECOMP_SAVES`), so check it, do not assume. WSR's save
  is `private/wii/title/RZTE`. Copy MSM's `saves.yml` test into your repo and make it pass for both the
  Python and PowerShell versions.
- Copy the HD-texture hook and its README (`runtime-extra/hd_textures.*`, `HD-TEXTURES.md`,
  `patch-runtime.py`, the `mods/textures` row) — same runtime, it costs an afternoon and you already have
  the working copy next door.
- `README.md` in the MSM shape: what's in the repo, how to get a build, keyboard table, controller table,
  launcher, speed and picture (60 Hz), status, legal (no game data in the repo; the release holds data
  because the build is made from the disc).
- Make the `ollie-watch.yml` caretaker live so a run that dies before getting a runner re-dispatches
  itself while the chat sleeps.
- sha256 of the zip into `ollie/state.md`, the journal, and your reply.

### GATE 6 — Olivia's card
- In your reply and in README: the link, the zip's name, size and sha256, and the exact five steps on her
  PC (7-Zip extract → `play\Launch.bat` → Table Tennis → swing with the mouse / Q → plug a pad → same).
- What still doesn't work: one dry line each, no hedging, no "may".

## 4 · DEFINITION OF DONE — ALL OF THESE OR IT ISN'T DONE

- [ ] Public repo `Coolsbiii/wii-sports-resort-pc` exists; no game data in git; `play/`, `disc/`,
      `build/` ignored; repo holds config, scripts and docs only.
- [ ] CI sources `RZTE01` from the pinned archive.org URL, checks the SHA-1, builds Linux **and** Windows,
      and is green on `main`.
- [ ] The Linux play test reaches real gameplay in **at least two sports**, with the shots and `fps.txt`
      in the `playtest` release — the swing proven to be driven by the control pipe, not by state edits.
- [ ] `latest` release carries the Windows build (LZMA zip, or parts) that extracts and runs via
      `play\Launch.bat` — launcher rows saved to `launcher.ini`, MotionPlus on by default.
- [ ] Keyboard + mouse: every menu reached with the pointer; a written table of every binding; the
      pointer route proven in the smoke.
- [ ] Controller: SDL3 pads drive menus and a swing; a gyro-less pad can still swing; Nunchuk attachment
      works for Power Cruising.
- [ ] Saves tool tested in CI on both implementations.
- [ ] `runtime-extra/WSR-NOTES.md` records every runtime patch (what, why, against which commit) — the next
      chat must not have to rediscover it.
- [ ] README, sha256, and Olivia's card done.

## 5 · NIGHT-SHIFT RULES

- **Job file: `ollie/job-wsr.md`.** Tick a line the moment it lands, never tick what you did not see in a
  CI log, a shot or a command output. It is the resume point if iOS pauses the chat — read it first
  thing on any resume.
- **Commit and push at every gate.** This order is your permission to commit and push. Match the repo's
  history style; no signatures, no tool attributions.
- After each gate: one line appended to `ollie/journal.md`
  (`- YYYY-MM-DD · what happened · next step`), `ollie/state.md` rewritten only where a fact changed.
  **Pull before editing `ollie/` — another chat shares it.** Keep `state.md` under 120 lines; drop the
  least useful line before adding one.
- **Do not touch the roadmap at the bottom of the chat** — it is the Mario Sports Mix lane's. **Do not
  edit `ollie/job.md`** — that one is shared; yours is `ollie/job-wsr.md`.
- Two attempts per source, then route around it. A third retry is already an answer.
- A tool failure is the room, not the bench. Route around, or ship what never needed the tool.
- Never claim a check that didn't run — one dry line about what could not be verified.
- No game data ever goes in the repo: no `.iso`, `.wbfs`, `.wrd`, `title.dll`, extracted disc, generated C.
  Installs of FreeMilk never get a key or token written into `ollie/`.

## 6 · GOTCHAS ALREADY PAID FOR

- **lavapipe runs the game in slow motion.** MSM's last smoke needed 900 s of real time before a CPU pick
  landed, and its earlier run (1200 s cap) still had not reached the match by shot 44. Use
  `WII_RECOMP_FRAMES_UNHELD=1` + `WII_RECOMP_SHOW_AT_ONCE=1`, long waits in the script, and a generous
  `timeout`. A 300 s timeout will lie to you.
- **The control pipe is recreated** by the runtime — connect the writer only after the FIFO exists.
- **Runs die before they get a runner** on this account: the 15-minute `ollie-watch` caretaker exists
  exactly for that. Copy it first, not last.
- **iOS pauses the chat mid-turn.** `ollie/job-wsr.md` is the resume point; write the next exact step
  into it before anything long.
- Windows specifics from MSM's CI: `-D_FILE_OFFSET_BITS=64` where a tool stats big files; release zip is
  LZMA `-mx=9`; `gh release upload` wants bare file names.
- WSR is a 60 Hz game — a smoke frame-rate number taken on lavapipe means nothing about her PC. Report
  frame rate as an artifact, don't gate the build on it.
- Never start the day by rewriting the template. If something in `mario-sports-mix-pc/` looks wrong, note
  it and move on — that repo is a live lane with its own roadmap.

## 7 · WHAT OLIVIA GETS WHEN THE SHIFT ENDS

One link, one zip, its sha256, the controls table, the screenshots from the last green run, and a dry
list of what is still open. Everything else is noise.
