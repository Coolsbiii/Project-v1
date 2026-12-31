# ORDER — SUPER MARIO GALAXY 2 (NINTENDO SWITCH), NATIVE ON WINDOWS PC, FULL SEND, ALL NIGHT

You are the night cook on one order and you do not stop until the last line is ticked or the allowance
runs dry. Finish a line, tick it in `ollie/job-smg2.md`, commit, push, start the next. No "shall I", no
stopping on a plan, no half-way summary.

## 0 · THE ORDER, ONE SENTENCE

Super Mario Galaxy 2 (Nintendo Switch release, title `0100FD8022DAA000`, update 1.3.1) running as a native
Windows program on Olivia's PC — on top of `Lucas-blip-png/smg2-pc-recomp` (branch `galaxy`, "Galaxy Recomp",
which already boots to the title, plays the storybook prologue and reaches Sky Station Galaxy on an NVIDIA
card) — proven by a CI play test from power-on into Sky Station Galaxy with screenshots, made clean on her
**RX 7900 GRE** with every knob written down, delivered as one zip on a public `latest` release that builds
from her own dump and plays.

## 1 · FIRST FIVE MINUTES, BEFORE ANYTHING ELSE

1. Read `ollie/state.md`. Read this order end to end. Create `ollie/job-smg2.md` now, from the gates below
   as `- [ ]` lines — it is the resume point if iOS pauses the chat.
