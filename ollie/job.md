Nothing running.

Last done (2026-12-31) — **Mario Kart Wii PC port (Coolsbiii/mario-kart-wii-pc, PUBLIC)**:
RMCE01 USA 60 Hz on wii-recomp b4ffa87, same stack as the MSM port. Disc = archive.org
`mario-kart-wii-usa-en-fr-es_202604` ISO sha1 9faca971… (cached as `mkw-disc-rmce01`).
Linux CI green 8m30s: 11,470 native functions + StaticR.rel, boot → strap → title → license
→ Mii → Grand Prix 50cc → Luigi Circuit (smoke race assert = ACTIVITY ≥8,000 draws/frame,
peak 15,383, 48 s racing; shots race-1..4.png; fps avg 36 lavapipe scale 1). Windows zip
1,764,051,806 B sha256 a5cbb1c3… on `latest`. Playtest release = shots + fps.txt.
Launcher (picture/fullscreen/sound/attachments + saves rows), saves tools, HD texture loader
(PNG+DDS Dolphin tex1 names), Wine smoke — all carried over from MSM.

## MSM night shift — resume point (2026-12-29/30)
- [x] pointer stuck-at-middle fixed (pads.c + REACH_X 177) and save tool (ticket 525f9f21 done) — both in latest zip
- [x] round 2 shipped in zip bbd571e (launcher 4x + Controls + keycaps + HD pack support)
- [x] c395bff CI green (Win 18m28s, Linux 22m13s)
- [x] HD texture packs bb3cc5c3 implemented: runtime-extra/hd_textures.c + stb_image.h + HD-TEXTURES.md
- [x] e19250d CI green: smoke v5 + HD hook assert passed; Linux 28m, Windows 14m, Wine green
- [x] autoplay ticket 991a3846 marked done (MSM night chat: smoke reaches the dodgeball match, shots 37/38/41)
- [ ] next: real HD pack check on her PC (unzip RMKE01.rar → play\mods\textures), weird characters, performance



## MSM — frame-rate unlock shipped (2026-12-30 12:15Z)
- 50848cb3 DONE (be45250 / 0ad3571, CI 4/4 green): WII_RECOMP_FPS_LIMIT 60/30/0, launcher Frame rate row, window-title fps/ms readout; smoke's 45 s unlocked run max fps 143.8 on lavapipe (locked max 61.1).
- latest zip 2026-12-30T12:12:05Z, 1,674,363,012 B, sha256 d4838fef…3de95f. Roadmap 9/10 (open: mod packs 016ffc5b). Nothing running.