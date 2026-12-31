# PEACH — build the definitive big-ass tube, whole (night-shift build brief)

Treat this prompt as a night-shift order: read it top to bottom once, write the checklist in §10 into `ollie/job-peach.md`, then run its lines in order without stopping until the last line is ticked or the run allowance is dry. Multi-hour build. No questions, no confirmation gates, no half-way stops.

---

## 0 · Read first (before any code)

1. `AGENTS.md` and `ollie/state.md` in the project root — house rules, voice, persistent mode.
2. The proven neighbours — copy their shapes, do not reinvent them:
   - `FreakMobMedia/server.js`, `tools/run_all.py`, `tools/match.py`, `tools/hosts/`, `.github/workflows/catalog.yml` — catalogue merge, COMPILATION_RE filter, fuzzy dedupe (token Jaccard / shared-ratio / runtime ±5 s), `/api/diag`, data commit step.
   - `AssParade/server.js`, `tools/`, `.github/workflows/catalog.yml` — stream proxy that returns `206 video/mp4` with Range pass-through, host recon notes (porntrex 30+ filter, eporner, fullporner, faplane, allpornstream).
   - `Faphouse/scrape/build_catalog.py` and its workflow — targeted `git add data/` commit pattern, cached data.
3. House gotchas (do not re-learn the hard way):
   - Cloudflare-fronted tubes (topvid.tv, pornapes.com, beeg.porn) answer 403 to GitHub runners; at last recon allpornstream, pornstellar and hqporner did too. Build fail-over across ≥ 3 hosts from day one.
   - A FreeMilk preview of a fresh server app can 404 for a couple of minutes after `publish_preview` succeeds — the only proof is `inspect_website` on the preview link.
   - Container: 512 MiB RAM, ephemeral disk. Stream with backpressure, never buffer a whole file in memory. Persistent data lives in `data/*.json` in the repo, not on disk.
   - Server listens on `0.0.0.0` at `$PORT` (default 8080). A Dockerfile at repo top level makes it a server app. Pin `node:22-slim` and every dependency version; keep dependencies at zero or minimal.
   - Another chat in this project may be building a sibling site (ONYX) at the same time: stay inside `PEACH/`, never edit another repo, make only targeted edits to `ollie/state.md` and append-only edits to `ollie/journal.md`. If ONYX already exists, reuse its proven tool shapes by reading them — never edit them.
   - GitHub Actions is free on public repos. Scheduled crawl + push-triggered smoke are the engine.

---

## 1 · The order

Build **PEACH** — the internet's definitive big-ass tube: PAWG at its heart, every ethnicity welcome, the one filter that matters is a genuinely perfect big ass. Every full-length scene of its roster (Alexis Texas, Abella Danger, AJ Applegate, Kelsi Monroe, Jada Stevens, Anikka Albrite, Lela Star, Mandy Muse, Luna Star, Cherokee D'Ass, Pinky XXX and way more), free, fast, in the loudest, most joyful catalogue of its lane. Design at AAA level: cream-and-peach Y2K candy maximalism with guts — bento grids, sticker badges, squishy motion — not a red tube clone.

- Repo: `PEACH/` in the project root; public GitHub repo `Coolsbiii/PEACH`; tag `web_app` (server app).
- Stack, same house shape as FreakMobMedia/AssParade: plain Node `server.js` (no framework, zero-build SPA in `public/`, vanilla ES modules) + Python 3.12 crawler in `tools/` run by GitHub Actions, committed data in `data/*.json`.
- Publish target: FreeMilk preview via `publish_preview`. Verify with `inspect_website`.

Numbers that mean done:
- ≥ 80 verified performers in the roster — any ethnicity, all of them properly big-ass (PAWG, thick, bubble butt, latina thick, ebony thick, white thick — the lane is the ass, not the colour); ≥ 1,200 scenes live (stretch 2,500 — every extra hour pushes coverage further, keep crawling until sources are exhausted).
- 100% of scenes: runtime ≥ 20:00, full length, a real free MP4 stream verified (200/206, `video/mp4`), in-lane (big-ass tags/title or roster attribution), zero compilation titles, zero duplicate scenes.
- Every performer with ≥ 1 scene has a profile page. Every page in §6 built and wired.
- CI green; inspector walkthrough clean on the preview at phone (390×844) and desktop (1440×900).

---

## 2 · How to run a several-hour shift

