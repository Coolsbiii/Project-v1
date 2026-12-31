# PEACH — night-shift job

Build PEACH, the big-ass tube, whole. Brief is in the prompt; this file is the resume point.
Status: BUILT AND LIVE 2026-12-30 (small hours) — catalogue cycling in Actions, one lit-screen confirm open.

- [x] 0. reads done (AGENTS.md, state.md, FreakMobMedia / AssParade / Faphouse neighbours; ONYX tools if present)
- [x] 1. repo `PEACH/` scaffolded (package.json, Dockerfile, .gitignore, server.js, public/, tools/, workflows); public GitHub repo Coolsbiii/PEACH; first push; `web_app` tag
- [x] 2. design prototype live on preview: tokens/base/layout CSS, logo + icon, header, bento hero, shelf rail, card, footer
- [x] 3. `tools/roster.txt` seeded and 110 names across ethnicities; 107 with real scenes found
- [x] 4. host scrapers in `tools/hosts/` (kvs parser for porntrex/fpo/faplane; eporner + fullporner kept as discovery) with bounded paging; `data/sources.json` registry
- [x] 5. catalogue v1 committed: floor 20:00, lane gate, compilations filtered, deduped, schema valid
- [x] 6. coverage loop running in Actions: roster cursor rotates, merged data grows run over run — 5,831 scenes / 107 stars at last run
- [x] 7. `verify.py` probing sampled scenes: pass rate reported, dead scenes dropped after two misses, `data/status.json` written
- [x] 8. `server.js` complete: all `/api/*` routes, Range stream proxy (variant walk + bounded chunk + re-resolve), thumb proxy + placeholder, sitemap/robots, SPA paths, 404
- [x] 9. every view built and routed: age gate, header, home bento, scenes, watch, models, model, tags, tag, search, favorites, history, random, command palette, 404, static legal pages, toasts, skeletons, empty states
- [ ] 10. watch page proven on preview: endpoint answers 206 video/mp4 to `Range: bytes=0-` (8 MB chunk), but the `<video>` element sits at readyState 0 in the browser's background/static mode — one lit-screen confirm with Run
- [x] 11. SEO + PWA: sitemap.xml (4,054+ urls), robots, OG/meta, JSON-LD, manifest + icons + theme-color
- [x] 12. CI green: `catalog.yml` (cron + dispatch + push; 40 min timeout, 13 min typical) and `smoke.yml` (schema + curl matrix + stream probe) pass
- [x] 13. QA phone 393 and desktop 1280: no overflow, no JS errors, identical layout rules, reduced motion honoured
- [x] 14. two `inspect_website` walkthroughs on the preview; every finding fixed and re-checked
- [x] 15. README complete; preview published

## Open after this shift
- Lit-screen playback confirm (Olivia taps Run).
- Inspector nits left: hero tile has no sticker badge (design call), models grid is one long page (107 cards), thumb fallback is a flat peach tile rather than art.
- Coverage keeps climbing on the 8-hour cron; add hosts if more lanes are wanted.
