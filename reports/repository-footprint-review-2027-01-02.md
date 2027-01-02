# Repository Footprint Review — 2027-01-02

## Executive result

**No assets were deleted.** The current tree has 6,381 file blobs totalling approximately **305.51 MiB**, while the GitHub repository metadata reports **1,030,517 KiB (about 1,006.36 MiB)**. The roughly **700.85 MiB** difference is not explained by the current checked-out tree. The available API tree cannot attribute that gap to historical Git objects, LFS objects, packfiles or other server-side storage. A complete mirror clone and `git count-objects -vH` / `git verify-pack` analysis is required before considering history rewriting.

## Current tracked-tree measurements

| Measure | Result |
|---|---:|
| GitHub repository size metadata | 1,030,517 KiB / 1,006.36 MiB |
| Current recursive tree | 6,420 entries; 6,381 file blobs |
| Sum of current blob sizes | 305.51 MiB |
| Difference from repository size metadata | approximately 700.85 MiB |
| `logos/unused/` files | 709 |
| `logos/unused/` size | 32.75 MiB |
| `logos/` total excluding `logos/unused/` | 220.02 MiB |
| Unused-pool assets referenced by the two active playlists | 40 |

The unused-pool count is a path inventory, not evidence of dispensability. The 40 playlist references are a direct blocker to deleting their corresponding assets.

## Largest current blobs

| File | Size |
|---|---:|
| `epg/epg.xml` | 27.82 MiB |
| `reports/logo-authenticity-manifest.json` | 3.11 MiB |
| `reports/international-stream-health-history.json` | 2.42 MiB |
| `assets/BDIX-IPTV Entertainment Hub.png` | 2.00 MiB |
| `assets/BDIX-IPTV-Neon-Global-Channel-Hub.png` | 1.93 MiB |
| `reports/iptv-manifest-fingerprint-audit.json` | 1.40 MiB |
| `International-Playlist.m3u` | 1.37 MiB |
| `reports/logo-reference-audit.json` | 1.30 MiB |
| `docs/automation-v2/baseline-tree-manifest.json` | 0.75 MiB |
| `reports/stream-health-history.json` | 0.65 MiB |
| `reports/logo-source-registry.json` | 0.57 MiB |

The two XMLTV/playlist and provenance/audit artefacts are operational inputs or useful public outputs; their size alone is not a deletion reason. The EPG file can be optimized separately only if compression, schedule retention and public-consumer behaviour are tested.

## Logo recovery-pool audit

- `logos/unused/` is an actively searched recovery pool, not a dead cache.
- `scripts/repair_playlist_logos.py`, `scripts/logo_source_catalog.py` and logo audit/recovery tools search or inspect this location to recover exact channel artwork.
- Forty assets are directly referenced by the active Main or International playlist.
- The duplicate cleanup plan records 792 exact-duplicate groups / 1,491 exact-duplicate files; 13 low-risk review candidates are still explicitly marked `requires_review: true`.
- Exact byte equality with a same-named root asset does not prove that an unused copy can be deleted: historical references, provenance, recovery workflows and audit consumers must also be checked.
- No delete/move operation is authorized by this report.

## Safe next actions

1. Keep all 709 `logos/unused/` files until a full consumer/provenance scan establishes an explicit allowlist of deletions.
2. Review the 13 exact-copy candidates individually against active playlists, source registries, authenticity manifest, provenance and all runtime lookup paths. Remove a candidate only in a later PR with a before/after reference scan and regression proof.
3. Generate large historical JSON reports on demand or as workflow artifacts only after confirming no dashboards, pages, validation or support workflows require the tracked copies. Do not remove the current authenticity/source registry inputs.
4. Measure historical Git object storage with a complete mirror clone before any history rewrite. If large historical binaries dominate, propose a coordinated repository migration; do not force-push or rewrite history as part of routine maintenance.

**Decision:** retain current tracked assets. This review is diagnostic and makes no playlist, logo, history or workflow changes.
