# ORDER — SMG2 (Switch) native on Windows PC · night shift job file

Resume point. First unticked line is the next exact step.

## 0 · Start
- [x] Clone `Lucas-blip-png/smg2-pc-recomp` as `super-mario-galaxy-2-pc`, branch `galaxy`
- [x] Read upstream docs (README, docs/galaxy-plan.md, controls, building, installer, testing, CONTRIBUTING, AGENTS)
- [x] Create public repo `Coolsbiii/super-mario-galaxy-2-pc` (fork, history + licences kept)
- [x] First CI run started before any game-specific code (content guard + installer tests green on 93a2e7c)

## 1 · Dump
- [x] Source found: archive.org item `010099-c-022-b-96000-0100-fd-8022-daa-000`, zip member
      `[0100FD8022DAA000] [v131072] (1G+1U).nsp` (3,044,835,806 B) — the SMG2 base NSP; version to be read from
      its NCAs by `scripts/dump/switch_dump.py`
- [x] **Download truth (probe job 163810194199)**: the zip-member endpoint answers 200 and IGNORES Range
      (421 KB/s, one connection); the zip itself `…/download/<id>/<zip>` is a plain 6,995,379,856-byte file with
      `Accept-Ranges: bytes`: 4 MiB range 1.03 MB/s, 4 parallel ranges 1.17 MB/s (≈1 MB/s per runner IP in
      total — parallel helps little, so 3.04 GB ≈ 45-50 min)
- [x] `scripts/dump/fetch_zip_member.py`: ZIP64 central directory over Range → stored member → parallel ranged
      chunks (210ebb1, first CI use in flight)
- [x] **Download proof**: page 1 of `fetch_zip_member.py` crashed on a bad field count ("expected 19, got 17")
      → fixed in f688f59; the same bug is in the build job 163811128394 (it was still fetching the toolchain) —
      superseded by build job 163812985332 (da65f7a)
- [x] **Dump read, as far as the keys allow (read job 164169062861, cf71684)**: NSP 3,044,835,806 B, 10 entries,
      **0 tickets, no cert**, 8 NCAs + 2 .cnmt.xml. Two Program NCAs (title 0100FD8022DAA000, keygen 2):
      base = `9249e189e952eb4bad1eb9c8d545a371.nca` 2,820,636,672 B rights `0100fd8022daa0000000000000000012`
      sections [1,0,1,0]; update = `cd55afe9da1bf6e0ceea62d74042ec07.nca` 220,789,248 B rights
      `0100fd8022daa8000000000000000012` sections [1,0,0,0]. So the RomFS is the base NCA's **second PFS0
      section (fs_type 1)** — `extract_romfs` (which wants fs_type 0 + IVFC) must be extended to read it.
- [ ] **BLOCKER: the title key for those two rights ids.** The NSP carries no ticket, so the key must come from a
      title.keys set: AfterHrs (18 keys), archive.org `title_20250927/v18.0.0/title.keys` (997 keys) and the
      edenstorage_202612 22.1.0 member (step silently failed — run `fetch_zip_member.py <zip> title.keys out --list`
      to see the member names) all lack `0100fd8022daa0000000000000000012`. Gravity: `switch_dump.py` already tries
      every candidate (key area, all title keys for the title id, every ticket key under every titlekek) and the
      section hash is the judge, so dropping the right key into `all.keys` is all it takes.
- [ ] After the key: --exefs on the base program NCA, compare with expected-smg2v131.json; extend the RomFS path
      for a PFS0 section and write romfs.bin + index.json; then lift/build/boot as in Gate 2
- [ ] If the ExeFS is NOT 1.3.1: `python tools/game_expected.py --exefs build/extracted/smg2v131/exefs --name smg2v<ver>
      --display <ver>` + `python tools/spin_waits.py --exefs … --patches recomp/patches-smg2v<ver>.txt` (needs
      capstone), lift/build with that name; the dump cache key must change too

## 2 · Gate 1 — CI boots to title
- [x] software Vulkan: galaxy-ci.yml installs mesa-vulkan-drivers (lavapipe) and points GALAXY_VULKAN_DRIVER at
      /usr/share/vulkan/icd.d/lvp_icd.x86_64.json (Linux: no elevated-loader problem, that was Windows-only)
- [ ] CI (ubuntu-24.04) builds from the dump: 210ebb1 build job 163811128394 in flight (dump fetch ~50 min at
      ~1 MB/s, then lift + compile ~15 min, cached as `smg2v131-exe-<hash>` afterwards)
- [ ] headless run reaches the title, writes shot-<frame>.png; read the build line for hooks on
- [ ] dump cache `dump-smg2v131-extracted-2` poisoned? bump the key if the first extraction failed halfway

## 3 · Gate 2 — play test to Sky Station
- [ ] scripts/playtest/ input script + runner (fresh GALAXY_PROFILE_DIR, wait file lines from GALAXY_TRACE=fs)
- [ ] report.txt + named PNGs → playtest release + artifacts, wired into CI, gate on reaching Sky Station

## 4 · Gate 3 — keyboard + mouse + pointer
- [x] runtime/vk_shot.c written (GALAXY_SHOT_FRAMES + GALAXY_SHOT_DIR → shot-<frame>.png from the game's own
      swapchain image, cropped to the layer crop; hooked in vk_guest.c present_one, released at vkDestroyDevice;
      cfg keys SHOT_FRAMES/SHOT_DIR added) — NOT yet compiled
- [x] scripts/playtest/run_playtest.py written (headless run + report.txt from the log's own marks, input summary,
      perf windows, shot list) — NOT yet run
- [ ] galaxy-ci.yml (build from the dump on a runner + headless boot) — written, not pushed
- [ ] galaxy.ini defaults for 1080p
- [ ] prove route with GALAXY_INPUT=none + script; live path with GALAXY_LIVE_INPUT
- [ ] pointer proof (hold R, mouse moves, before/after shots)
- [ ] F1 rows for keyboard player checked/fixed
- [ ] docs/CONTROLS-PC.md written

## 5 · Gate 4 — controller
- [ ] pads documented: Xbox/PS, Switch Pro/Joy-Con, Switch 2 BT + USB (libusb/WinUSB/Zadig)
- [ ] CI GALAXY_TEST_PAD + GALAXY_INPUT_RECORD proof
- [ ] gyro check written for Olivia's card; gyro-less pointer stated

## 6 · Gate 5 — one click for Olivia
- [ ] latest: galaxy2-pc-setup-<ver>.zip (wraps upstream installer, writes galaxy.ini AMD defaults, Play.bat)
- [ ] docs/AMD-7900GRE.md written (every knob, why, measured)
- [ ] own README on top of upstream's; licences + credits untouched
- [ ] sha256 into state.md, journal, reply

## 7 · Gate 6 — reply
- [ ] link, zip name, size, sha256, steps on her PC, dry open list

## Fallback (if no dump / lift blocks by hour 6)
- [ ] Wii SB4E01 (Super Mario Galaxy 2 USA) on wii-recomp lane, copy mario-kart-wii-pc template, CI to a level, Windows zip
