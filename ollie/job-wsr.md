# job-wsr — Wii Sports Resort native PC (night shift)

Prompt: `ollie/prompt-wii-sports-resort.md`. Resume at the first unticked line.
Next exact step: read the efee4ac run (FPS unlock: fps.txt gains the "unlocked run" line, smoke asserts "vi: frame rate unlocked") and the f4a1702 smoke v5 shots (watch-1..12 every 30 s: where the skydive ends and the island map appears).

- [x] read ollie/state.md + ollie/prompt-wii-sports-resort.md + mario-sports-mix-pc/README.md and scripts
- [x] create_project wii-sports-resort-pc (in_this_project) → skeleton from MSM → github_repo create public
- [x] game.json: RZTE01 rev 1, disc URL + size + sha1 pinned (archive.org wii-sports-resort-usa-en-fr-es-rev-1.-7z), runtime b4ffa87
- [x] launcher: WSR branding, MotionPlus row, controls card + WSR-CONTROLS.md; Swing profile row; WASD swing-pad diagram; Frame rate row (60/30/0) + default picture 3x (efee4ac)
- [x] saves.yml in CI — saves + HD loader + launcher syntax PASS; launcher paths in its trigger (69eff7d)
- [x] disc fix: scrubbed archive.org WBFS → patch-runtime retries extract_disc without --validate; PAL + SP2E01 RVZ fallbacks in WSR-NOTES.md
- [x] GATE 1: CI GREEN on 7c23d7e — boots natively to the title (shots: strap → seaplane → skydive → island map)
- [x] BUTTONS ONLY (c1090d1 → b66ea31 → 90a2616 → d552dd0): wsr_swing.c gestures, lean F/V (ZL/ZR), ramp lean, soft swing (X / L), profiles default/tennis/bowl/golf/sword/spin, docs all 12 sports / 24 events
- [x] FPS UNLOCK (efee4ac): vi.c/gx_fifo.c/gx_draw.c/window.c patch ported from the MSM lane — WII_RECOMP_FPS_LIMIT 60/30/0; window title readout; smoke's second run asserts the unlock and reports its max fps
- [x] RELEASE: latest has wii-sports-resort-pc-windows.zip (512 MB LZMA, sha256 c354efe3…) + linux tar.zst; README five-step PC card + speed/picture section
- [ ] GATE 2: the opening skydive film holds the smoke for minutes under lavapipe (v3 225 s, v4 150 s quiet) → smoke v5 (f4a1702) photographs every 30 s for 6 min to find where it ends, then clicks and swings
- [ ] GATE 1b: if MotionPlus handshake (0xa6/0xa4, x/y0/y1) blocks boot — patch runtime, note in runtime-extra/WSR-NOTES.md
- [ ] GATE 2: smoke v2 — control pipe route title → Table Tennis / Bowling → a real swing; fps.txt; route.txt
- [ ] GATE 2b: gyro x y z swing proven; add a pipe swing command if the sim needs accel+gyro together
- [ ] GATE 3: scripts/controllers.ini full preset + motionplus = yes default; pointer-only route smoke; REACH number noted
- [ ] GATE 3b: runtime-extra/WSR-CONTROLS.md + launcher Controls… row
- [ ] GATE 4: SDL3 pad plays menus + swing; gyro-less pad swing button; Nunchuk attach for Power Cruising
- [ ] GATE 5: windows job green → wii-sports-resort-pc-windows.zip (LZMA) on latest; Launch.bat/Play.bat + launcher.ini
- [ ] GATE 5b: saves tool (RZTE) tested in CI both implementations; HD textures carried over; ollie-watch.yml live
- [ ] GATE 6: README + sha256 + Olivia's five-step card in reply
- [ ] journal line, state.md updated, repo pushed
