# ORDER — SUPER MARIO GALAXY (NINTENDO SWITCH), NATIVE ON WINDOWS PC, FULL SEND, ALL NIGHT

You are the night cook on one order and you do not stop until the last line is ticked or the allowance
runs dry. Finish a line, tick it in `ollie/job-smg1.md`, commit, push, start the next. No "shall I", no
stopping on a plan, no half-way summary.

## 0 · THE ORDER, ONE SENTENCE

Super Mario Galaxy (Nintendo Switch release, title `010099C022B96000`) running as a native Windows program on
Olivia's PC — lifted and stood up on the chassis of `Lucas-blip-png/smg2-pc-recomp` (branch `galaxy`, "Galaxy
Recomp", the static recompilation of its sibling Galaxy 2 from the same 2025 Switch release, already playable
into Sky Station Galaxy) — proven by a CI play test from power-on into a real level with screenshots, made
clean on her **RX 7900 GRE**, delivered as one zip on a public `latest` release that builds from her own dump
and plays.

## 1 · FIRST FIVE MINUTES, BEFORE ANYTHING ELSE

1. Read `ollie/state.md`. Read this order end to end. Create `ollie/job-smg1.md` now, from the gates below
   as `- [ ]` lines — it is the resume point if iOS pauses the chat.
2. **Clone the base FIRST, while Olivia is still awake to tap Allow:** `clone_repository`
   `https://github.com/Lucas-blip-png/smg2-pc-recomp` into this project (`placement` `in_this_project`, name
   `super-mario-galaxy-pc`), then make sure the work branch is **`galaxy`** (`git_branch` switch `galaxy`).
   Everything else needs that clone, so ask for it in your first round.
3. Read the upstream's own docs in the clone before writing anything: `README.md`, `docs/galaxy-plan.md`
   (the engineering log, every finding with numbers — the same recipe you are about to run on Galaxy 1),
   `docs/architecture.md`, `docs/controls.md`, `docs/building.md`, `docs/installer.md`, `docs/testing.md`,
   `CONTRIBUTING.md` (hard rule: **nothing that came out of the game goes into the repo** —
   `python tools/check_content.py --staged` before every commit).
4. Make it your repo: create a public GitHub repo under Coolsbiii, e.g. `super-mario-galaxy-pc` (`github_repo`
   action `create`, `visibility` `public` — private repos are billing-blocked on this account, public Actions
   minutes are free). Keep the upstream's history and **keep `LICENSE`, `LICENSE-MIT`, `THIRD_PARTY_NOTICES.md`
   and the credit to DKB Recomp / TotK Recomp / Lucas-blip-png exactly as they are** — GPL-3.0-or-later, the
   credit is part of the licence.
5. Start the first CI run before you write one line of game-specific code.

## 2 · GROUND TRUTH — DO NOT RE-RESEARCH WHAT IS ALREADY KNOWN

**The game.** *Super Mario Galaxy*, Nintendo Switch, from the 2025 *Super Mario Galaxy + Super Mario Galaxy 2*
release. Title id **`010099C022B96000`** (application 70010000104187; the bundle entry 70070000030770 is not
the dump you want). **No static recompilation of it exists** (searched GitHub 2026-12-31: only Wii-recomp
experiments). The Switch release's own update version number is yours to confirm from the dump — its sibling
Galaxy 2 is pinned on **update 1.3.1** (and 1.4.0 exists now); assume the same 1.3.x family, take the latest
complete update you can get, and pin whatever you actually build from by hash.

**What the Switch release is** (same recipe the sibling proved, read `docs/galaxy-plan.md` "What the game
is"): the game's code is **native ARM64** — Nintendo statified the Wii code at build time (`hagi.config`:
`Cpu.Jit=false`, `Cpu.Statifier=true`); **Hagi**, the Wii layer around it (GX through "VirtualFlipper", DSP
HLE, DI/AI/PE/PI), draws with Vulkan and ships SPIR-V; the port forwards the game's own `vk*` imports to the
host driver (`runtime/vk_guest.c`). Galaxy 1 and Galaxy 2 share an engine — Galaxy 2 was built on Galaxy 1's
code, and this 2025 release ships both as one family — so the DKB lifter, the Horizon host, the forwarded
Vulkan path, the audio, the saves and the input layer should carry over with a new lift and a new pin, not a
new port.