- First action: create `ollie/job-peach.md` with the §10 checklist verbatim; add lines as work reveals them. Tick each line the moment it lands, never at the end.
- No questions to anyone, no confirmation gates. Ambiguous → most useful reading, ship it.
- Commit at every landed milestone with the house's commit style (`git_commit` with paths), push to the public repo, and update `ollie/journal.md` (one line) + the PEACH thread in `ollie/state.md` (real numbers, not "in progress").
- Two attempts per source, then route around and record it in `data/status.json` and the job file. A third retry is an answer.
- Never claim a check that did not run. Read failed CI logs with `github_checks` before any retry.
- While CI runs (minutes), write the next component — never idle, never poll in a loop.
- If the chat gets paused, `ollie/job-peach.md` is the resume point: first unticked line, no restart.
- Rough lane budget so the shift genuinely fills hours: phase 0-3 ≈ 60 min, crawler + first catalogue run ≈ 60-90 min, coverage pushing runs for hours in the background (loop while building), UI ≈ 90-150 min, QA ≈ 40-60 min.

---

## 3 · Brand and art direction — "the whole cake, not a slice"

- Name: **PEACH**. Tagline: "Thick is the point." Voice: loud, cheeky, warm, confident — a block party, not a boardroom. It calls its catalogue "the stash", scenes "the whole cake", performers "the stars". Never corporate, never a disclaimer, never mean.
- Palette (`css/tokens.css`):
  - `--bg` #FFF3E4 cream · `--ink` #191114 ink · `--peach` #FF7A59 primary · `--coral` #FF3E6C hot accent
  - `--butter` #FFD166 highlight · `--mint` #B8F2D8 sticker · `--line` #191114 (2 px ink borders)
- Type (self-hosted woff2, OFL fonts, `download_file` the files; preload the display weight):
  - Display: **Bricolage Grotesque** 800 — big, blunt, tight-tracked headlines
  - Body: **DM Sans** 400/700
  - Labels/numbers: **DM Mono** 400/500 — durations, counters, sticker text
- Layout language: bento grid home (big tile = hero cover, two stacked medium tiles, stat tiles, shelf tiles; collapses to one column on phone); chunky rounded cards (radius 28 px) with 2 px ink borders and a hard 4 px offset shadow that lifts on hover; rotating sticker badges ("PAWG APPROVED", "60+ MIN", "NEW DROP"); ticker-tape marquee band; pill filters; polka-dot paper background texture; radial peach bloom behind the hero.
- Home hero = **Cake of the Day**: bento's big tile, deterministic per-day pick (hash of date), poster image + oversized Bricolage title + runtime + hot-coral PLAY button; the marquee ticks "FULL LENGTH · BIG ASS · ALL COLORS ·" underneath.
- Signature effects (all bounded, all `prefers-reduced-motion`-safe): sticker wiggle on hover (rotate -3° → 2°), squish hover on buttons (scale 1.03 → 0.97 press), spring ease on card lift (cubic-bezier(0.34,1.56,0.64,1)), one-time hero sticker pop-in, 160 ms page fade. No confetti, no emoji chrome.
- Cards: 16:10 poster, 28 px radius, 2 px ink border, sticker corner badge when new or 60+, mono duration pill always visible; hover = lift + hard shadow + "WATCH THE WHOLE THING" pill; skeleton shimmer matches card dimensions exactly (no CLS).
- Copy samples (microcopy, use this register): age gate "18+ only. Bring your appetite."; empty search "No cake on this shelf."; 404 "This one rolled away."; loading "Warming up the stash…"; footer line "Every scene full length. Every star 18+."
- Never: purple gradients, tube-red, popup ads, autoplay with sound, external CDNs, emoji in UI chrome.

---

## 4 · Architecture

