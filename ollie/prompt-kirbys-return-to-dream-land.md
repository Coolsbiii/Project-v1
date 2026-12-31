# ORDER — KIRBY'S RETURN TO DREAM LAND DELUXE (NINTENDO SWITCH), NATIVE ON WINDOWS PC, FULL SEND, ALL NIGHT

You are the night cook on one order and you do not stop until the last line is ticked or the allowance
runs dry. Finish a line, tick it in `ollie/job-kirby-rtdl.md`, commit, push, start the next. No "shall I", no
stopping on a plan, no half-way summary.

## 0 · THE ORDER, ONE SENTENCE

Kirby's Return to Dream Land Deluxe (Nintendo Switch, 2023, title `01006B601380E000`) running as a native
Windows program on Olivia's PC — lifted onto the Switch-1 recomp stack the bench already knows
(`peiikai/LASRecomp` and its Kirby fork `pixelnorth/DreamstarRecomp`, both MIT) — proven by a CI play test
from power-on into a real stage with screenshots, made clean on her **RX 7900 GRE**, delivered as one zip on a
public `latest` release that builds from her own dump and plays.

## 1 · FIRST FIVE MINUTES, BEFORE ANYTHING ELSE

1. Read `ollie/state.md`. Read this order end to end. Create `ollie/job-kirby-rtdl.md` now, from the gates
   below as `- [ ]` lines — it is the resume point if iOS pauses the chat.
2. **Clone the bases FIRST, while Olivia is still awake to tap Allow:** `clone_repository`
   `https://github.com/pixelnorth/DreamstarRecomp` (Kirby Star Allies, MIT, fork of LAS Recomp — the closest
   engine relative on the Switch) into this project (`placement` `in_this_project`, name
   `kirbys-return-to-dream-land-pc`), and `clone_repository` `https://github.com/peiikai/LASRecomp` beside it
   (`in_this_project`, name `lasrecomp-ref`) so you can diff what the fork changed — do NOT push anything back
   upstream. Everything else needs that clone, so ask for it in your first round.
3. Read the upstream's own docs before writing anything: `DreamstarRecomp/README.md`, whatever docs/ it
   ships (`docs/mods.md`, build docs), `LASRecomp/README.md`, `docs/BUILD-windows.md`, and the repo trees
   themselves — the recompiler tools (`tools/gen.py` and friends), the game-address table, the HLE overrides,
   the start screen and the F1 menu.
4. Make it your repo: create a public GitHub repo under Coolsbiii, e.g. `kirbys-return-to-dream-land-pc`
   (`github_repo` action `create`, `visibility` `public` — private repos are billing-blocked on this account,
   public Actions minutes are free). Keep the base's history and **keep its LICENSE and THIRD-PARTY-NOTICES
   and credits to LAS Recomp / peiikai exactly as they are** — MIT, credit is the licence.
5. Start the first CI run before you write one line of game-specific code. A red run with a real error beats
   an hour of reading.

## 2 · GROUND TRUTH — DO NOT RE-RESEARCH WHAT IS ALREADY KNOWN

**The game.** *Kirby's Return to Dream Land Deluxe*, Nintendo Switch, HAL Laboratory, 2023-02-24. Title id
**`01006B601380E000`** (application 70010000058797; the demo is 70030000019407 — not the dump you want). A
native ARM64 Switch-1 title, 60 fps, 2.5D, four players, plus the Magolor Epilogue and the sub-games. Its
update version number is yours to confirm from the dump — pin whatever you actually build from by hash.

**The stack you are standing on.**
- **`peiikai/LASRecomp`** (MIT): a static recompilation of Link's Awakening (Switch, 2019) that is the
  mother of most Switch-1 recompilations (`letsgo-recomp`, `swsh-recomp`, `KarPur`, `LZA-Recomp`,
  `FASTRMX-Recomp`, `DreamstarRecomp` all say "built on LAS Recomp"). It ships the whole bus: a lifter
  (`tools/gen.py`, Capstone + Unicorn + python-lz4) that turns the game's ARM64 into C, an HLE kernel / Horizon
  host, a Vulkan renderer (NVN translation), a start screen, an F1 menu, a game-addresses table (its
  contributors' "game addresses in one place" change — read it), shader translation with ahead-of-time
  preparation, save backups and save import, mods + HD texture packs (`docs/mods.md`), keyboard + controller
  with remappable bindings, frame generation, dynamic resolution, upscaling, and builds for Windows (MSYS2
  UCRT64: `tools\setup_windows.ps1`, `make`, `make gen`, `tools\fetch_zig.sh`), Linux (AppImage), macOS,
  Android and iOS. Game code is compiled on the player's own machine from their own dump (ExeFS + RomFS
  folders), never shipped.
