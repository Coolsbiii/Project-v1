# Kirby's Return to Dream Land Deluxe (Switch, 01006B601380E000) — native Windows PC, night shift

Order: 2026-12-31 night. Resume point — read this first on any resume.
Rules: `AGENTS.md` §9 + the order in the chat. Do NOT touch the roadmap (MSM lane) or `ollie/job.md`.

## Gates
- [x] G-1 clone bases: `pixelnorth/DreamstarRecomp` → `kirbys-return-to-dream-land-pc` (in_this_project), `peiikai/LASRecomp` → `lasrecomp-ref` (in_this_project)
- [x] G-1b read upstream docs: DreamstarRecomp README/docs, LASRecomp README + docs/BUILD-windows.md, tools/gen.py, address table, HLE overrides, start screen / F1 menu
- [x] G-1c create public repo `Coolsbiii/kirbys-return-to-dream-land-pc` (keep LICENSE + THIRD-PARTY-NOTICES + credits), push base
- [x] G-1d start first CI run before game-specific code (dump.yml 2024441 running; ci.yml cab1741 pushed)
- [x] G0-a dump: archive.org `01006-b-601380-e-000.-7z` → NSP `[1.0.0][0][15.0.1]` → hactool `-t pfs0` (NSP container) + `-t nca` on the program NCA with `--titlekey` from the ticket + deepest prod.keys (THZoria, titlekek up to 14) → ExeFS+RomFS. `kirby-dump` release holds `dump-part-0N.zip` + census.md (run 0f286c5 green 09:44Z).
- [x] G0-b census: main `FA24EA3C3A512C072A2062556C9C9692B3E6ACE1` (11,923,913 B), main.npdm 1572, rtld, sdk 5,991,244, subsdk0 3,385,425; romfs 6084 files / 5,333,752,725 B. Pins in tools/data/kirby-pins.json; `rtdl_1_0_0` added to versions.h.
- [ ] G0-g check the subsdk0 / rtld modules against the runtime (SUBSDK0_BASE 0x7008000000, loader loads main+sdk+subsdk0; rtld is not loaded — is it called?)
- [ ] G0-b census: exefs modules + sizes + sha256 → pin file (same shape as base); import/symbol census vs HLE; unsupported instructions; bss; romfs count
- [ ] G0-c diff DreamstarRecomp vs LASRecomp: every title-id / address / service / shader / fps knob
  (done: the fork is LAS Recomp + kirby_* versions; the rtdl_* key + empty tables are in place, see docs/kirby-plan.md)
- [ ] G0-d write `docs/kirby-plan.md` (numbers, hashes, function counts, uncovered imports)
- [x] G1-a windows + linux lanes green; Windows `latest` has kirby-rtdl-pc-setup-v1.0.4.zip (80.8 MB, sha256 cb521934…).
- [x] G1-b gen: 65532 main + 45923 sdk + 17807 subsdk0 functions; lasgame.so loads and relocates (main 60 host stubs,
      subsdk0 3); `[game] version Kirby RTDL 1.0.0` selected. Fixes so far: rando patch variants off for non-Zelda
      (was emitting f_70007e1dd0 → undefined symbol), function pointers in module data are boundaries now.
- [ ] G1-c first guest code runs: sdk vfprintf reached 0x700457c59c by register (FATAL no function at …) → fix pushed
      87ae6c6 (data pointer scan), CI run in flight. Next stops will be more of the same: read the FATAL, fix, re-run.
- [ ] G2 play test: scripted input still the placeholder (300:A:6 …); route to the title/stage unknown until a frame shows.
- [ ] G1-b headless run reaches title + writes shot; work through unresolved imports one by one
- [ ] G1-c script harness if fork lacks one: scripted input, `--seconds N`, `--shot`, fresh profile dir, mute-real-input env
- [ ] G2-a scripts/playtest: title → A → file select → Normal → opening → Cookie Country/Whispy Woods, jump + inhale + enemy hit counted
- [ ] G2-b shots + report.txt (fps avg/p95, landed/total) to `playtest` release; wired into .github/workflows on every push
- [ ] G3 keyboard + mouse route on every screen, button-only shake/tilt fallback, F1 rows, `docs/CONTROLS-PC.md`
- [ ] G4 pad route proven in CI (Xbox/PS/Switch Pro), physical checks written
- [x] G5 (partial) `latest` has `kirby-rtdl-pc-setup-v1.0.4.zip` 80,813,072 B sha256 cb521934…07738 (windows.yml green
  05:48Z: app + LGPL FFmpeg + zig, no game code). Still to do: AMD notes + the five-step card checked on her PC.
- [ ] G5b state.md + journal with everything learned

## Fallback (if no dump / lift blocks by hour six)
- [ ] FB-a Wii original RTFE01 USA on `mario-kart-wii-pc` template (game.json archive.org disc URL + size + SHA-1, runtime b4ffa87a…), CI reaches a stage, Windows zip on `latest`
- [ ] FB-b reply says which version Olivia got in line one

## Log
- 05:18Z dump.yml run 1 started (archive.org 5.37 GB 7z -> hactool -> exefs/romfs -> kirby-dump release).
- 05:25Z ci.yml linux: app built OK after adding libavfilter-dev; failed at dump restore (release not there yet).
- 06:00Z windows.yml pushed (make dist -> kirby-rtdl-pc-setup-<ver>.zip on latest); running.
- 06:40Z retarget done in code: rtdl_* key hooks (game_addresses.c/h, gen/game_addresses.cpp, gen/patches.cpp,
  pace.c + widescreen.c skip 0 addresses, kernel.c GetInfo 18 title id + misc.c add-on base per title,
  launcher.mm kirby_files). versions.h rtdl entry still needs the main build ID from the census.
- Fallback lane started: `kirby-rtdl-wii-pc` (public, Coolsbiii) = mario-kart-wii-pc template, game.json
  pins the archive.org USA WBFS (sha1 f2d44964…, inside a 7z), CI running. Insurance only; Switch is the order.
