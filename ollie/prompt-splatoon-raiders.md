# ORDER — SPLATOON RAIDERS, NATIVE ON WINDOWS PC, FULL SEND, ALL NIGHT

You are the night cook on one order and you do not stop until the last line is ticked or the allowance
runs dry. Finish a line, tick it in `ollie/job-spr.md`, commit, push, start the next. No "shall I", no
stopping on a plan, no half-way summary.

## 0 · THE ORDER, ONE SENTENCE

Splatoon Raiders (Nintendo Switch 2, title id `0400380020056000`, update 65536) running as a native
Windows program on Olivia's PC — on top of the working static recompilation
`Elie-0066/SPR-Recomp-Project` (branch `raiders`), which already boots it to the hub — with keyboard+mouse
and any controller driving it through the menus into a mission, proven by a scripted deterministic play
test that logs every step and takes screenshots along the way, delivered as one zip on a public `latest`
release that sets itself up from her own dump and plays.

## 1 · FIRST FIVE MINUTES, BEFORE ANYTHING ELSE

1. Read `ollie/state.md`. Read `ollie/job-spr.md` — that is your resume point, ticked as you go.
2. **Clone the base FIRST, while Olivia is still awake to tap Allow:**
   `clone_repository` `https://github.com/Elie-0066/SPR-Recomp-Project` into this project
   (`placement` `in_this_project`, name `splatoon-raiders-pc`). If the bar waits, she is right there —
   everything else in this order needs that clone, so ask for it in your first round.
3. Read the upstream's own docs in the clone before writing anything:
   `README.md`, `docs/raiders-plan.md` (the whole status table and every bring-up finding),
   `docs/controls.md`, `docs/dkb-testing.md`, `docs/building.md`, `docs/installer.md`,
   `docs/multiplayer.md`, `docs/architecture.md`.
4. Make it your repo: create a public GitHub repo under Coolsbiii, e.g. `splatoon-raiders-pc`
   (`github_repo` action `create`, `visibility` `public` — private repos are billing-blocked on this
   account, public Actions minutes are free). Keep the upstream's history and **keep `LICENSE`,
   `LICENSE-MIT`, `NOTICE.txt`, `THIRD_PARTY_NOTICES.md` and the credit to DKB Recomp / TotK Recomp /
   Eglantine / SwitchRecomp exactly as they are** — this is a GPL-3.0-or-later fork and the credit is
   part of the licence.
5. Start the first CI run before you write one line of code.

## 2 · GROUND TRUTH — DO NOT RE-RESEARCH WHAT IS ALREADY KNOWN

**The game.** *Splatoon Raiders*, Nintendo Switch 2 (Nintendo EPD), released 2026-07-23. Program / title id
`0x0400380020056000` (ACI0 at `main.npdm`+0x560), module name `Spiral`. Dump: base `exefs`/`romfs` and
update **65536** (`updates\65536`, a complete ExeFS and an incremental RomFS overlay); the base RomFS is
46,339 files / 12.7 GiB. The update is the only version lifted, built and tested — base 1.0.0 and the
August 2026 1.1.1 are experimental and the installer warns about them. No keys are needed for loose
ExeFS/RomFS folders (a `.nup` also works).

**The base project.** `Elie-0066/SPR-Recomp-Project`, branch `raiders`. A fork of `Lucas-blip-png/dkb-pc-recomp`
(Donkey Kong Bananza), itself on `valentderah/totk-pc-recomp`. ARM64 lifted to C ahead of time, compiled
with Clang; NVN 2 answered through Vulkan. GPL-3.0-or-later.
Where it stands today (their own status table, read it again in `docs/raiders-plan.md`):
- lifter: 259,913 functions in update 65536 across three modules, **0 unsupported instructions**;
- Horizon host: boots through `nnMain`, RomFS mount, HID, audio, saves, character creator — **works**;
- NVN 2: draws, passes, compute, presents work; a few procs still missing (DLSS, dirty tile maps);
- shaders: all 3,690 seed stages lower; driver cache prepared;
- title, difficulty choice, opening cutscene, character creator: **~55 fps**; first gameplay zone: **~59-60
  fps at vsync on an RTX 3050**.
So this is not a from-scratch port. **The night's work is: get it building and running for Olivia's dump,
make keyboard+mouse and controller actually complete and legible, prove it with an automated scripted
play test, and make it behave on her AMD card.**