- **`pixelnorth/DreamstarRecomp`** (MIT, fork of LAS Recomp): the same stack retargeted to *Kirby Star
  Allies* (Switch, 1.0.0 or 4.0.0) — a **HAL Kirby Switch title, the same engine family as this game**. It
  adds the Kirby-specific work: 60 fps in every scene (the original runs its 3D scenes at 30), movies at 60
  fps on first play, HD texture packs, save backups and import from a Switch save manager, RecompLauncher
  entry, Windows zip `DreamstarRecomp-<version>-windows-x64.zip`, launcher exe `lasrecomp.exe`, first-launch
  build from the player's `exefs` + `romfs` folder. **This is the fork to retarget.**

**What tonight's port actually is.** A Switch-1 retarget: the lifter already knows ARM64 and the stack already
translates NVN to Vulkan. You supply **this game's** pins (title id 01006B601380E000, module hashes, module
list), this game's lift, the HLE names it asks for that Star Allies did not, its own pointer/motion quirks, its
saves, its shader set, and the play test. **Expect the first boot to stop at the first unproven call — an
unresolved import stops with its own name; that is the night's normal weather, not a wall.** The sibling lanes
(`splatoon-raiders-pc`, `mario-kart-wii-pc`) and `ollie/state.md` carry the CI lore.

**Automation surface — build it if the fork has none.** Look for an input script / input record / screenshot
flag / CLI (`--play`, `--seconds`, `--shot`, a `LAS_RECOMP_*` or `DREAMSTAR_*` env family — read the code,
never guess a name). If the fork has nothing scriptable, **add it the way the Galaxy Recomp lane did**
(`splatoon-raiders-pc` / `ollie/state.md` name the shape): a script file of timed presses and stick values
replayed from boot, each event logged as it lands with a landed/total summary, a `--seconds N` stop, a `--shot
frame.png` at the end, an env to mute real input, a fresh profile dir per run. That harness is the deliverable
that makes everything else checkable — build it in gate 1, not gate 4.

**The dump on the open internet.** No archive.org item turned up on 2026-12-31 by title search — search by the
title id string `01006B601380E000` and by the usual Switch dump names (NSP / XCI) on archive.org and the
Switch dump archives. The build wants **ExeFS** and **RomFS** (base merged with the update) as folders; an
encrypted NSP/XCI comes apart with public prod.keys/title.keys + hactool. If the dump sits in a huge
archive.org zip, **copy the HTTP-range reader from `splatoon-raiders-pc/scripts/ci/fetch_dump.py`** — never
pull tens of GB whole. **Nothing of the game ever enters git:** keep the dump in a private release asset or
`actions/cache` keyed by SHA-256 and let CI restore it from there; ignore `build/` and `generated/`.