Repo tree (one concern per file):
```
PEACH/
  Dockerfile            # node:22-slim pinned; npm ci --omit=dev if deps; CMD node server.js on 0.0.0.0:$PORT (8080 default)
  package.json          # pinned; scripts: start, smoke
  server.js             # plain Node http; static public/ + API + stream/thumb proxies + sitemap/robots + SPA catch-all routes
  config.js             # all constants in one block: PORT, RUNTIME_FLOOR=1200, PAGE_SIZE=48, host whitelists, TTLs, limits
  data/scenes.json      # canonical catalogue (schema in §5)
  data/models.json      # roster + derived stats
  data/status.json      # crawl report (per-host counts, errors, timings, coverage)
  data/sources.json     # host registry: name, page pattern, resolver type, enabled, priority
  public/index.html, public/css/{tokens,base,layout}.css, public/css/components/*.css
  public/js/{main,router,api,store,dom}.js, public/js/ui/*.js, public/js/views/*.js, public/fonts/, public/img/
  tools/roster.txt, tools/catalog.py, tools/hosts/<host>.py, tools/match.py, tools/run_all.py, tools/verify.py
  tools/requirements.txt  # pinned
  .github/workflows/catalog.yml, .github/workflows/smoke.yml
  scripts/smoke.sh
  README.md
```
- `config.js` holds every magic value (floor, page size, host whitelist, timeouts 8 s connect / 20 s headers, max 4 redirects, max 8 concurrent upstream streams, thumb cache dir `/tmp/thumbs`, TTLs). Comment each with what it depends on.
- API contract (all JSON except proxies):
  - `GET /api/scenes?page=1&per=48&q=&performer=&tag=&dur=20-30|30-45|45-60|60-&sort=new|long|az` → `{page,total,pages,scenes:[card]}` (per clamped ≤ 60; every param length-capped)
  - `GET /api/scene/:slug` → full scene + `related[10]` (same performer first, then shared tags)
  - `GET /api/models?letter=&q=` → `[{slug,name,count,minutes,thumb}]` · `GET /api/model/:slug?page=` → profile + paged scenes
  - `GET /api/tags` → `[{tag,count}]` · `GET /api/random` → `{slug}` · `GET /api/stats` → totals
  - `GET /api/stream/:id` — Range proxy: resolves the fresh direct MP4 from the stored host page (per-host resolver, RAM TTL cache 10 min), follows ≤ 4 redirects, pipes upstream→client with backpressure, passes `Range`/`Content-Range`/`Accept-Ranges` through, aborts on client disconnect, 502 JSON on upstream death. `?probe=1` returns `{status,mime,bytes}` without streaming the body.
  - `GET /api/thumb/:id` — whitelisted thumb fetch, `/tmp` disk cache, 302 to an inline SVG placeholder on failure (never a broken image).
  - `POST /api/report` `{id,source,note}` → 202, appended to `/tmp/reports.jsonl` and counted in diag.
  - `GET /api/diag` → data counts, last crawl, per-host health, report count — the house probe.
  - `GET /sitemap.xml`, `GET /robots.txt`, static legal pages and SPA routes served as their own paths (§6) with the SPA shell.
- Server routes are real paths (no hash routing): `/scenes`, `/watch/:slug`, `/models`, `/model/:slug`, `/tags`, `/tag/:tag`, `/search`, `/favorites`, `/history`, `/random`, `/2257`, `/dmca`, `/terms`, `/privacy`, `/contact`; unknown path → in-brand 404 status 404.
- Fail closed at boundaries: corrupt JSON → empty collection + diag error, never garbage; invalid page/params → clamped; unknown id → 404 JSON.

---

## 5 · Catalogue — every full-length scene of every roster performer

This is the core of the job; the UI is worthless without it. The catalogue is built FROM free hosts, filtered by the roster, the lane and runtime — the proven pipeline.

