# Channel Logo Assets

This directory contains repository-local artwork referenced by the published playlists. **Local storage is not proof of authenticity, current branding, permission to redistribute, or source provenance.**

## Maintenance policy

- Check the channel identity and visible artwork before changing a logo reference.
- Prefer a verifiable broadcaster or authorized source; record provenance where it can be established.
- Do not point playlist entries at arbitrary external URLs. Use repository-local files.
- Do not present generic or generated artwork as an authentic broadcaster logo. Mark any fallback as illustrative/unverified.
- Do not delete unreferenced assets in bulk based on filename alone. Review all three maintained playlist files, restore scripts, and Git history first.
- Exact-copy housekeeping is limited to a same-named file in `logos/unused/` when the byte-identical canonical `logos/<name>` copy is retained and the cleanup planner finds no playlist, registry, or runtime-code reference. All other unreferenced assets remain protected for recovery review.
- Missing logos and unverified provenance should remain visible audit findings, not be hidden by assigning unrelated artwork.

## Current audits

- On 2026-12-01, 36 same-named, byte-identical copies were removed from `logos/unused/` after checking both maintained playlists and the conservative runtime-reference cleanup plan. Their canonical copies under `logos/` were retained. This reduces duplicate paths in the checkout by approximately 1.69 MiB; it does not reclaim historical Git objects because the retained copies have the same blob contents.

- [Logo asset quality audit](../reports/logo-asset-quality-audit.md)
- [Logo authenticity manifest](../reports/logo-authenticity-manifest.json)
- [Logo provenance review](../reports/logo-provenance-review.md)
- [Playlist logo repair results](../reports/playlist-logo-repair-results.md)

The former hand-maintained HTML gallery had stale inventory totals and has been replaced by the generated reports above. The reports track technical integrity and source documentation; they do not certify that every logo is authentic or licensed for redistribution.