**The base project.** `Lucas-blip-png/smg2-pc-recomp` (`galaxy`), GPL-3.0-or-later, built on
`Lucas-blip-png/dkb-pc-recomp` (`bananza` 2c63badc) ← `valentderah/totk-pc-recomp` 0.2.8. It already does:
ARM64 lifter (`recomp/gen.py --modules main,subsdk2,sdk --patches recomp/patches-smg2v131.txt`), Horizon host
with the 2.8 GB bss, 99 `vk*` forwarded thunks and the virtual swapchain with layer crop, AudioOut HLE,
saves, keyboard/controller + Wii pointer (hold R, mouse), F1 menu, perf overlay, installer, RecompLauncher
entry. It knows **only Galaxy 2's update 1.3.1**: `tools/data/expected-smg2v131.json` pins it, and another
version is refused by hash. Latest release v0.1.4 (2026-12-23).

**What tonight's port actually is.** Re-target the chassis: a new pin file for Galaxy 1, a lift of its
`main`+`sdk`+`subsdk2`, its own spin-wait gates, whatever `nn::` services it asks for that Galaxy 2 did not,
its own save file name and pointer/button behaviour, then CI + controls + a zip. **Expect the first boot to
stop at the first unproven call — that is the night's normal weather, not a wall.** The recipe is in the
upstream's own plan doc; follow it gate by gate.

**Automation surface — this is how you prove it** (read `docs/controls.md` and `docs/testing.md` whole):
- `GALAXY_INPUT_SCRIPT=<file>` replays presses: `<frame> <button> [hold]`, `@<ms> <button> [hold_ms]`,
  `<frame|@ms> LSTICK|RSTICK x y [hold]`, `wait file <name> [timeout_ms]`, `wait world`, `MARK <label>`.
  Every event logs as it lands; a summary line gives landed/total. **A spin needs the button held about 20
  frames**, the default 4-frame press does nothing.
- `GALAXY_INPUT=none`; `GALAXY_INPUT_RECORD=<file>` (records merged input + writes a scenario folder);
  `GALAXY_TEST_PAD=<lx>,<ly>,<rx>,<ry>`; `GALAXY_LIVE_INPUT=<file>`; `GALAXY_TRACE=fs` (every file open with
  the world clock — that is where `wait file` names come from); `GALAXY_TRACE=perf`;
  `GALAXY_PROFILE_DIR=<empty folder>`; `--seconds S`.
- `GALAXY_STALL_DUMP` (armed by the guest presents) and the stall watchdog: when a thread spins, they name
  who holds each core — that is how the spin-wait gates get found and written into the patches file.
- Settings live in `galaxy.ini` next to the exe; the environment overrides the file.

**The dump on the open internet.** No archive.org item turned up on 2026-12-31 by title search — search by the
title id string `010099C022B96000` and by the usual Switch dump names (NSP / XCI) on archive.org and the
Switch dump archives. The build wants **ExeFS** and **RomFS** (base merged with the update) as folders; an
encrypted NSP/XCI comes apart with public prod.keys/title.keys + hactool. If the dump sits in a huge
archive.org zip, **copy the HTTP-range reader from `splatoon-raiders-pc/scripts/ci/fetch_dump.py`** — never
pull tens of GB whole. **Nothing of the game ever enters git:** `config.local.toml`, `build/`, `generated/`
stay ignored; keep the dump in a private release asset or `actions/cache` keyed by SHA-256 and let CI restore
it from there.