1. **Roster** `tools/roster.txt`, one `Name | alias1,alias2` per line. Seed (25, verified big-ass performers across ethnicities, all adults): Alexis Texas, Abella Danger, AJ Applegate, Kelsi Monroe, Jada Stevens, Anikka Albrite, Lela Star, Mia Malkova, Ivy Lebelle, Mandy Muse, Sara Jay, Kiara Mia, Cherokee D'Ass, Pinky XXX, Cassidy Banks, Skylar Vox, Luna Star, Savannah Bond, Christy Mack, Phoenix Marie, Kendra Lust, Brandi Bae, Larkin Love, Esperanza Gomez, Jynx Maze. Expand to 80+: harvest performers seen in matched scenes, "related/similar models" blocks on host pages, host PAWG/big-ass tag directories and "PAWG"-titled series casts — any ethnicity, the only admission test is a genuinely big ass (big-ass / bubble-butt / thick / pawg taxonomy or a known big-ass career). Never invent a name or a bio fact.
2. **Hosts** (in `data/sources.json`, priority order; a working scraper module per host in `tools/hosts/`): porntrex (model search + 30+ min filter + PAWG tag), eporner (per-query pages, direct MP4s in page JSON), fullporner (model search, full-length only), then any of faplane / allpornstream / other hosts from the AssParade recon that answer runners. Every scraper: pinned UA, 1-2 s polite delay, bounded paging (max pages per performer per run), retry ×2, parse via bs4/lxml, fail closed on layout change (log to status.json, return []).
3. **Hard filters** (constants in one block): `RUNTIME_FLOOR = 1200` s (20:00) — every scene ≥ floor; reject compilations from the FreakMobMedia COMPILATION_RE family (`compilation|best of|best-of|vol.?\s*\d|mix\b|mega|collection|episode|part \d|#\d+`); require performer attribution (title/tag/model-page match against roster name or alias, case/diacritic-insensitive); lane gate — a scene from a non-roster source keeps only if its title/tags hit the big-ass taxonomy (`pawg|big ass|big-ass|big butt|bubble butt|phat ass|thick|thicc|booty|curvy|bbl`), while roster performers pass by attribution.
4. **Dedupe**: canonical key = normalised performer+title tokens; merge when token-Jaccard ≥ 0.82 and runtime ± 5 s and performer overlap — same rules as FreakMobMedia's matcher. One canonical scene, `sources[]` carries every host copy sorted by quality (1080p > 720p > other, then host priority); dead primary fails over to the next source at request time.
5. **Schema** `data/scenes.json`: `{generatedAt, floorSeconds, scenes:[{id (12-hex sha1 of canonical key), slug (kebab, ≤ 72 chars), title, performers:[slug], runtime (s), date, studio, tags:[], sources:[{host, page, quality, mime}], thumb, addedAt, verified:{at,status,mime,bytes}}]}`. `data/models.json`: `{slug, name, aliases, count, minutes, thumb}` derived by `run_all.py`; never hand-edited.
6. **Crawl workflow** `.github/workflows/catalog.yml`: triggers `schedule` (every 8 h), `workflow_dispatch` (inputs: shard, force), `push` on `tools/**`. Python 3.12. Each run crawls ONE roster shard (cursor in `data/crawl-state.json`, 2 shards = full roster cycle per 16 h), merges into the existing `data/scenes.json` (never wipes scenes discovered by earlier runs), rotates `verify.py` over 100 scenes per run, writes `data/status.json` (per-host counts, errors, timings, per-performer coverage, scenes added this run), then commits ONLY `data/` via targeted `git add data/` with `git pull --rebase` first and push-retry ×2. `timeout-minutes: 25`; whole run comfortably under 18 min. A Cloudflare 403 on a host → mark it degraded in status, keep going on the others (route-around: www/non-www, alternate UA, or a Playwright-chromium fallback capped at 10 page fetches per run).
7. **Verify** `tools/verify.py`: HEAD/range probe each sampled scene's resolved MP4 (200/206 + `video/*`); mark verified; two consecutive misses → scene dropped from the live index (source kept in status). Summarise pass rate in CI output.
8. **Smoke CI** `.github/workflows/smoke.yml` on every push: asserts over data (schema, floor, unique slugs, no compilation titles, every scene ≥ 1 source, every model has ≥ 1 scene), boots `node server.js`, curls the matrix in `scripts/smoke.sh` (home 200, `/api/scenes` total ≥ 100, sample `/api/scene`, `/api/stream/<id>?probe=1` 206 `video/mp4`, `/api/random` 200, sitemap valid XML, `/api/diag` 200), fails red on anything.

---

## 6 · The site — every page, every flow

Build all of these; none may ship as a placeholder.