**If no usable dump turns up (or the lift blocks) by hour six — the fallback that still wakes Olivia to a
game.** The Wii original (*Kirby's Return to Dream Land*, `RTFE01`, USA, 60 Hz) on the bench's proven
`wii-recomp` lane: copy the `mario-kart-wii-pc/` template (game.json with archive.org USA disc URL + size +
SHA-1, runtime `b4ffa87a4efb188340b9a4d87008ef670b576adc`, `scripts/setup-linux.sh`, launcher, saves, HD
loader, `build.yml` smoke), reach a stage in CI, ship the Windows zip, write `ollie/state.md`, and say which
version she got in the first line of the reply. The Switch remaster stays the order; the Wii disc is the
night's insurance.

## 3 · THE WORK — GATES

Each gate ends in a commit, a push, and a CI run whose log you actually read.

### GATE 0 — census the dump (an hour, before any code)
- Get the dump; list its `exefs` modules and sizes; hash every module — that is the first pin file for this
  title (same shape the base uses; do not invent a new format).
- Census the imports: the full `nn::` / renderer / media / libc symbol list of the game's modules, against
  what the HLE already overrides and what Star Allies asked for. Every uncovered name is a stub that stops
  with its own name at run time — write the list down before you run, so the first boot's stop is a known
  line.
- Diff DreamstarRecomp against LASRecomp (that is why both are cloned): every place the Kirby fork changed a
  title id, an address, a service, a shader path or a frame rate shows you exactly which knobs a new title
  must turn.
- Write the numbers into `docs/kirby-plan.md` in your fork: modules, hashes, function counts, unsupported
  instructions (should be 0 — if not, it is the lifter's first bug), bss, RomFS file count.

### GATE 1 — your build, from your dump, boots to the title (CI)
- CI on `windows-latest` (14 GB disk, 16 GB RAM) and a Linux job if the base has one. **Headless software
  Vulkan on a GitHub Windows runner: the loader is elevated and ignores `VK_ICD_FILENAMES` /
  `VK_DRIVER_FILES`** — write your own ICD manifest with an absolute `library_path` to Mesa's
  `vulkan_lvp.dll` (the statically linked release-mingw build is the one that worked) and register it under
  `HKLM\SOFTWARE\Khronos\Vulkan\Drivers`; prove a 1.3 device with a tiny hostcheck before the dump step. The
  exact fix lives in `splatoon-raiders-pc` and `ollie/state.md` — copy it, do not rediscover it. If a
  `msys2/setup-msys2` step is needed, `release: false` installs into `C:\msys64`.
- First proof: a headless run that reaches the title and writes a shot. Every stop is a lead: an unresolved
  import (it stops with its name), a missing service override, a shader the translator rejects, a spin-wait
  (add a watcher that names the thread before you add a patch — never patch blind).
- If the fork has no script harness (gate 2 needs it): add the scripted input + `--seconds` + `--shot` +
  fresh-profile + `*_INPUT=none` surface now, in the same PR as the first boot.
- Read the build line in every log (version + commit); stale generated code is a silent liar — `make gen`
  after every pin change.

### GATE 2 — the scripted play test: boot into a stage (this is the deliverable)
- `scripts/playtest/` in your repo: an input script plus a runner from power-on with a fresh profile dir:
  title → A → file select / start game → **Normal mode** → the opening → **Cookie Country or Whispy Woods,
  Kirby on the ground, a jump, a swallow (inhale) and an enemy hit counted on screen** → stop with `--seconds`
  and a final shot.
- A shot per gate with a named PNG and a line to `playtest/report.txt`: step, frame, fps avg/p95, the
  script's landed/total line. Shots are game content: artifacts and the `playtest` release, never git.
- Wire it into `.github/workflows/` so every push runs it; gate the job on reaching the stage (summary line +
  final shot), not on a cloud frame rate.

### GATE 3 — keyboard + mouse, every screen, and the pointer
- Ship the stack's own controls preset for this game (the base already has remappable bindings and a pointer
  for pointer-style menus). Prove the whole route is drivable with keys and mouse only; if the game wants a
  pointer on any menu, the pointer is the mouse (Kirby's Return to Dream Land Deluxe is a button game with
  tilt/shake moments — a button-shake binding that works without motion is mandatory, the same lesson the
  Wii Sports Resort lane paid for).
- Fix every F1 row a keyboard player needs and check the menu paths in writing.
- Deliver `docs/CONTROLS-PC.md`: every Switch input → key/mouse → pad, where the config and logs live, the
  shake/tilt fallback in bold.

### GATE 4 — controller, complete
- Xbox and PlayStation pads, Switch Pro / Joy-Con, Switch 2 controllers where the base supports them, rumble,
  remapping. In CI prove the pad route with the base's virtual-pad/test env if it has one (if not, the input
  record showing a virtual pad's input reaching the game is enough).
- Write the two-minute physical checks for Olivia's card; never fake a gyro or rumble check.

### GATE 5 — one-click for Olivia, and her card
- Package on your `latest` release: `kirby-rtdl-pc-setup-<ver>.zip` — the base's own first-launch setup
  wrapped (never a second builder): she points it at her dump folder (`exefs/` + `romfs/`), it builds (a few
  minutes), and `Play.bat` sits beside it. Ship the config defaults that worked on her 7900 GRE with a
  comment each in `docs/AMD-7900GRE.md` (what, why, measured effect).
- A short README-PC.md on top of the base's: five steps on her PC, the controls, where the log is, what is
  unconfirmed. Credits and licences untouched.
- In your reply: the link, the zip name, size and sha256, the exact steps on her PC, and one dry line per
  thing still open. sha256 of the zip into `ollie/state.md`, the journal, and the reply.

## 4 · DEFINITION OF DONE — ALL OF THESE OR IT ISN'T DONE

- [ ] Public repo `Coolsbiii/kirbys-return-to-dream-land-pc` (fork of `pixelnorth/DreamstarRecomp`, history
      and licences kept), no game data in git, `build/` and `generated/` ignored.
- [ ] Pin file for title `01006B601380E000` written; census and every finding in `docs/kirby-plan.md`.
- [ ] CI builds from the dump, reaches a stage with the scripted play test, and is green; shots + `report.txt`
      on the `playtest` release.
- [ ] Keyboard + mouse route proven end to end; a button-only shake/tilt fallback works; `docs/CONTROLS-PC.md`
      written.
- [ ] Pad route proven in CI; physical checks written for her card.
- [ ] `latest` carries the setup zip that builds on her PC from her dump in one go + commented defaults;
      AMD notes in `docs/AMD-7900GRE.md`.
- [ ] Everything learned written into `ollie/state.md` (facts, gotchas, what her 7900 GRE does, which dump
      worked).
- [ ] If the Switch dump never turned up: the Wii `RTFE01` port shipped on the `mario-kart-wii-pc/` rules
      (disc pinned in `game.json`, CI smoke reaching a stage, Windows zip on `latest`), and the reply says so
      in line one.

## 5 · NIGHT-SHIFT RULES

- **Job file: `ollie/job-kirby-rtdl.md`.** Tick a line the moment it lands, never tick what you did not see
  in a CI log, a shot, or command output. It is the resume point if iOS pauses the chat — read it first thing
  on any resume.
- **Commit and push at every gate.** This order is your permission to commit and push. Never commit game
  data, generated C or builds. No signatures or tool attributions in commits.
- After each gate: one line appended to `ollie/journal.md` (`- YYYY-MM-DD · what happened · next step`),
  `ollie/state.md` rewritten only where a fact changed. **Pull before editing `ollie/` — another chat shares
  it.** Keep `state.md` under 120 lines; drop the least useful line before adding one.
- **Do not touch the roadmap at the bottom of the chat** — it is the Mario Sports Mix lane's. **Do not edit
  `ollie/job.md`** — yours is `ollie/job-kirby-rtdl.md`.
- Two attempts per source, then route around it. A third retry is already an answer.
- Never claim a check that didn't run — one dry line about what could not be verified.
- A dump you cannot find is not an answer: name the exact URL shape you need in `ollie/state.md`, use another
  source, and if every dump fails ship the fallback branch above — with that stated in the first line of the
  reply.

## 6 · GOTCHAS ALREADY PAID FOR

- **The base is a game-specific fork, so every address and title id in it belongs to another game.** Find the
  addresses table, make it a per-title file, and prove the old title's numbers are gone before you debug
  anything else. `make gen` after every pin change; stale generated code is a silent liar.
- **Elevated Vulkan on GitHub Windows runners ignores `VK_ICD_FILENAMES` / `VK_DRIVER_FILES`** — register your
  own ICD manifest under `HKLM\SOFTWARE\Khronos\Vulkan\Drivers`; a hostcheck that prints the 1.3 device is the
  proof step.
- **`msys2/setup-msys2` installs its own MSYS2 in the runner temp by default** — `release: false` puts
  packages into `C:\msys64`.
- **Fresh profile dir per play test** or the route drifts halfway through the night.
- **Script time past a load**: untimed frame lines stop when the world clock starts — use file-open waits
  (`wait file` shape from the Galaxy lane) and names taken from a filesystem trace run.
- **Motion games need a button fallback** — the Wii Sports Resort lane's whole lesson: a pad with no gyro must
  still shake. Ship the button-shake binding from the first controls PR.
- **Unresolved imports stop with their own name** — read the stop, add the override, re-run. It is a list to
  work through, not a mystery.
- **Never post game content to the upstream's issues** (LAS Recomp and DreamstarRecomp both take issues from
  users); shots and dumps stay in your own repo's artifacts and Olivia's hands.
- MIT/credit: keep the licence files and credit lines; a fork without them is a licence break.

## 7 · WHAT OLIVIA GETS WHEN THE SHIFT ENDS

One link, one zip, its sha256, the five steps on her PC, the shots from the last green run, the AMD notes
file, and a dry list of what is still open. Everything else is noise.