**If no usable dump turns up (or the lift blocks) by hour six — the fallback that still wakes Olivia to a
game.** The Wii original (Super Mario Galaxy, `RMGE01`, USA, 60 Hz) on the proven `wii-recomp` lane: copy the
`mario-kart-wii-pc/` template (game.json with archive.org USA disc URL + size + SHA-1, runtime
`b4ffa87a4efb188340b9a4d87008ef670b576adc`, `scripts/setup-linux.sh`, launcher, saves, HD loader, `build.yml`
smoke), reach the title and a level in CI, ship the Windows zip, write `ollie/state.md`, and say which
version she got in the first line of the reply. The Switch remaster stays the order; the Wii disc is the
night's insurance.

## 3 · THE WORK — GATES

Each gate ends in a commit, a push, and a CI run whose log you actually read.

### GATE 0 — census the dump (an hour, before any code)
- Get the dump; list its `exefs` modules and sizes; hash every module (that is the start of
  `tools/data/expected-smg1v<ver>.json` — `tools/game_expected.py` writes the file, point it at Galaxy 1).
- Census the imports of `main` (`readelf`-style symbol dump or the repo's own census tools): the `nn::` /
  `vk*` / `movie::` / libc sets against Galaxy 2's 471 (251 `nn::`, 99 `vk*`, 15 `movie::`, 2 `nv::`,
  71 libc, 33 libc++). Every `nn::` name Galaxy 1 asks for that the host has no override for is a stub that
  will stop with its own name at run time — list them before you run, so the first boot's stop is a known
  line and not a mystery.
- Lift with the DKB lifter and read the report: functions per module, unsupported instructions (Galaxy 2 had
  0 in 84,383 functions), bss size, the C's size on disk. Run the repo's lifter checks (diff-func,
  jumptables_check) as `docs/galaxy-plan.md` does — do not skip them because the sibling passed.
- Write the numbers into `docs/galaxy-plan.md` in your fork, under a new "Galaxy 1" heading, in the same
  shape as the sibling's F0/F1 entries.

### GATE 1 — your build, from your dump, boots to the title (CI)
- CI on `windows-latest` (14 GB disk, 16 GB RAM) and the Linux job the upstream runs. **Headless software
  Vulkan on a GitHub Windows runner: the loader is elevated and ignores `VK_ICD_FILENAMES` /
  `VK_DRIVER_FILES`** — write your own ICD manifest with an absolute `library_path` to Mesa's `vulkan_lvp.dll`
  and register it under `HKLM\SOFTWARE\Khronos\Vulkan\Drivers`; prove a 1.3 device with a tiny hostcheck
  before the dump step. The exact fix lives in `splatoon-raiders-pc` and `ollie/state.md` — copy it. If a
  `msys2/setup-msys2` step is needed, `release: false` installs into `C:\msys64`.
- First proof: a headless run that reaches the title and writes a shot. Every stop is a lead: an unresolved
  import (it stops with its name), a missing Horizon service, a `vn`/`nv`/`oe`/`account`/`hid`/`nfp`
  override (Galaxy 2's plan names the ones it needed — add Galaxy 1's to the same places), a spin-wait gate
  (the watchdog names the holder; write the gate into `recomp/patches-smg1v<ver>.txt` with a comment saying
  what wait it brakes), or a Vulkan call that needs a thunk fix (`runtime/vk_guest.c`, the same file the
  sibling fixed).
- Read the build line at the top of every log (version + commit); hooks that stay off mean a pin mismatch.

### GATE 2 — the scripted play test: boot into a real level (this is the deliverable)
- A `scripts/playtest/` in your repo in the sibling's shape: a `GALAXY_INPUT_SCRIPT` plus a runner from
  power-on with a fresh `GALAXY_PROFILE_DIR`: title → A → file select → new file (D-pad right + A, "create a
  new file?" → Yes → icon) → Normal/Assist mode → the opening (Peach's letter / the prologue the release puts
  there — find it with `GALAXY_TRACE=fs`, never guess) → **Good Egg Galaxy, Mario on the ground, a spin and a
  coin/star counted on the HUD** → stop with `--seconds` and a final shot.
