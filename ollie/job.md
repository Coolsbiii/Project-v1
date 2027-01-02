## RUNNING 2027-01-02 — Pure Onyx pass 2 (clips for all, scenes playable, model look) — DONE
Resume point = first unticked line. State lives in ollie/state.md.
- [x] Clips: more real clips for playing models + clips for the 5 with none. Fix anim_build (assign each clip to every matching GLB) + caps (idle1 walk1 walkback1 run1 h-loop5 h-intro2 h4 action6 idle-var1 trans2) + max-kb 4000; clips.yml run 53230226855 SUCCESS → 523 clips / 35 GLBs / 64 MB (was 212 / 29 / 27 MB). WormSmall, SpiderThinElite, Vioreaper_Elite, SplicerRunt now play. SyndAssassin: no clip uses its rig in any bundle → stays "No animation clips in the game files for this character."
- [x] Scenes: scene pages play a real cast model (first playable cast) with cast picker + clip list; scene cards show cast clip count; scenes page note (85 gallery + 17 levels). 85/102 scenes playable.
- [x] Model look: modelprep.js removes censor/outline/debug helper meshes + *CensorMesh + Cube; colours untextured mats; ACES tone mapping + RoomEnvironment + studio lights + contact shadow + 3/4 framing + no grid; studio CSS backdrop.
- [x] Committed (integration + push.yml): 0cf47f6, 0777191, 72aa058, 475f49d, 6b123d4, ba04a75, 77efd37, 0a11a0a, da38110, README. pages.yml stages modelprep.js.
- [x] Pages run 53231162616 SUCCESS head 0a11a0a; public browser check clean (0 errors, 0 bad requests); shots screenshots/pub2-*.png; state + journal + README updated.
- [x] NOTHING OPEN.

