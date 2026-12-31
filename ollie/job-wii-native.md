# wii-native — night shift — started 2026-12-29

Goal: a Windows launcher for Wii games that run natively on PC (no emulator), good ones
first, in a new repo. Kept separate from `ollie/job.md` because a second night-shift chat
(the mario-sports-mix-pc play test) writes that one at the same time.

1. [x] study the landscape: nebula, wii-recomp, other native Wii ports in the wild
2. [x] catalog: 24 games — Super Mario Galaxy (Nebula), Wii Sports / Wii Play / Resort, Smash
       Brawl, NSMBW, Super Paper Mario, Punch-Out!!, Rhythm Heaven Fever, Metroid Prime 3,
       Dead Space Extraction, HOTD Overkill, The Last Story, Sonic Black Knight, Sonic Colours,
       Sonic Riders ZG, PokéPark 2, Silent Hill Shattered Memories, Kirby's Return to Dream
       Land, Wii Party, Geometry Wars, TARGET: Terror, PokePark Wii, RE Darkside Chronicles,
       Mario Sports Mix, SWBF3
3. [x] repo created: Coolsbiii/wii-native (private), folder `wii-native/` in this project
4. [x] launcher built: launcher/WiiNative.ps1 (WinForms: filter, Install, Play, Folder,
       Project page, Check updates, Remove) + core.ps1 + WiiNative.bat; d71fb38 pushed
5. [x] install engines: zip releases, installer (Nebula Setup, Sonic Colours Setup), page entries
6. [x] tests written: tests/test-core.ps1, tests/test-live.ps1, parse check in ci.yml
7. [x] CI GREEN — solved via the public mirror Coolsbiii/wii-native-builds: release.yml runs
       test-core, parse check and test-live, then packs WiiNative.zip and publishes it on
       the `latest` release. Download (no sign-in):
       https://github.com/Coolsbiii/wii-native-builds/releases/latest/download/WiiNative.zip
8. [x] README written
9. [x] polish round 1 (30e9a18, CI green): four more ports found + verified — MadWorld, Mario &
       Sonic London 2012, Star Wars Lightsaber Duels, Harvest Moon: Animal Parade (catalog
       then 37); column-click sorting; settings.json (whole-library switch, last game,
       window size remembered); several games can run at once, each booked separately;
       header/checkbox count via Get-LibraryCount (deduped); download size in the status
       line; selftest also checks the library count and the title sort.
10. [x] more ports (dd05b01): Muramasa (Murarecomp), Zangeki no Reginleiv (ReSlashed),
        Final Fantasy IV: The After Years (ff4tay) — catalog now 40 (33 downloadable, 7 page).
11. [x] polish round 2 (84c73b0): Installed-only filter checkbox, sort arrow in the header.
12. [x] polish round 3 (0d22731): PokePark Wii, Resident Evil Darkside Chronicles and Star
        Wars Battlefront III went from project-page rows to one-click installs (36
        downloadable of 40); Get-GameNotes drops the disc line when a game ships its data;
        unported whole-library rows A to Z; page entries lose Folder/Backups buttons.
13. [x] polish round 4: already-running guard, Update label on the Install button.

One repo only: `wii-native-builds` (public). Push there → CI tests and republishes
`WiiNative.zip`. Next if the shift goes on: deeper GitHub search pages, more polish (sort
arrow in the header, "installed only" filter), and the old private `wii-native` on GitHub
is Olivia's to delete in Settings.

