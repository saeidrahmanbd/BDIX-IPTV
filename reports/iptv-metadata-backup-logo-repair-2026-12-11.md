# IPTV Metadata, Backup and Logo Repair — 11 December 2026

## Completed non-destructive repairs

### Metadata and channel names

- Filled the 10 missing `tvg-language` fields identified in the current IPTV playlist audit.
- Removed raw resolution/geoblock suffixes from the affected channel display names and `tvg-name` values. The stream URLs, group assignments, channel numbers and row order were preserved.
- Verified the current branch has no missing `tvg-language` fields and no remaining `(###p)` / `[Geo-blocked]` display-name suffixes.
- The nine discovery candidates retain repository-local logo assets.

### Backup identity reconciliation

The exact-ID Backup audit had four unmatched rows. Two were unambiguous alternate streams for existing Bangladesh identities:

| Backup row | Correction | Result |
|---|---|---|
| G Series Drama | Canonical ID changed to `GSeriesDrama.bd`; country/language corrected to BD/ben | Now matches the Bangladesh primary identity |
| Matribhumi TV | Canonical ID changed to `MatribhumiTV.bd`; country/language corrected to BD/ben | Now matches the Bangladesh primary identity |

Two rows remain unmatched and are explicitly annotated for owner review:

- Discovery — URL path identifies a Hungary-region feed, not the existing generic Discovery HD primary identity. Metadata is marked HU / hun+eng / Documentary; it remains in Backup and is not silently treated as a verified alternate.
- Minimax — Pakistan Kids feed with no matching Pakistan primary identity. It remains in Backup, is tagged as Kids, and is marked for owner review because Pakistani Kids is not eligible for new discovery.

All four stream URLs remain unchanged. No Backup row was deleted or moved.

### Sensitive and signed URL audit

The latest audit identifies:
- 9 YuppTV/Akamai `hdnts` signed URLs in active playlist groups.
- 22 embedded Xtream-style credential paths, with values redacted in reports.
- 1 `token=scn` parameter on Colors Bangla Cinema; the audit identifies this as a static route selector, not an authentication token. The row remains in Review and is annotated accordingly.

The signed URLs and embedded credential paths were not rewritten or deleted in this patch because the standing owner-protection rule prohibits changing existing stream URLs. Replacing them requires verified same-channel alternatives or explicit owner authorization. No token or credential values are reproduced in this report.

### Missing Heritage+ logo

The only missing active logo is Heritage+ (`custom.heritage`). An official Samsung TV Plus source-logo URL and provenance hint have been added. The repository's Playlist Logo Localization workflow is configured to run on an IPTV playlist push and should download the source image into `/logos` and rewrite the playlist reference to the repository-local asset. This remains pending the actual localization workflow result; it is not yet counted as a completed local-logo repair.

## Validation status

- Existing primary stream URLs changed: **0**
- Existing channel numbers changed: **0**
- Existing primary group assignments changed: **0**
- Existing rows deleted: **0**
- Backup rows reconciled to canonical primary IDs: **2**
- Unresolved Backup identities retained and annotated: **2**
- Missing language fields after repair: **0**
- Raw resolution/geoblock display-name suffixes after repair: **0**
- Missing active logo source supplied: **1 (localization pending)**

## Owner decision still needed

The 9 signed YuppTV URLs may expire, and the 22 Xtream-style credential paths expose provider credentials in a public playlist. This patch preserves them to avoid violating the existing no-URL-change rule. A separate owner-approved migration is needed to replace/remove these entries or move their source credentials out of the public playlist. The audit intentionally redacts all credential values.