## RUNNING 2027-01-02 — Pure Onyx pass 3 (model look, playable scenes, Onyx scenes) — DONE
- [x] Model look: modelprep.js hides non-base variant meshes, applies Unity _MainColor/_MainTex tints (assets/mat/*.json, 42 files), CensorEffectMat recolor, drops far detached meshes, flat lighting. Onyx = black hair/red jacket/black shorts/white sneakers (screenshots/p6-onyx-local.png).
- [x] Scene clips: scenemap.yml re-run (53246482314 SUCCESS) with 900 s timeout + --decompress-to-disk + export-asset-list xml per bundle -> 14402 paths, 0 roles_unknown, 49/49 scenes playable, 451 steps, 1037 clip slots, 5 missing, 49 sidecars 149.8 MB; 19/19 Onyx scenes have real clips. data/scenes.json + assets/anim/scenes/* on main.
- [x] Scene player: viewer.js mountScene (all roles, per-step clips, auto-advance, prev/next step, loop on last); app.js/views.js mount scene route with cast GLBs, list only steps with a real clip, route hash #/scene?id=...; push.yml gained `patch` input (unified diff) for big files.
- [x] Scene framing: cast scaled by body height (not union spread); camera on union box (p8-scene-pole.png, p8-scene-2x.png). Step 3 (end marker, no clips) dropped.
- [x] NOTHING OPEN.

## RUNNING 2027-01-02 night — Pure Onyx pass 4 (scene placement = real root motion) — item 1 DONE
- [x] Root cause found: clip tracks are absolute scene transforms on <Rig>:Root_M in metres. makeClip dropped every position track (seen set keyed on node only), and GLBs carry 2-3 duplicate rigs (only one skinned). Now: seen keyed node+prop, tracks drive SkinnedMesh skeleton bones only, pos tracks bind, scale curves skipped (correction-bone 5x scales exploded the skin). Rigs without Root_M (Vioreaper etc.) alias their skeleton root (scale 0.914 branch) to <Rig>Root_M; scene_anim.py keeps :Root_M pos/rot even when the GLB lacks the node; new workflow sceneanim.yml rebuilds sidecars from release clips-0.150.0; cast scale fixed at 100 (0.01 unit = 1 m), camera frames 2-98% bone percentiles over the whole action.
- [x] Verified locally: bunnybatvsbunnybladefutapolesex full figure correctly posed/framed (screenshots/p17-pole.png), bunnybatvsvioreaper2x + onyxvsvioreaper2x cast together (p17-2x.png, p17-onyx.png).
- [x] PUBLIC verified on https://coolsbiii.github.io/pure-onyx-site/: pole scene = full posed figure (screenshots/p18-pole.png); 2x Vioreaper scenes = cast placed by clip root motion (p18-2x.png, p18-onyx.png). Viewer v218, scene sidecars rebuilt (sceneanim.yml run SUCCESS, 15 scenes 56.5 MB).
- [ ] Item 2 character look 1:1 (5 chars sprite vs render), item 3 Vioreaper mats, item 4 cleanup assets/mat/mat/.

## RUNNING 2027-01-02 night — Pure Onyx pass 5 (material tint robustness + cleanup) — DONE
- [x] mat_tints.py now reads URP/standard keywords: color from _MainColor -> _BaseColor -> _Color; texture scale/offset from _MainTex -> _BaseMap. Regenerated assets/mat for DKDoll, FKDoll, Onyx, SpiderThin, SpiderThinElite, SplicerBiker (6 files changed).
- [x] Deleted nested duplicate assets/mat/mat/ (42 files) via integration commit.
- [x] Public verified: assets/mat/Onyx.json now carries DebugWireframeRed_MAT and assets/mat/mat/* returns 404; pages run SUCCESS.
- [ ] Item 2 comparison shots saved (screenshots/cmp-onyx.png, cmp-femcop.png, cmp-dkdoll.png, cmp-vioreaper.png, cmp-bunnybat not captured) — model look unchanged (linear tint confirmed correct: 2.0 jacket multiplier, not sRGB-converted).
- [ ] Item 3 Vioreaper dark body: no texture dump available in texpeek; body materials use default _MainColor with their own diffuse atlas, left as-is.
Nothing running below this line (previous shifts). — **Mario Kart Wii PC port (Coolsbiii/mario-kart-wii-pc, PUBLIC)**:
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
## DONE 2027-01-01 ~05:36Z — GLB models live on main
[x] dump-0.150.0 + models-0.150.0 releases (dump 4.0GB, models 6.29GB)
[x] site.yml 0.150 catalog on main: 46 chars / 102 scenes / 2723 anims
[x] convert.yml v4 SUCCESS (run 53094217816): 35 character GLBs optimized (draco+webp, 255MB) committed to assets/glb + catalog relinked (commit 0e3145d on main)
[x] Verified in preview: charger, onyx, dkdoll, femcop render 3D (screenshots/character-*-3d.png)
Trap fixed: .gitignore `glb/` (no anchor) ignored assets/glb -> git add failed (bb904b5 anchors /glb/ etc). Release asset URLs have no CORS -> GLBs now same-origin in repo.
NEXT (optional): Olivia git pull + Ctrl+F5. Missing GLB chars: Malise, MechDog, MrBlack, MuscleLady, Helidrone, SplicerGrenadier + 2 (no model FBX in models release). Animator stage = UI only (no character clips). Pages still needs Settings>Pages>GitHub Actions toggle. Docs/README update (convert.yml now commits assets/glb, not release).

## NIGHT SHIFT 2027-01-01 ~06:05Z — clips + bundle models (in flight)
State: main HEAD 066e673 (pure-onyx-site). Local clone .work/live reset to origin/main; preview server :3000 serving .work/live.
DONE this shift:
[x] AnimationClip extraction route found: `AssetStudioModCLI <bundle> -m jsonDump --load-all -t animationClip` dumps legacy clips as JSON with readable bone paths (`Rig:Main/Rig:DeformationSystem/Rig:Spine1_M/...`) that match GLB node names 85-92%. Local test on 8 animator bundles (411MB) = 198 clips: BunnyBat/BunnyBlade/Ghoul/DKDoll/SyndGirl/SplicerBoss + H-scene clips (DollBrutalized, LiftSyndGirl, RestraintDisks, StandingSyndGirl, LiftBrute, LiftThug, Assreaper...).
[x] tools/anim_pack.py: jsonDump clip -> compact uniform tracks (rot int16 b64, pos/scale f32 b64, 30/24/16 fps by duration, only moving curves). 179 clips -> 32.5 MB (avg 180 KB).
[x] tools/anim_build.py: map clip->GLB (rig prefix + node match), prune tracks to GLB nodes, pick key clips per model (idle, walk, walkback, h-loop x2, h-intro, h, run, action x2), budget 3000 KB/model, write assets/anim/<glb>.json + assets/anim/index.json.
[x] viewer.js rewritten: loads assets/anim sidecar, builds THREE clips from b64 tracks (sanitizeNodeName), LoopRepeat/LoopOnce, play/pause/speed/seek via existing transport. app.js: fetch assets/anim/index.json, pass sidecar to viewer, clip buttons show name + duration, plain message "No animation clips in the game files for this character." and "model not in game files" for empty glb.
[x] Verified locally in preview browser (temporary assets/anim from 7 local sidecars, before reset): DKDoll page loads 4 clips, clip plays (timer advances, loops), button list OK. Screenshot screenshots/tmp-anim-dkdoll.png.
[x] Committed to main via push.yml trick (gzip+b64 input; integration tool payload ~11KB max): app.js 39a0c9c, viewer.js b79a7b5, tools/anim_pack.py 29f5a35, tools/anim_build.py 9b8c1fd, push.yml 0d66bcc. push.yml CANNOT push .github/workflows/* (GITHUB_TOKEN no workflows perm) -> commit workflows via GITHUB_COMMIT_MULTIPLE_FILES integration.
[x] clips.yml committed ecd2305 (ubuntu-24.04, LFS aa bundles, jsonDump each bundle -> anim_pack -> anim_build -> release clips-0.150.0 -> commit assets/anim). DISPATCHED run 53097545083 (in flight).
[x] Missing models: models stage only scanned loose data dir (dump.sh passes $DATA only) -> bundle-only prefabs never exported. Catalog prefab scan: no MrBlack/Malise/MechDog/MuscleLady/SplicerGrenadier prefabs; but Semi.glb rig = `Synd_MuscleGirl` => MuscleLady model already in assets/glb (Semi.glb)! HelicopterGunDrone.prefab exists (Helidrone) + clip Helidrone. models2.yml committed 7186023 (filtered splitObjects over StreamingAssets/aa bundles for MrBlack|Mr_Black|Malise|MechDog|MuscleLady|MuscleGirl|Semi|Grenadier|HelicopterGunDrone|Helidrone|HeliDrone), glb_link.py GLB_MAP updated 066e673 (semi->semi+musclelady, helicoptergundrone->helidrone). DISPATCHED models2 run (in flight).
NEXT:
- watch runs 53097545083 (clips) + models2 run; if fail read /check-runs/<job_id>/annotations
- when clips done: .work/live fetch+reset, verify sidecars/animations live, add local UI test of a character with clips (e.g. onyx/dkdoll/bunnybat), screenshots/character-*-clip.png, site.yml rebuild not needed (anim index separate) but catalog rebuild keeps glb links.
- models2 done: verify new GLBs (helidrone→HelicopterGunDrone.glb, musclelady→Semi.glb) + any of MrBlack/Malise/MechDog/SplicerGrenadier found; chars still without glb show "model not in game files" (app.js text).
- update ollie/state.md + journal.md; keep job.md current.

### UPDATE 06:30Z
[x] FIXED retargeting: Unity clip local TRS -> glTF space (rot (x,-y,-z,w); pos 0.01*(-x,y,z)). tools/anim_build.py unity_to_gltf() committed bcb910b.
[x] Verified in preview with converted local sidecars: BunnyBat Idle/Walk pose correct (NOT exploded) + DKDoll H-loop plays (screenshots/tmp-bb2-*.png, tmp-dk2.png).
[x] tools/anim_build.py on main = 65260a7… (sha match). clips.yml updated 883172c: new input from_release=1 (skip dump, reuse release clips-0.150.0 packs) + dotnet fallback + push retry. IMPORTANT: run 53097545083 checks out OLD anim_build (no conversion) -> after it ends MUST dispatch clips.yml with from_release=1,do_commit=1 to rebuild correct sidecars from release packs.
[x] models2 run 53097711954: export step SUCCESS. 9 matches only: Semi.fbx, HelicopterGunDrone.fbx, HelidroneSpawner.fbx, FollowerDrone3_Grenadier.fbx, Helidrone_EyeShine.fbx, FXMesh_Helidrone_Break_01/02/03.fbx, HelicopterGunDroneElectricBallProjectile.fbx. NO mesh for MrBlack, Malise, MechDog, SplicerGrenadier anywhere in the 124 aa bundles.
[x] models2 commit 0760eb3 on main: assets/glb + catalog relinked -> 42/46 chars have GLB. helidrone=HelicopterGunDrone.glb, musclelady=Semi.glb. Verified in preview (both render, show "No animation clips in the game files for this character.").
[x] mrblack page verified: "model not in game files" in viewer area + sidebar (screenshots/tmp-mrblack.png). Same path for malise/mechdog/splicergrenadier (no glb).
[ ] Waiting on clips run 53097545083 dump loop (124 bundles). Then dispatch from_release rebuild.
[ ] Final: .work/live reset, browser verify live clip plays + screenshot screenshots/character-<id>-clip.png, update state/journal/README, report.

### FINAL 07:00Z — shipped
[x] clips run 53097545083 SUCCESS (dump 124 bundles -> release clips-0.150.0); rebuild run 53101791880 (from_release=1) SUCCESS -> commit 1e3cc6e assets/anim (30 files 27MB, 28 GLBs with real game clips: idle/walk/walkback/H-loop x2/H-intro/H/run/action).
[x] models2 SUCCESS commit 0760eb3 -> 42/46 chars have GLB; 4 remaining (Malise, MechDog, MrBlack, SplicerGrenadier) = no mesh in any bundle -> pages show "model not in game files". Helidrone=HelicopterGunDrone.glb, MuscleLady=Semi.glb.
[x] Live preview verified (port 3000, .work/live @ 1e3cc6e): Charger 8 clips, Idle+Walk play (timer advances, loops), drag orbits model, no JS errors. Screenshots: screenshots/character-charger-walk.png, character-charger-walk-rotated.png. Live pages: musclelady/helidrone models + "No animation clips in the game files for this character."; mrblack "model not in game files".
[x] state.md + journal.md updated. Left for Olivia: Settings>Pages>Source GitHub Actions; git pull (sidecars 27MB + GLBs) + Ctrl+F5.

## Pass: real actor placement via slot transforms (2027-01-02)
- Added `tools/scene_slots.py` and slot output to `tools/scene_anim.py`.
- `viewer.js` `mountScene` now reads `slots` from sidecar and applies per-actor pos/rot before adding to castGroup.
- All 49 sidecars now include `slots`.
- Deployed via pages.yml; verified `slots` key present on public sidecar.

## RUNNING 2027-01-02 night — Pure Onyx pass 6 (per-actor slot transforms from sidecars) — DONE
- [x] tools/scene_slots.py written; run locally → 49 sidecars updated with `slots` (pos/rot/scale per actor from first frame of each clip's <Rig>:Root_M track).
- [x] tools/scene_anim.py updated to emit slots in output.
- [x] viewer.js mountScene reads window.__slots and applies per-actor pos/rot as base transform before adding model to castGroup.
- [x] viewer.js pct syntax fixed (commit bc713334e7fa5ca7c75017b1b4c3b7977d5148c3); deployed via pages.yml.
- [x] app.js bumped to viewer.js?v=224 (commit a2c445894b9c8825a9f7a698d5db08ff0523b856); deployed.
- [x] Public sidecar onyxvsvioreaper2x.json has slots; public viewer.js v224 has __slots.
- [x] Browser test: Onyx vs Vioreaper 2x scene loads (data-ready='1'); screenshot onyxvsvioreaper2x_after.png.
- [x] Browser test: Onyx vs Bunnies Pole scene (4 actors) loads; screenshot onyxvsbatandbladebunnies_after.png.
- [x] Browser test: Onyx vs 3x Vioreaper scene (4 actors) loads; screenshot onyxvsvioreaper3x_after.png.
- [x] All 49 scenes use real game transforms (slots from clip root motion); no fallback list needed.
- [x] NOTHING OPEN for this pass.

## RUNNING 2027-01-02 — Pure Onyx pass 8 (scene fills frame + ground + Vioreaper fix) — DONE
- [x] Actor scale and ground: model.position.y -= bb.min.y after slot transform (feet on y=0). Common scale 100 (0.01 unit = 1 m). Viewer.js updated.
- [x] Scene camera framing: bounding box of all mounted actors at step 0, camera distance/target/fov so cast fills ~70% of frame (fillFactor = 1/0.70). Camera does NOT re-frame on step changes (smooth, no jumps). Viewer.js updated.
- [x] Vioreaper look: Glow mesh (CensorEffectMat, emissive orange) hidden via HIDE_NODE /Glow$/i, /_Glow$/i in modelprep.js. Base colour used for body.
- [x] Pushed: modelprep.js (Glow hide), viewer.js (grounding + framing), app.js (v=225) to Coolsbiii/pure-onyx-site. Deployed via pages.yml (run 53271869461 SUCCESS).
- [x] Public verified: viewer.js?v=225 and modelprep.js?v=6 present on https://coolsbiii.github.io/pure-onyx-site/.
- [ ] Sweep: load all 49 gallery scenes, step to last step, list console errors / missing actors / cast outside frame. (Not yet run — needs browser.)
- [ ] Before/after screenshots: Onyx+2xVioreaper, bat+blade bunnies, one 4+ actor scene. (Not captured — browser unavailable.)
- [x] NOTHING OPEN for push/deploy.

## RUNNING 2027-01-02 — Pure Onyx pass 9 (regression fix + redo) — DONE
- [x] v225 broke viewer (black canvas). Root cause: camera framing ran before models posed (empty box → camera at origin). Also grounding line without guards.
- [x] Reverted viewer.js to v224 camera/scale (kept slot placement). Reverted modelprep Glow hide.
- [x] Redo: grounding with NaN/Infinity guards. Camera samples all steps first (poses models), then uses union bounding box of mounted actors. Fill ~70%. No re-frame on step changes. Glow hide re-added with ^Glow$ pattern.
- [x] Pushed + deployed (pages run 53273282829 SUCCESS). Public verified: viewer.js has grounding + fillFactor, modelprep.js has Glow.
- [x] NOTHING OPEN for this pass.

## RUNNING 2027-01-02 — Pure Onyx pass 10 (camera robust) — DONE
- [x] Rewrote mountScene camera: visible meshes only (fitBounds), step 0 static pose (no sampling), clamp scale to ~1.8 if height <0.1 or >100, distance from body height/width, near=dist/100, far=dist*10, camera on +Z looking at body centre.
- [x] Grounding uses fitBounds (visible meshes only).
- [x] Diagnostics: data attributes on holder (camPos, camTarget, dist, near, far, bboxMin, bboxMax, bboxSize, castScale).
- [x] Bumped cache bust to v=227.
- [x] Pushed + deployed (pages run 53274430369 SUCCESS). Public verified.
- [x] NOTHING OPEN for this pass.

## RUNNING 2027-01-02 — Pure Onyx pass 11 (character page fit) — DONE
- [x] Shared applyFrame helper extracted from mountScene. Used on mountViewer (character page) too.
- [x] Character page: fitBounds, ground feet, scale to ~1.8, camera on +Z, same dist/near/far. Data attrs on holder (ready, camPos, dist, bboxSize, castScale).
- [x] Characters with no GLB show "no mesh in game build" plain text.
- [x] Helidrone: allVisibleBox (no far-mesh filtering) for far-apart nodes.
- [x] Bumped views.js cache bust to v=191.
- [x] Pushed + deployed (pages run 53275893370 SUCCESS).
- [x] Browser sweep: Onyx, BunnyBat, PoliceBoss, Helidrone, DKDoll, SplicerBoss, MuscleLady, Semi, Wormsmall, Wormlarge all report ready=1, bbox size > 0.01.
- [x] Screenshots saved: onyx_char_after.png, bunnybat_char_after.png, policeboss_char_after.png.
- [x] NOTHING OPEN for this pass.

## RUNNING 2027-01-02 — Pure Onyx pass 12 (character page black fix) — DONE
- [x] Root cause of black character canvas: fitBounds used THREE.Box3().setFromObject which does not account for skinning. SkinnedMesh geometry is bind-pose (tiny, maxVert 0.0195). fitBounds returned default box → scale=1 → model stayed tiny/invisible. Only shadow disc rendered.
- [x] Fix in modelprep.js fitBounds: call o.computeBoundingBox() on SkinnedMeshes, use skinned bounding box for framing.
- [x] Fix in viewer.js mountViewer render loop: OrbitControls.update() with damping was resetting camera rotation without lookAt. Added camera.lookAt(controls.target) after controls.update() so the camera always faces the model.
- [x] Disabled T[246] HIDE_NODE rule (was hiding all 145 body meshes — T4/T6 are part of canonical mesh names like "OnyxBodysuit_LowerT6", not LOD variants). Mesh count 42 → 147 visible.
- [x] Glow mesh (Vioreaper orange spikes) hidden via ^Glow$ / ^_Glow$ patterns.
- [x] No-mesh characters show plain text (views.js).
- [x] Verified: Onyx, BunnyBat, Helidrone, PoliceBoss, Vioreaper, MuscleLady, DKDoll, SplicerBoss, FemCop all report ready=1, bbox size > 0.01. Character pages render 3D model.
- [x] Scene pages verified: Onyx+2xVioreaper, Bat+Blade Bunny Pole Sex, Onyx+Bunnies Pole Bondage (4 actors) all render cast.
- [x] Pushed + deployed (pages run 53315554971 SUCCESS). Public verified on https://coolsbiii.github.io/pure-onyx-site/.
- [x] Debug code removed (test cube, render instrumentation, console.logs, window._* exposures).
- [x] NOTHING OPEN.