**Input is already in the runtime — read `docs/controls.md` in full, it is the spec.**
- Keyboard, mouse and the first SDL3 gamepad are merged into one Switch controller (`runtime/input_win.c`).
- `pad_layout` = `auto` | `nintendo` | `xbox` | `xbox_prompts` | `ps_prompts` | **`pc_prompts`**.
  `pc_prompts` redraws the game's own button prompts as keycaps and mouse pictures, using
  `tools/raiders_pc_prompts.py` at setup (glyph font `font/SpPictogram.bffnt` in each
  `Font/Font*.Nin_Ounce_NVN2.bfarc.zs`, plus the key-guide textures in ASTC); prompt changes apply at the
  **next start**. Default keyboard map: WASD move, mouse camera, LMB = ZR, RMB = ZL, Space = B, E = A,
  Shift = X, F = Y, Q/R = L/R, 1-4 = d-pad, Tab = Plus, M = Minus, C = right stick click, Left Ctrl =
  left stick click. Every binding is a `bind_<BUTTON> = key:<name>, pad:<name>` line in `spr.ini`, or a
  cell on the F1 Controls tab.
- Mouse camera: `mouse_camera` (direct rotation, `TOTK_MOUSE_SENS`), dead zone `TOTK_STICK_DEADZONE`,
  `TOTK_CAMERA_SENS_X/Y`. Switch 2 controllers over Bluetooth with `switch2 = 1` (HD rumble, gyro), or
  over USB with SDL3 + libusb and the controller's Interface 1 on WinUSB (Zadig, once per controller).
- Gyro bias learn + **Calibrate gyro** in the F1 Controls tab.