2. **Clone the base FIRST, while Olivia is still awake to tap Allow:** `clone_repository`
   `https://github.com/Lucas-blip-png/smg2-pc-recomp` into this project (`placement` `in_this_project`, name
   `super-mario-galaxy-2-pc`), then make sure the work branch is **`galaxy`** (`git_branch` switch `galaxy` —
   the repo's default branch is `galaxy`; if the clone lands on another, switch). Everything else needs that
   clone, so ask for it in your first round.
3. Read the upstream's own docs in the clone before writing anything: `README.md`, `docs/galaxy-plan.md`
   (the whole plan and every finding with numbers — it is the engineering log), `docs/architecture.md`,
   `docs/controls.md`, `docs/building.md`, `docs/installer.md`, `docs/testing.md`, `CONTRIBUTING.md` (its hard
   rule: **nothing that came out of the game goes into the repo** — run `python tools/check_content.py --staged`
   before every commit; CI runs the same check).
4. Make it your repo: create a public GitHub repo under Coolsbiii, e.g. `super-mario-galaxy-2-pc` (`github_repo`
   action `create`, `visibility` `public` — private repos are billing-blocked on this account, public Actions
   minutes are free). Keep the upstream's history and **keep `LICENSE`, `LICENSE-MIT`, `THIRD_PARTY_NOTICES.md`
   and the credit to DKB Recomp / TotK Recomp / Lucas-blip-png exactly as they are** — this is a GPL-3.0-or-later
   fork and the credit is part of the licence.
5. Start the first CI run before you write one line of game-specific code. A red run with a real error beats
   an hour of reading.

## 2 · GROUND TRUTH — DO NOT RE-RESEARCH WHAT IS ALREADY KNOWN

**The game.** *Super Mario Galaxy 2*, Nintendo Switch, from the 2025 *Super Mario Galaxy + Super Mario Galaxy 2*
release. Title id `0100FD8022DAA000` (application 70010000104192; the bundle entry 70070000030770 is not the
dump you want). The pinned version is **update 1.3.1**; `tools/data/expected-smg2v131.json` holds its ExeFS
hashes and the base RomFS shape (6,751 files, 2,750,881,700 bytes). An update **1.4.0** exists and upstream
refuses it by hash (issue #81).

**What the Switch release is** (read `docs/galaxy-plan.md` "What the game is"): the code is **native ARM64** —
Nintendo statified the Wii code at build time (`hagi.config`: `Cpu.Jit=false`, `Cpu.Statifier=true`), no
PowerPC at run time. **Hagi**, the Wii layer around it (GX through "VirtualFlipper", DSP HLE, DI/AI/PE/PI),
draws with Vulkan and ships its shaders as SPIR-V. So the port forwards the game's own **99 `vk*` imports** to
the host driver (`runtime/vk_guest.c`) instead of implementing a graphics API. `main`: text 7,235,600 bytes,
bss 2,813,645,896 bytes; 471 imports (251 `nn::`, 99 `vk*`, 15 `movie::`, 2 `nv::`, 71 libc, 33 libc++). The
RomFS has no movie files; saves are `MarioGalaxy/GameData.bin` through the host save; the Wii pointer shows
while R is held and the mouse moves it when no pad gyro exists.

**The base project.** `Lucas-blip-png/smg2-pc-recomp` (`galaxy`), GPL-3.0-or-later, built on
`Lucas-blip-png/dkb-pc-recomp` (`bananza` 2c63badc) which is built on `valentderah/totk-pc-recomp` 0.2.8.
Latest release **v0.1.4** (2026-12-23): `Galaxy-Setup-0.1.4+7c2caa8f-windows-x64.zip` (121,929,722 B),
`Galaxy-Launcher.exe`, a Linux AppImage, a macOS zip. Lift of update 1.3.1's `main`+`sdk`+`subsdk2`:
46,564 + 39,761 + 58 functions, 248 MB of C in 38 s, **0 unsupported instructions**; installer build ~106-128 s,
2.7 GB installed, process commits ~5.1 GB.
**Where it stands:** title screen → new-file menu (Assist / Normal) → storybook prologue (2D and 3D parts) →
**Sky Station Galaxy playable full screen**, 60.0 fps mean on a Ryzen 7 5700X + RTX 5060 Ti 8 GB, 0 Vulkan
validation errors, sound through AudioOut, saves create/save/reload, keyboard + controller, Wii pointer, F1
menu + perf overlay, RomFS mods, installer and RecompLauncher entry. **Open upstream:** the rest of the game
untested; **AMD and Intel untested — RecompLauncher reports show graphical glitches on an RX 7900 XT and a
Radeon 780M**; rare 35-55 fps stretches in about one run in four (the game's own CPU time); no
render-resolution option; update 1.4.0 refused.

**Olivia's machine is AMD.** RX 7900 GRE + Ryzen 9 7900, 31.2 GB RAM, Windows. The upstream has one NVIDIA
machine. **A clean run on her 7900 GRE, with the knobs that did it written down, is worth more than any
feature you could add tonight.**

**Automation surface — this is how you prove it** (read `docs/controls.md` and `docs/testing.md` whole, they
are the spec):
- `GALAXY_INPUT_SCRIPT=<file>` replays presses: `<frame> <button> [hold]`, `@<ms> <button> [hold_ms]`,
  `<frame|@ms> LSTICK|RSTICK x y [hold]`, `wait file <name> [timeout_ms]`, `wait world`, `MARK <label>`.
  Every event logs as it lands; a summary line gives landed/total (`input: script done at frame N: L of M
  events landed`). A **spin needs Y held about 20 frames** — the default 4-frame press does not spin.
- `GALAXY_INPUT=none` (real input off, scripts still run); `GALAXY_INPUT_RECORD=<file>` records the merged
  input in the same format and writes a scenario folder; `GALAXY_TEST_PAD=<lx>,<ly>,<rx>,<ry>` attaches a
  virtual pad; `GALAXY_LIVE_INPUT=<file>` drives player 1 from a rewriting file.
- `GALAXY_TRACE=fs` logs every file open with the world clock (that is where your `wait file` names come from);
  `GALAXY_TRACE=perf`; `GALAXY_PROFILE_DIR=<empty folder>` for a fresh profile per run; `--seconds S`.
- `GALAXY_MOUSE_SENS`, `GALAXY_STICK_DEADZONE`, `GALAXY_TRIGGER_THRESHOLD`, `GALAXY_PAD_LAYOUT`; any setting
  can live in `galaxy.ini` next to `galaxy.exe` (the environment overrides the file).

**The dump on the open internet.** No archive.org item turned up on 2026-12-31 by title search — search by the
title id string `0100FD8022DAA000` and by the usual Switch dump names (NSP / XCI) on archive.org and the
Switch dump archives. The build wants the **ExeFS of update 1.3.1** and the **RomFS merged with it**, as
folders (`exefs` + `romfs`; the installer reads folders). If only an encrypted NSP/XCI turns up, a public
prod.keys/title.keys set plus hactool gets the folders out (the old `tools/extract.py` left with the TotK
cleanup). If the dump sits in a huge archive.org zip, **copy the HTTP-range reader from
`splatoon-raiders-pc/scripts/ci/fetch_dump.py`** — never pull tens of GB whole; verify the ExeFS SHA-256
against `tools/data/expected-smg2v131.json` before anything else. **Nothing of the game ever enters git:**
`config.local.toml`, `build/`, `generated/` stay ignored; keep the dump in a private release asset or
`actions/cache` keyed by its SHA-256 and let CI restore it from there.

**If no usable dump turns up (or the lift blocks) by hour six — the fallback that still wakes Olivia to a
game.** The Wii original (Super Mario Galaxy 2, `SB4E01`, USA, 60 Hz) on the proven `wii-recomp` lane: copy
the `mario-kart-wii-pc/` template (game.json with the archive.org USA disc URL + size + SHA-1, runtime
`b4ffa87a4efb188340b9a4d87008ef670b576adc`, `scripts/setup-linux.sh`, launcher, saves, HD loader,
`build.yml` smoke), reach the title and a level in CI, ship the Windows zip, write `ollie/state.md`, and say
which version she got in the first line of the reply. The Switch remaster stays the order; the Wii disc is the
night's insurance.

## 3 · THE WORK — GATES

Each gate ends in a commit, a push, and a CI run whose log you actually read.

### GATE 1 — your build, from your dump, boots to the title (CI)
- CI on `windows-latest` (14 GB disk, 16 GB RAM; respect `tools/build_game.py`'s own memory budget — 768 MiB
  a job within 80 % of RAM; a 5.1 GB commit plus the compile needs the headroom) and the Linux job as
  upstream runs it.
- **Headless software Vulkan on a GitHub Windows runner: the loader is elevated and ignores
  `VK_ICD_FILENAMES` / `VK_DRIVER_FILES`.** Write your own ICD manifest with an absolute `library_path` to
  Mesa's `vulkan_lvp.dll` (statically linked release-mingw build is the one that worked) and register it
  under `HKLM\SOFTWARE\Khronos\Vulkan\Drivers`; prove a 1.3 device with a tiny hostcheck before the dump step.
  The exact fix, with the proof program, is in `splatoon-raiders-pc` and in `ollie/state.md` — copy it, do
  not rediscover it. If a `msys2/setup-msys2` step is needed, `release: false` installs into `C:\msys64`.
- First proof: a headless run that reaches the title and writes a shot. Read the build line at the top of the
  log (version + commit) — if hooks stayed off, the dump is another version than the pins.
- If only **1.4.0** turns up: find 1.3.1 (preferred, pins exist). If 1.4.0 is the only dump in reach, that is
  its own gate: write `tools/data/expected-smg2v140.json` with `tools/game_expected.py`, lift with
  `recomp/gen.py` on a new target, re-find the spin-wait gates (the 42 gates in `recomp/patches-smg2v131.txt`
  are 1.3.1 addresses — `GALAXY_STALL_DUMP` and the stall watchdog name who is spinning), re-run
  `--probe-services`, `--probe-loader`, `--probe-ipc`, and write every number into `docs/galaxy-plan.md`.

### GATE 2 — the scripted play test: boot to Sky Station (this is the deliverable)
- Write `scripts/playtest/` in your repo: a `GALAXY_INPUT_SCRIPT` plus a runner that starts from power-on
  with a fresh `GALAXY_PROFILE_DIR`: title → A on the title → file select → new file (D-pad right + A,
  "create a new file?" → Yes → icon) → Normal mode → storybook prologue (spin = Y held ~20 frames where the
  prologue asks) → Bowser's attack → Sky Station Galaxy → walk, spin, collect (a coin/star count on the HUD
  is the proof) → stop with `--seconds` and a final shot.
- Use `wait file <name>` lines for every load after the first: get the names and times from one
  `GALAXY_TRACE=fs` run. Untimed `<frame>` lines stop when the world clock starts — the docs say it plainly.
- Every gate writes a named PNG and a line to `playtest/report.txt`: step, frame, world ms, fps avg/p95 from
  the perf log, and the script's landed/total line. Shots are game content: artifacts and the `playtest`
  release, never git.
- Wire it into `.github/workflows/` so every push runs it, uploads shots + report as artifacts, and publishes
  them to a `playtest` release. Gate the job on the route reaching Sky Station (summary line + final shot),
  not on a frame rate a cloud CPU cannot give you.

### GATE 3 — keyboard + mouse, every screen, and the pointer
- The input map is already in `runtime/input_map.c` (the full table is `docs/controls.md`). Ship `galaxy.ini`
  defaults that fit 1080p: mouse sens, stick dead zone, trigger threshold, `pad_layout = auto`. Prove the
  whole route is drivable with keys and mouse only (`GALAXY_INPUT=none` + the script, plus one run with
  `GALAXY_LIVE_INPUT` to show the same keys through the live path).
- The pointer: hold R shows it; with no pad gyro the mouse moves it. Prove a cursor move with the mouse in the
  play test — a shot before and after, and the log line of the input landing.
- Check every F1 row a keyboard player needs (Controls tabs, rebinding, controller device, gyro calibration,
  reset) and fix what is broken for Galaxy.
- Deliver `docs/CONTROLS-PC.md` in your repo: every Switch input → key/mouse → pad, the spin line (Y held
  ~20 frames), the pointer line (hold R, mouse moves it), where `galaxy.ini` and `galaxy.log` live.

### GATE 4 — controller, complete
- Xbox and PlayStation pads (`pad_layout = auto|xbox`), Switch Pro / Joy-Con, Switch 2 controllers over
  Bluetooth (`switch2 = 1`) and over USB (libusb + WinUSB on Interface 1, Zadig once per controller —
  `docs/controls.md` has the whole path), rumble rows, HD rumble notes, and **Calibrate gyro** in F1.
- In CI prove the pad route with `GALAXY_TEST_PAD` + `GALAXY_INPUT_RECORD` showing the pad's input reaching
  the game. The gyro half needs a real pad: write it as a two-minute check for Olivia's card, never fake it.
- State plainly what a gyro-less pad does about the pointer, and that Co-Star mode is untested upstream.

### GATE 5 — one-click for Olivia, on her card
- Package on your `latest` release: `galaxy2-pc-setup-<ver>.zip` — a setup script (PS1 or exe) that takes her
  dump folder (`exefs/` + `romfs/` of update 1.3.1, or a folder holding them), runs the upstream's own
  installer (`Galaxy-Setup` / `tools/build_game.py` — wrap it, never write a second builder), writes
  `galaxy.ini` with the AMD defaults that worked on the 7900 GRE (a comment on each line), and drops
  `Play.bat` beside the build.
- Write `docs/AMD-7900GRE.md`: every knob you touched, why, and the measured effect (glitches gone, fps,
  validation errors). That file is the gold of the night.
- A short README of your own on top of the upstream's: five steps on her PC, the controls, where the log is,
  what is unconfirmed. Credits and licences untouched.
- sha256 of the zip into `ollie/state.md`, the journal, and your reply.

### GATE 6 — Olivia's card
- In your reply: the link, the zip's name, size and sha256, the exact steps on her PC (unzip anywhere → Set
  up → point at her dump → wait for the build → Play), and one dry line per thing still open.

## 4 · DEFINITION OF DONE — ALL OF THESE OR IT ISN'T DONE

- [ ] Public repo `Coolsbiii/super-mario-galaxy-2-pc` (fork of `Lucas-blip-png/smg2-pc-recomp`, branch
      `galaxy`, history and licences kept), no game data in git, `build/` and `generated/` ignored,
      `tools/check_content.py` green in CI.
- [ ] CI builds from the dump (pinned by ExeFS SHA-256), reaches Sky Station Galaxy with the scripted play
      test, and is green; shots + `report.txt` published on the `playtest` release.
- [ ] Keyboard + mouse route proven end to end; pointer proven with the mouse; `docs/CONTROLS-PC.md` written.
- [ ] Pad route proven in CI (`GALAXY_TEST_PAD` + record); pads and Switch 2 documented; gyro check written
      for her card.
- [ ] `latest` carries the setup zip that builds on her PC from her dump in one go + a commented `galaxy.ini`;
      AMD notes in `docs/AMD-7900GRE.md`.
- [ ] Everything learned written into `ollie/state.md` (facts, gotchas, what her 7900 GRE does, which dump
      worked).
- [ ] If the Switch dump never turned up: the Wii `SB4E01` port shipped on the `mario-kart-wii-pc/` rules
      (disc pinned in `game.json`, CI smoke reaching a level, Windows zip on `latest`), and the reply says so
      in line one.

## 5 · NIGHT-SHIFT RULES

- **Job file: `ollie/job-smg2.md`.** Tick a line the moment it lands, never tick what you did not see in a CI
  log, a shot, or command output. It is the resume point if iOS pauses the chat — read it first thing on any
  resume.
- **Commit and push at every gate.** This order is your permission to commit and push. Never commit game
  data, generated C or builds. No signatures or tool attributions in commits.
- After each gate: one line appended to `ollie/journal.md` (`- YYYY-MM-DD · what happened · next step`),
  `ollie/state.md` rewritten only where a fact changed. **Pull before editing `ollie/` — another chat shares
  it.** Keep `state.md` under 120 lines; drop the least useful line before adding one.
- **Do not touch the roadmap at the bottom of the chat** — it is the Mario Sports Mix lane's. **Do not edit
  `ollie/job.md`** — yours is `ollie/job-smg2.md`.
- Two attempts per source, then route around it. A third retry is already an answer.
- Never claim a check that didn't run — one dry line about what could not be verified.
- A dump you cannot find is not an answer: name the exact URL shape you need in `ollie/state.md`, use another
  source, and if every dump fails ship the fallback branch above — with that stated in the first line of the
  reply.

## 6 · GOTCHAS ALREADY PAID FOR

- **Elevated Vulkan on GitHub Windows runners ignores `VK_ICD_FILENAMES` / `VK_DRIVER_FILES`** — register your
  own ICD manifest under `HKLM\SOFTWARE\Khronos\Vulkan\Drivers`; the loader's debug output only scans the
  registry. A hostcheck that prints the Vulkan 1.3 device is the proof step.
- **`msys2/setup-msys2` installs its own MSYS2 in the runner temp by default** — `release: false` puts
  packages into `C:\msys64`, which is where the build scripts look.
- **Fresh `GALAXY_PROFILE_DIR` per play test** or the route drifts halfway through the night.
- **Script time past a load**: the untimed `<frame>` lines stop when the world clock starts, and loads shift
  everything after them — `wait file` + `@ms` lines, names from a `GALAXY_TRACE=fs` run.
- **A spin is Y held ~20 frames.** A 4-frame tap does nothing.
- **`check_content.py` gates commits** — a screenshot or an extracted asset in a commit fails the build.
- **Memory**: the process commits ~5.1 GB; the Windows runner has 16 GB — keep the compile's own job budget
  and do not run the play test beside the compile.
- **AMD is untested upstream** — an RX 7900 XT report already shows glitches. Run on her card, log with
  validation on when something is wrong, write the knobs down.
- **Update 1.4.0 is refused by hash** — check the dump version before blaming the code.
- **Never post game content to the upstream's issues.** Shots and dumps stay in your own repo's artifacts and
  Olivia's hands.
- GPL: keep the licence files and credit lines; a fork without them is a licence break.

## 7 · WHAT OLIVIA GETS WHEN THE SHIFT ENDS

One link, one zip, its sha256, the five steps on her PC, the shots from the last green run, the AMD notes
file, and a dry list of what is still open. Everything else is noise.