- `wait file <name>` for every load after the first; names and times from one `GALAXY_TRACE=fs` run; the
  untimed `<frame>` lines stop when the world clock starts.
- Every gate writes a named PNG and a line to `playtest/report.txt`: step, frame, world ms, fps avg/p95, the
  script's landed/total line. Shots are game content: artifacts and the `playtest` release, never git.
- Wire it into `.github/workflows/` so every push runs it; gate the job on reaching Good Egg (summary line +
  final shot), not on a cloud frame rate.

### GATE 3 — keyboard + mouse, every screen, and the pointer
- Ship `galaxy.ini` defaults that fit 1080p (`pad_layout = auto`, mouse sens, stick dead zone, trigger
  threshold) and prove the whole route is drivable with keys and mouse only — the input map belongs to the
  shared input code, so what you are proving is the game, not the map. The game's own button prompts are
  Switch letters; state that plainly in the doc.
- The pointer: hold R shows it; with no pad gyro the mouse moves it. Prove a cursor move with the mouse in
  the play test — a shot before and after, and the input landing in the log. **Galaxy 1 is a pointer-heavy
  game (Star Bits, pulling stars, menus) — if the pointer does not work on a screen, that screen is not
  done.**
- Fix every F1 row a keyboard player needs (Controls tabs, rebinding, controller device, gyro calibration,
  reset) that is broken for Galaxy 1.
- Deliver `docs/CONTROLS-PC.md`: every Switch input → key/mouse → pad, the spin line, the pointer line,
  where `galaxy.ini` and `galaxy.log` live.

### GATE 4 — controller, complete
- Xbox and PlayStation pads (`pad_layout = auto|xbox`), Switch Pro / Joy-Con, Switch 2 controllers over
  Bluetooth (`switch2 = 1`) and over USB (libusb + WinUSB on Interface 1, Zadig once per controller),
  rumble rows, **Calibrate gyro** in F1.
- In CI prove the pad route with `GALAXY_TEST_PAD` + `GALAXY_INPUT_RECORD` showing the pad's input reaching
  the game. The gyro half is a two-minute check for Olivia's card, never fake it.
- State plainly what a gyro-less pad does about the pointer.

### GATE 5 — one-click for Olivia, and her card
- Package on your `latest` release: `galaxy1-pc-setup-<ver>.zip` — a setup script that takes her dump
  folder (`exefs/` + `romfs/`), runs the upstream's own installer wrapped (never a second builder), writes
  `galaxy.ini` with the AMD defaults that worked on the 7900 GRE (a comment each), and drops `Play.bat` beside
  the build.
- Write `docs/AMD-7900GRE.md`: every knob you touched, why, the measured effect. AMD is untested upstream
  (glitches reported on an RX 7900 XT and a Radeon 780M on Galaxy 2) — a clean run on her card is the gold.
- A short README of your own on top of the upstream's: five steps on her PC, the controls, where the log is,
  what is unconfirmed. Credits and licences untouched.
- In your reply: the link, the zip name, size and sha256, the exact steps on her PC, and one dry line per
  thing still open. sha256 of the zip into `ollie/state.md`, the journal, and the reply.

## 4 · DEFINITION OF DONE — ALL OF THESE OR IT ISN'T DONE

- [ ] Public repo `Coolsbiii/super-mario-galaxy-pc` (fork of `Lucas-blip-png/smg2-pc-recomp`, branch `galaxy`,
      history and licences kept), no game data in git, `build/` and `generated/` ignored,
      `tools/check_content.py` green in CI.
- [ ] Galaxy 1 pin file (`tools/data/expected-smg1v<ver>.json`) written by `tools/game_expected.py`; the
      census and every finding in `docs/galaxy-plan.md` under a Galaxy 1 heading.
- [ ] CI builds from the dump, reaches Good Egg Galaxy with the scripted play test, and is green; shots +
      `report.txt` on the `playtest` release.
- [ ] Keyboard + mouse route proven end to end; the pointer proven with the mouse; `docs/CONTROLS-PC.md`
      written.
