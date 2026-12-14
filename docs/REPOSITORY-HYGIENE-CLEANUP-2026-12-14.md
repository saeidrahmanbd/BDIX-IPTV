# Repository hygiene cleanup — 14 December 2026

## Round 1 — obsolete one-time workflow

Branch: `cleanup/repository-hygiene-2026-12-14`

- Removed `.github/workflows/international-not-playing-one-time.yml`, which targeted the retired `Not Playing` group.
- Preserved its generated CSV at `reports/archive/legacy-international-not-playing-probe.csv`.
- Kept separately gated manual import, Automation V2, recovery and production workflows.
- Verified both playlists, EPG and logo paths were unchanged by that cleanup.

## Round 2 — stale report organization and duplicate license

Branch: `cleanup/archive-stale-reports-2026-12-14`

- Moved 12 dated discovery/check snapshots from `reports/` into `reports/archive/`. They are historical run records, not current operational dashboards; their contents are preserved byte-for-byte.
- Moved `reports/international-not-playing-promotions.csv` into the archive as `legacy-international-not-playing-promotions.csv`. Its legacy queue terminology is historical; the CSV data is retained.
- Removed `docs/LICENSE`, an exact byte-identical duplicate of the canonical root `LICENSE`; updated `docs/README.md` to link to the root license.
- Updated the archive index so historical reports remain discoverable.

## Inventory observations

At the audited main-branch tree, the repository contained 6,210 tree entries, including 5,653 logo images (about 255 MB by tracked path size), 99 report files (about 12.9 MB), 48 documentation files, and 37 workflow files. A Git-blob comparison found 791 duplicate-image groups. Duplicate images are not automatically deletable: many are deliberately mirrored between root, country, and unused/recovery locations.

## Explicit preservation

Neither round changes playlist entries or URLs, EPG content, logo assets, stream-protection rules, production workflow definitions (other than the retired one-time workflow in Round 1), automation code, worker deployments, or Git history. No history rewrite or bulk logo deletion is included.

## Follow-up candidates — audit before any removal

- Review duplicate logos only with path-level reference, dynamic loader, recovery and provenance checks. Keep `logos/unused/` until its recovery dependencies are conclusively retired.
- Consider generated report retention/rotation only after identifying all producer, consumer, dashboard and freshness-guard contracts. Active histories and manifests remain in place.
- Review documentation overlap only where links and compatibility bookmarks can be preserved.

All archival moves preserve source content; no channel, stream or logo identity was inferred or fabricated.