**Two facts decide whether "fully playable with kbm" is true:**
1. **Motion Controls.** With the game's own *Motion Controls* option ON, vertical aim is gyro-only — a pad
   or a mouse with that option on can turn left/right and **cannot aim up or down** (upstream issues #2
   and #23). The F1 setting `motion = 0` does not change the game's own option. So: the play test must
   turn the game's Motion Controls OFF in its own options menu, the README's step 1 must say so, and the
   shipped defaults must assume it.
2. **`pc_prompts` is the only layout that shows keys.** Without running `tools/raiders_pc_prompts.py` for
   the install, the game's prompts stay Switch letters and the kbm player is reading A/B/X/Y.

**Automation surface — this is how you prove "fully play tested".**
- `--seconds S` stops a run after S seconds of game time; `--shot frame.png` with it saves that frame.
- `TOTK_INPUT_SCRIPT=<file>` replays presses: `<frame> <button> [hold]`, `@<ms> <button> [hold_ms]`,
  `<frame|@ms> LSTICK|RSTICK x y [hold]`, `wait file <name> [timeout_ms]`, `wait world`. Every event is
  logged as it lands, and a summary (`input: script done at frame N: L of M events landed`).
- `TOTK_FIXED_STEP=1` + `TOTK_REALTIME=1` makes game time = frames/60 in every run (determinism for
  screenshots); `TOTK_TRACE=fs` logs each file open with the world clock so a `wait file <name>` can be
  written for a screen; `TOTK_INPUT=none` turns real input off for a clean run; `TOTK_TEST_PAD=` attaches
  a virtual gamepad with given resting axes.
- `TOTK_PROFILE_DIR=<empty folder>` gives a fresh start — always use a new one per play test.
- `TOTK_DUMP=key` (F9) dumps a frame's passes; `logs/spr.log` is the log, next to the exe.
- `TOTK_TRACE=perf`, `DKB_GPU_PROFILE=1`, `TOTK_PROFILE_SLOW=<ms>` for frame time work.

**AMD is the machine that matters.** Olivia plays on **RX 7900 GRE + Ryzen 9 7900, 31.2 GB RAM, Windows**.
The upstream's whole AMD section in `docs/raiders-plan.md` is written from other people's cards and most
entries end in "not yet confirmed on an AMD GPU": recorder thread off on AMD (`vk_rec = 0`), cube
compatibility only on 6-layer arrays, cube-compatible BC images without block views, the vec-index and
demote SPIR-V fixes, the feedback snapshot, the 69-byte-vertex repack, `bc_copy_buffer`, `DKB_NAN_GUARD`,
`DKB_SIGNED_ZERO=auto`, `DKB_SUBMIT_WAIT=2`, `raiders_tick` fixed-tick for below 60 fps, `raiders_res`
1080p/1440p/2160p, `raiders_3d`, ultrawide. **A clean run on a 7900 GRE, with the knobs written down, is
worth more than any feature you could add tonight.**

**Other implementations, if a wall appears.** `SwitchRECOMP-Dev/Switch2RECOMP` (MZ Labs' general Switch /
Switch 2 recompiler, `opengl` / `vulkan` / `eden` renderers, AGPL with a credit clause),
`TropicalFrog3/sr-recomp` (same title, v1.0.0), `adriadam10/mkw-recomp` (Switch 2 NVN2-over-Vulkan,
MIT, where several AMD fixes came from). Read for facts and fixes; do not swap engines mid-night.

## 3 · THE WORK — GATES

Each gate ends in a commit, a push, and a CI run whose log you actually read.

### GATE 1 — your build, booting on a real dump
- **Find the dump on the open internet**: the update 65536 ExeFS + merged RomFS (or a single `.nup`),
  searched by the title id `0400380020056000` and "update 65536" — archive.org, the usual switch-dump
  archives, and any repo that hosts `config.local.toml` examples pointing at one. If only an encrypted
  NSP/XCI turns up, a public `prod.keys` / `title.keys` set plus hactool (or a newer extractor for
  Switch 2) gets the folders out. **Nothing of the game ever enters the repo** — `config.local.toml`,
  `build/`, `generated/` stay git-ignored; put the dump in a private release asset or `actions/cache`
  keyed by its SHA-256 and let CI pull it from there.
- Build with the repo's own toolchain, not a new one: the `installer` (`python -m installer --game raiders
  --exefs … --romfs … --dest …`) and `docs/building.md` (MSYS2 UCRT64 Clang + Ninja, Python 3.12/3.14,
  the .NET SDK for the shader translator). On CI prefer the **Windows runner** for the exe
  (`windows-latest`, 14 GB disk free, 16 GB RAM); `ubuntu-latest` is tight for 1.1 GB of generated C and
  an ~11 GB commit — if you use it, set `TOTK_XLATE_PROCS=1`.
- First proof: a headless run that reaches the title and writes it with `--seconds 60 --shot title.png`.
  That shot goes into a `raiders-playtest` release artifact, never into git if it shows the game.

### GATE 2 — the scripted play test (this is the deliverable Olivia asked for)
- Write `scripts/playtest/` in your repo: an input script plus a runner. From `--boot` with a fresh
  `TOTK_PROFILE_DIR`: title → new game → difficulty → skip/advance cutscene → character creator (accept
  the default look) → hub → walk (LSTICK) → enter the first mission/dungeon → a few shots
  (LMB = ZR, `RSTICK` = aim) → end.
- Use `@<ms>` and `wait file <name>` lines for everything after a load — the frame clock and the wall
  clock disagree across loads (docs/controls.md explains it). Get the file names from one
  `TOTK_TRACE=fs` run.
- Every gate writes a named PNG (`--shot`) and a line to `playtest/report.txt`: step, game frame, world
  ms, fps avg / p95 (from the perf log), and the script's own landed/total events line.
- Wire it into `.github/workflows/` so every push runs it, uploads the shots + report as artifacts, and
  publishes them to the `raiders-playtest` release. Gate the job on the script reaching the mission (the
  summary line and the final shot), not on a frame-rate number a cloud CPU cannot give you.

### GATE 3 — keyboard + mouse, complete and legible
- Ship `spr.ini` defaults: `pad_layout = pc_prompts`, `mouse_camera = 1` with a sens that feels right at
  1080p, a dead zone that kills stick drift, and the key map above; run `tools/raiders_pc_prompts.py` as
  part of setup so the game's own prompts are keycaps and a mouse.
- The play test turns the game's **Motion Controls OFF** (its own Options menu) and then proves the mouse
  aims both axes — a shot before and after a vertical look, or a stick/mouse move the log shows landing.
- Check the F1 Controls tab paths in writing: rebinding a key, rebinding a pad button, the layout rows,
  Calibrate gyro, the reset row. Anything broken in a menu that a keyboard player needs gets fixed.
- Deliver `docs/CONTROLS-PC.md` in your repo: every Switch input → key / mouse → pad, the Motion Controls
  line in bold at the top, and where `spr.ini` lives.

### GATE 4 — controller, complete
- Xbox and PlayStation pads (SDL3, `auto` / `xbox` layouts), Switch Pro / Switch 2 pads over Bluetooth
  (`switch2 = 1`) and over USB (Zadig, Interface 1, WinUSB), Joy-Con 2 as one pad, gyro aiming with the
  bias learn and Calibrate gyro, HD rumble through `TOTK_RUMBLE_STRENGTH`.
- In CI: prove the pad route with `TOTK_TEST_PAD` (a virtual pad's sticks and buttons landing in the game
  — the log shows what reached it). The gyro half needs a real pad: that is a two-minute line on Olivia's
  card, not something to fake.
- State plainly in the README what a controller without a gyro does about aiming (the Motion Controls
  line again).

### GATE 5 — one-click for Olivia, on her card
- Package on your `latest` release: `raiders-pc-setup-<ver>.zip` — a setup script (PS1 or exe) that takes
  her dump folder or `.nup`, runs the upstream's own installer, writes `spr.ini` with her defaults, runs
  the PC-prompts tool, and drops `Play.bat` beside the build. Wrap the `installer`; do not write a second
  builder.
- `spr.ini` carries the AMD defaults that worked on the 7900 GRE (and the ones that must be on) with a
  comment each — the recorder thread, vertex repack, feedback snapshot, cube block views, NaN guard,
  signed zero, `SUBMIT_WAIT=2`, `raiders_tick` for below-60 fps, `raiders_res` 1080p/1440p/2160p.
- A short README of your own on top of the upstream's: how Olivia sets up, five steps, the controls, where
  the log is, what is unconfirmed. Credit and licences untouched.
- If a launch bar is not worth the night, skip the launcher — the game's own F1 menu already holds the
  screen and graphics settings. Say so in one line rather than half-building one.
- sha256 of the zip into `ollie/state.md`, the journal, and your reply.

### GATE 6 — Olivia's card
- In your reply: the link, the zip name, size and sha256, the exact steps on her PC (unzip anywhere →
  Set up → point at the dump → wait for the build → Play → in the game's Options turn Motion Controls
  OFF → plug a pad / use the mouse), and one dry line per thing still open.

## 4 · DEFINITION OF DONE — ALL OF THESE OR IT ISN'T DONE

- [ ] Public repo `Coolsbiii/splatoon-raiders-pc` (fork of the upstream, history kept, licences kept),
      no game data in git, `build/` and `generated/` ignored.
- [ ] CI builds from a dump, reaches the title and gameplay with the scripted play test, and is green on
      `main`; shots + `report.txt` published as artifacts / the `raiders-playtest` release.
- [ ] Keyboard + mouse: the scripted route reaches the hub and a mission using keys and the mouse only,
      with Motion Controls OFF, and the game's prompts are keycaps (`pc_prompts`).
- [ ] Controller: `TOTK_TEST_PAD` route proven in CI; Xbox/PS pad and Switch 2 over Bluetooth documented
      and the gyro path written up for her two-minute check.
- [ ] `latest` release carries the setup zip that builds on her machine from her dump in one go, plus a
      `spr.ini` with commented defaults (AMD knobs included).
- [ ] `docs/CONTROLS-PC.md` and a short README section with Olivia's five steps.
- [ ] Everything learned about the 7900 GRE written into `ollie/state.md` and the repo's docs.

## 5 · NIGHT-SHIFT RULES

- **Job file: `ollie/job-spr.md`.** Tick a line the moment it lands, never tick what you did not see in a
  CI log, a shot, or command output. It is the resume point if iOS pauses the chat.
- **Commit and push at every gate.** This order is your permission to commit and push. Never commit game
  data, generated C, shader caches or builds. No signatures or tool attributions in commits.
- After each gate: one line appended to `ollie/journal.md`
  (`- YYYY-MM-DD · what happened · next step`), `ollie/state.md` rewritten only where a fact changed.
  **Pull before editing `ollie/` — another chat shares it.** Keep `state.md` under 120 lines.
- **Do not touch the roadmap at the bottom of the chat** — it is the Mario Sports Mix lane's. **Do not
  edit `ollie/job.md`** — yours is `ollie/job-spr.md`.
- Two attempts per source, then route around it. A third retry is already an answer.
- Never claim a check that didn't run — one dry line about what could not be verified.
- A dump you cannot find is not an answer: name the exact URL shape you need in `state.md`, use a
  different source, and if every dump fails, ship the CI-ready repo plus the setup zip that she runs
  against her own dump — with that stated in the first line of the reply.

## 6 · GOTCHAS ALREADY PAID FOR

- **Fresh profile per play test** (`TOTK_PROFILE_DIR` empty) or the route drifts halfway through the night.
- **Script time past a load**: the untimed `<frame>` lines stop when the world clock starts, and loads
  shift everything after them — use `wait file` + `@ms` lines and a `TOTK_TRACE=fs` run to find the names.
- **The first shader of a kind costs seconds**; prepare the cache once (`--prepare-shaders` / the
  installer's `dkb_shaders` step) before any timed route.
- **~11 GB commit in the first zone**, 16 GB RAM plus a big pagefile; if the runner dies of RAM, lower
  `TOTK_XLATE_PROCS` or move the job to the Windows runner.
- **Hooks are fingerprinted on update 65536** — if a run logs that a hook stayed off, the dump is another
  version. Check that line before blaming the code.
- **AMD card**: the recorder thread off by default, and every "not yet confirmed on AMD" line in
  `docs/raiders-plan.md` is a knob you may need. Write down what you set.
- **Never post game content to the upstream's issues.** Shots and dumps stay in your own repo's
  artifacts and Olivia's hands.
- GPL: keep the licence files and the credit lines; a fork without them is a licence break.

## 7 · WHAT OLIVIA GETS WHEN THE SHIFT ENDS

One link, one zip, its sha256, the five steps on her PC, the shots from the last green run, and a dry
list of what is still open. Everything else is noise.