- [ ] Pad route proven in CI (`GALAXY_TEST_PAD` + record); pads and Switch 2 documented; gyro check written
      for her card.
- [ ] `latest` carries the setup zip that builds on her PC from her dump in one go + a commented `galaxy.ini`;
      AMD notes in `docs/AMD-7900GRE.md`.
- [ ] Everything learned written into `ollie/state.md` (facts, gotchas, what her 7900 GRE does, which dump
      worked, the new patch file and why).
- [ ] If the Switch dump never turned up: the Wii `RMGE01` port shipped on the `mario-kart-wii-pc/` rules
      (disc pinned in `game.json`, CI smoke reaching a level, Windows zip on `latest`), and the reply says so
      in line one.

## 5 · NIGHT-SHIFT RULES

- **Job file: `ollie/job-smg1.md`.** Tick a line the moment it lands, never tick what you did not see in a CI
  log, a shot, or command output. It is the resume point if iOS pauses the chat — read it first thing on any
  resume.
- **Commit and push at every gate.** This order is your permission to commit and push. Never commit game
  data, generated C or builds. No signatures or tool attributions in commits.
- After each gate: one line appended to `ollie/journal.md` (`- YYYY-MM-DD · what happened · next step`),
  `ollie/state.md` rewritten only where a fact changed. **Pull before editing `ollie/` — another chat shares
  it.** Keep `state.md` under 120 lines; drop the least useful line before adding one.
- **Do not touch the roadmap at the bottom of the chat** — it is the Mario Sports Mix lane's. **Do not edit
  `ollie/job.md`** — yours is `ollie/job-smg1.md`.
- Two attempts per source, then route around it. A third retry is already an answer.
- Never claim a check that didn't run — one dry line about what could not be verified.
- A dump you cannot find is not an answer: name the exact URL shape you need in `ollie/state.md`, use another
  source, and if every dump fails ship the fallback branch above — with that stated in the first line of the
  reply.

## 6 · GOTCHAS ALREADY PAID FOR

- **Galaxy 1 is a lift, not a port**: the chassis already does 90 % of it. Where the sibling's plan says a
  thing cost hours (a service, a gate, a thunk), read that entry before inventing a fix.
- **Spin-wait gates are per-title addresses.** Galaxy 2 needed 42 (`recomp/patches-smg2v131.txt`); Galaxy 1
  has its own. The watchdog + `GALAXY_STALL_DUMP` name the holder — never patch a wait you cannot name.
- **Elevated Vulkan on GitHub Windows runners ignores `VK_ICD_FILENAMES` / `VK_DRIVER_FILES`** — register your
  own ICD manifest under `HKLM\SOFTWARE\Khronos\Vulkan\Drivers`; a hostcheck that prints the 1.3 device is the
  proof step.
- **`msys2/setup-msys2` installs its own MSYS2 in the runner temp by default** — `release: false` puts
  packages into `C:\msys64`.
- **Fresh `GALAXY_PROFILE_DIR` per play test** or the route drifts halfway through the night.
- **Script time past a load**: untimed `<frame>` lines stop when the world clock starts — `wait file` + `@ms`
  lines, names from `GALAXY_TRACE=fs`.
- **A spin needs the button held ~20 frames.** A 4-frame tap does nothing.
- **`check_content.py` gates commits** — a screenshot or an extracted asset in a commit fails the build.
- **Memory**: the process commits several GB and the Windows runner has 16 GB — keep `build_game.py`'s own
  job budget and do not run the play test beside the compile.
- **AMD is untested upstream** — run on her card, write the knobs down, keep validation on when hunting.
- **Never post game content to the upstream's issues.** Shots and dumps stay in your own repo's artifacts and
  Olivia's hands.
- GPL: keep the licence files and credit lines; a fork without them is a licence break.

## 7 · WHAT OLIVIA GETS WHEN THE SHIFT ENDS

One link, one zip, its sha256, the five steps on her PC, the shots from the last green run, the AMD notes
file, and a dry list of what is still open. Everything else is noise.
