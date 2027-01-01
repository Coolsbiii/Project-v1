# AssParade night shift — get the remaining scenes (2026-12-31)

Goal: push the AssParade clone from 718 to as close to the full 1097 as the free web allows —
every scene FULL LENGTH (30:00+), NO duplicates, NO compilations. Preview:
https://assparade-nkbq--preview.freemilk.app · repo Coolsbiii/AssParade (public web_app).

State at end of shift: **937 published (85% of 1097), unique ids/titles, 0 compilations.**
Live data at c644d70 (CI run 39, generated 01:36Z) = 937; run 38 at 7781286 hit 938 but carried false
PornOne sources (generic titles), fixed by the gate in c622543. Run 39: +9 added, −7 dropped (pt/mg/ph/ps
host churn), 4 new PornOne-only scenes (9182011, 9137701, 9140851, 9140601) + 1 extra po source (9150231).

## 2026-12-31 shift 2 — "every official scene"

- [x] 20:00 floor: studio-short official scenes (21-29 min) publish at their true runtime; no-runtime rows
      (API length 1) match by cast + title on a 30:00+ copy (match.publishable / UNKNOWN_DUR_S / MIN_SCENE_S).
- [x] relaxed match pass: copies whose runtime drifted 10-120 s, accepted only on cast-in-title + strong
      title overlap (sim >= .45) with a unique winner — +75 scenes in one run (860 → 935).
- [x] pussyspace.com host (kind embed; classic-ass-parade pager + search + per-name sweep; coarse minute
      runtimes widen the window in match.py; watch page frameable, plays in its own JS).
- [x] pornhub.com host (kind ph; search `&o=lg` longest-first + per-title; watch page mediaDefinitions mp4).
- [x] xhamster.com host (kind embed; /embed/<id> frameable; search + per-name sweep; exact card runtimes).
- [x] tnaflix: 60-page keyword walk, 2-page per-name search, per-title sweep (exact card durations).
- [x] catalog.py: refuses a degraded API answer (740 rows / all runtimes 0) and keeps the cached 1097.
- [x] status.json: `relaxed` near-miss report (what a wider window would still find).
- [x] pornone.com host (kind po; search cards + per-title sweep only, PO_SLACK_S 20; watch page signed
      `<source>` mp4, server PO_MAX_BYTES 1 MB, Host rank 4). +6 scenes in local simulation (9182011,
      8857561, 9137701, 9140851, 9140601, 9145501). NO per-performer sweep: PornOne search is loose and
      unrelated uploads collide with studio runtimes (false matches).
- [x] PornOne match gate (match.py `_po_cover_ok`, PO_MIN_COVER 0.6): a PornOne card's slug
      words must cover the studio title (raw words, 4-letter stem fuzzy). Run 38 (no gate) showed
      why: generic PornOne titles ("big ass", "fuck ass", "sweet ass") rode runtime coincidences
      onto unrelated scenes. Run 39 (c622543) rebuilt clean: po used by 5 scenes, all plausible
      (9182011, 9137701, 9140851, 9140601 sole; 9150231 extra).

## Still open (next shifts) — 160 scenes

- 148 long missing: 2005 16, 2006 25, 2007 19, 2008 15, 2009 21, 2010 5, 2011 6, 2012 8, 2014 3, 2016 6,
  2017 7, 2022 10, 2025 7, 2026 5, rest 1-2. Plus 12 rows whose studio runtime is still missing (dur=1).
- Leads not yet built: SpankBang (title sweep gave only +1 dubious; full name sweep ~16k watch fetches too slow) / Nuvid / SunPorno / PornDoe (both 0 new) sweeps; pussyspace `f=dur` longest-first
  listing and `/ass-parade/` category (2,004 items); lower relaxed bar on cast-in-title (sim .3) — riskier;
  the 12 dur-1 scenes need a runtime source (official page 404s from runner).
- 403 from runners: hqporner, allpornstream, pornstellar; pussyspace 403 on some runner IPs (AWS), fine on Azure.
- CI 34-52 min against a 70-min ceiling (increase only with reason).

## Done this shift

- [x] megatube BangBros network sweep — /bangbros.porn-review via AJAX from=NN (mg hits 818)
- [x] freepornvideos per-performer path-paged sweep — /de/search/<slug>/N/ (fv hits 390)
- [x] hooporn.com AssParade category /category/assparade/1..4 (hp 12 hits, server kind hp)
- [x] txxx.com host module (search ?s=, KVS flashvars) — 0 items from GitHub runners
- [x] title_sweep.py second pass kept (42k items per run)
- [x] pussyspace probe (.github/workflows/probe.yml + tools/probe_ps.py): runner gets the Cloudflare
      Turnstile page; phone browser: player POST /get/player/xv/ → reversebuffer → signed m3u8.
- [x] CI green on every push (26-41 min each; 45→55 min ceiling, syntax check step added).

## 2026-12-31 shift — other methods (xvideos / xnxx / tnaflix)

- [x] probe_ps workflow repurposed: tools/xv_probe.py + xv_probe.yml prints missing-scene breakdown
      and probes xvideos / tnaflix from a GitHub runner (both answer there).
- [x] xvideos.com host (server kind 'xv'): search ?k=<q>&durf=20min_more&sort=length (pages &p=N, 0-based),
      plus the Ass Parade channel feed /channels/ass_parade/videos/best/<page> (JSON, 580 cards, 36/page);
      cards print minutes only → watch page gives og:duration, og:title and /pornstars/ tags; watch page
      carries signed mp4 (setVideoUrlHigh/Low) — server extractor also falls back to raw mp4-cdn links.
      51 long items, 7 scenes use it; 106 title-sweep hits.
- [x] xnxx.com host (server kind 'xn', same extractor): /search/<q>/<page> pages, 79 long items,
      4 scenes; 15 title-sweep hits.
- [x] tnaflix.com host (server kind 'tn'): search ?what=<q>&page=N keyword pager (40 pages) + one
      relevance page per performer name (WANTS_NAMES) → 4,355 long items; watch page has signed mp4
      <source> tags (size=quality), server picks the biggest. 108 scenes use it — the biggest new lane.
- [x] title_sweep.py: per-title tasks now also for xvideos + xnxx (card minutes within ±180 s of the
      studio runtime → watch page check).
- [x] megatube AJAX pager tolerates up to 3 flaky pages instead of ending the walk (items back to ~30k).

## Still open at end of shift 1 (superseded by the list above)

- ~249 scenes missing, mostly 2005-2011: 2006 20/50, 2007 24/49, 2010 26/51, 2017 7/49 —
  by_year in data/status.json.
- pussyspace.com/classic-ass-parade (3,167 old-era vids): CF Turnstile + obfuscated HLS resolve.
- 403 from runners: hqporner, allpornstream, pornstellar; upornia + txxx return 0 items.
- TNAFlix lead not exhausted: per-performer sweep used page 1 only; profile pages /profile/<name> and
  page 2+ of ?what=<name> could add more (watch the 55-min CI ceiling: last run 40m39s).
- If sweeps grow further, raise the catalog job timeout (55 min now, runs ~40 min).