- **Age gate**: first visit only; fullscreen cream + ink-bordered card, PEACH wordmark sticker, "18+ — let me in" (coral) and "Leave" (→ google.com); remembers in localStorage; blurred home behind the gate.
- **Header** (sticky): cream bar that gets its ink 2 px bottom border on scroll; wordmark left, nav (Scenes · Models · Tags · Random), right: search, favorites count, ⌘K hint; mobile: wordmark left, search + fullscreen sheet menu right. Skip-to-content link.
- **Home** (`/`): bento grid — Cake of the Day big tile; two medium tiles (Long & uncut 60:00+ pick, New drop pick); stat tiles (scenes · stars · total hours); ticker marquee; shelves (horizontal snap rails, sticker index, "View all →"): New drops (newest 12) · The 60+ club · All colors, all cake (one card per ethnicity-tag mix of matched scenes — a mixed shelf, not sorted by race) · PAWG hall of fame (top stars by count) · 30+ min shelf · tag chip wall.
- **/scenes**: filter bar (q, performer autocomplete, duration pills 20–30 / 30–45 / 45–60 / 60+, tag chips incl. PAWG, sort new / longest / A–Z, active-filter chips with ×, clear all), 2-up mobile / 4-up desktop grid, pagination 48/page synced to `?page=` via `pushState` (back/forward works), skeletons, empty state.
- **/watch/:slug**: cream theater; 16:9 native `<video controls playsinline preload="metadata">` on `/api/stream/:id` (poster from thumb proxy); spinner while loading; if stream errors → automatically swap to the next source as an embed mirror with a toast "Switching to mirror"; resume position every 5 s to localStorage + "Continue from 12:34" pill on the poster when 40 s < progress < 95%; below: overline (SCENE N · MM:SS · date), Bricolage title, performer plaques (→ profile), tag chips, share row (copy link with toast, X intent), host credit line ("Full length — streaming from <host>"), report link (POST /api/report + toast); sidebar/under: Up next rail (same performer → shared tags); hotkeys Space, ←/→ 5 s, F, M, N next, R random, S save.
- **/models**: performer grid (portrait, name, scene count, total minutes), search, A–Z index jump chips, sort by count / name. **/model/:slug**: profile — large portrait, Bricolage name, stat plaques (scenes, total minutes, sources), paged scene grid, related stars. (Bio = facts only: counts + derived stats. No invented biographies.)
- **/tags** index and **/tag/:tag** grid page (PAWG, big ass, bubble butt, thick, latina, ebony, white — whatever the data holds).
- **/search?q=**: instant results (250 ms debounce) using the same grid.
- **/favorites** (localStorage, empty state with CTA) and **/history** page + Continue-watching rail on home.
- **/random**: 302 to a random scene (also the header dice button).
- **Command palette** (⌘K / Ctrl+K / "/"): jump to scenes, models, tags; arrow + enter; Esc; focus trap.
- **Static pages**: `/2257`, `/dmca`, `/terms`, `/privacy`, `/contact` — real copy: 2257 statement with config contact, DMCA agent mailto, terms, privacy; every page states "All performers are 18+ adults". **Mega footer**: 4 columns, tagline, 18+ badge, © PEACH.
- **404** in brand + search + random CTA.
- **SEO & PWA**: `/sitemap.xml` generated from data (scenes, models, tags, static, `<lastmod>`), `/robots.txt` with sitemap URL, canonical + OG/Twitter meta + per-watch-page JSON-LD `VideoObject`, `theme-color` #FFF3E4, `manifest.webmanifest`, icons via `generate_icon` (peach chevron mark, ink on cream).
- Design system files: `css/tokens.css` (palette, spacing 4/8/12/16/24/32/48/64/96, type scale 12/13/15/18/24/32/44/64/96 clamped, radii 28 px cards / pills, borders 2 px ink, hard shadows, spring easing), `base.css`, `layout.css`, per-component css; JS modules one concern each (~12-line functions, nothing elided, no TODO): `router.js` (pushState mount/unmount, scroll restore), `api.js` (8 s timeout, one retry, abort on unmount), `store.js` (favorites, history, age gate, guards), ui + views modules per §6.
- Icons: hand-made inline SVG sprite, 1.5 px stroke, 24 px. No icon library, no CDN, no framework.
- Accessibility: focus-visible ink ring (with coral offset) everywhere, aria-live toasts, ≥ 4.5:1 contrast for body text (ink on cream is ~15:1 — keep coral text off cream for body copy), full keyboard paths, reduced-motion kills sticker wiggle, lifts, marquee and pops.
- Performance budgets: first-load JS ≤ 80 KB gzipped, CSS ≤ 60 KB raw, images lazy + `decoding=async` + fixed 16:10 aspect-ratio boxes, fonts `font-display: swap`, CLS < 0.05, LCP < 2.5 s on preview, animations transform/opacity only.

---

## 7 · Verification and QA — prove it

1. `scripts/smoke.sh` matrix green on every push (see §5.8), and run the same curl matrix against the preview.
2. `inspect_website` on the preview link, phone viewport, full walkthrough in one report: age gate → home bento + shelves (all render, counts > 0) → scroll bottom → open a scene → media plays (report request status + readyState) → Up next → model page → phases of search/filter/paginate → favorites survive reload → 404 page → zero console errors, zero broken images, no horizontal overflow. Fix everything reported; re-inspect until clean. Keep the report's screenshots.
3. Desktop-width inspector pass (1440) on home/watch/models.
4. `publish_preview` after every milestone and once more at the end.

---

## 8 · Shared project housekeeping

- `ollie/journal.md`: append one line per milestone (`- YYYY-MM-DD · PEACH: what landed · next step`) — never edit an old line.
- `ollie/state.md`: keep/refresh the PEACH thread with real numbers (scenes, stars, coverage %, preview link). Targeted edits only; another chat may be editing too.
- README.md: architecture map, API table, how to add a performer to the roster, how the crawl/dedupe/verify pipeline works, how to run locally (`node server.js`), env vars (`PORT`), CI overview.
- No API keys are needed anywhere (public scraping only) — do not invent a key requirement.

---

## 9 · Failure table (memorise)

| Symptom | Cause | Fix |
|---|---|---|
| Host 403 in Actions | Cloudflare vs runner IPs | mark degraded in status, fail over to next host, Playwright fallback capped |
| preview 404 right after publish | FreeMilk propagation | wait, re-check via `inspect_website`, never panic-debug the build |
| stream dies mid-play | upstream signed URL expired | resolver TTL 10 min, fresh resolve per request, fail over to source #2 |
| CI red on smoke floor | a scene below 20:00 or dup slug | fix filter/dedupe, re-run before more crawling |
| preview 502 on stream | memory backpressure | pipe, never buffer; cap 8 concurrent streams |
| catalogue shrinks after a run | crawl wiped data | merge by canonical key, never rewrite from a single shard |
| in-lane gate too loose | flat scenes from tag noise | require big-ass tag AND roster attribution for non-roster leeches; audit 20 random scenes by tag/title before each major crawl push |

---

## 10 · The job checklist (copy verbatim into `ollie/job-peach.md`, then tick)

- [ ] 0. reads done (AGENTS.md, state.md, FreakMobMedia / AssParade / Faphouse neighbours; ONYX tools if present)
- [ ] 1. repo `PEACH/` scaffolded (package.json, Dockerfile, .gitignore, server.js skeleton, public/, tools/, workflows); public GitHub repo Coolsbiii/PEACH; first push; `web_app` tag
- [ ] 2. design prototype live on preview: tokens/base/layout CSS, logo + icon, header, bento hero, shelf rail, card, footer (polish pass later)
- [ ] 3. `tools/roster.txt` seeded (25 names) and expanded to ≥ 80 verified big-ass performers across ethnicities (each with ≥ 1 real scene found)
- [ ] 4. scrapers for porntrex + eporner + fullporner in `tools/hosts/` with fixtures and bounded paging; `data/sources.json` registry
- [ ] 5. catalogue v1 committed: ≥ 300 scenes, floor 20:00, lane gate, compilations filtered, deduped, schema valid
- [ ] 6. coverage loop running in Actions: shards rotate, merged data grows run over run until ≥ 1,200 scenes live (stretch 2,500) or sources exhausted; per-performer coverage logged
- [ ] 7. `verify.py` probing sampled scenes: pass rate reported; dead scenes pruned after two misses; `data/status.json` written
- [ ] 8. `server.js` complete: all `/api/*` routes of §4, Range stream proxy, thumb proxy + placeholder, sitemap/robots, SPA paths, 404
- [ ] 9. every view of §6 built and routed: age gate, header, home bento, scenes, watch, models, model, tags, tag, search, favorites, history, random, command palette, 404, static legal pages, toasts, skeletons, empty states
- [ ] 10. watch page proven on preview: native stream plays (readyState ≥ 2), resume pill works, mirror fallback wired, hotkeys, Up next rail
- [ ] 11. SEO + PWA: sitemap.xml (curl-verified), robots, OG/meta, JSON-LD, manifest + icons + theme-color
- [ ] 12. CI green: `catalog.yml` (cron + dispatch + push; ≤ 25 min timeout) and `smoke.yml` (schema + curl matrix + stream probe)
- [ ] 13. QA: 390×844 and 1440×900 — no overflow, no console errors, no broken images, focus rings, reduced-motion honoured
- [ ] 14. `inspect_website` full walkthrough on preview clean (screenshots kept); all findings fixed and re-checked
- [ ] 15. README complete; `publish_preview` final; final message: preview link + scenes / stars / coverage numbers

---

## 11 · Definition of done

The job is done only when every checklist line above is ticked and true: ≥ 1,200 full-length big-ass scenes across ≥ 80 stars of any ethnicity streaming from verified free sources, a cream-peach candy-brutalist stash that looks like an agency built it, CI green, inspector clean at phone and desktop, preview published, memory files updated.
