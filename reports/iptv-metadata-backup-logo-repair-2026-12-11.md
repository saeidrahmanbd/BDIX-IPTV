# IPTV Metadata, Backup and Logo Repair — 11 December 2026

## Completed non-destructive repairs

### Nine discovery candidates

The nine newly committed candidate identities were independently reviewed. Five ineligible rows were moved from New Channels to Review; four eligible rows remain in New Channels:

- Filmazia — Pakistan Movies; retained.
- History TV18 HD — Indian Documentary; moved to Review.
- Kids Zone — Pakistani Kids; moved to Review.
- Madani Channel English and Madani Channel Urdu — Pakistani Religious; moved to Review.
- One Golf — Pakistani Sports; moved to Review.
- Pickleball Now — Indian Sports; retained under the owner's Indian Sports allowance.
- Zee Horror Nights — Indian Entertainment; retained.
- Zodiak TV — Indian Bengali Entertainment; retained, language corrected to Bengali.

All nine received explicit `tvg-content` genre metadata. Their existing channel IDs, stream URLs, and repository-local logo assets were preserved. The remaining New Channels queue stays alphabetically ordered.

### Metadata and channel names

The current main branch already had complete `tvg-language` fields and clean display names when this repair branch was rebased onto it. The branch re-audit confirmed:

- Missing `tvg-language` fields: **0**.
- Raw `(###p)` / `[Geo-blocked]` display-name suffixes: **0**.
- No non-repository logo URLs were found among the existing local logo references.

The branch preserves the existing verified language metadata and corrects Zodiak TV to Bengali (`ben`).

### Backup identity investigation

The earlier morning audit had reported four orphan Backup rows. The later main-branch maintenance had already reconciled two exact same-channel alternatives:

- G Series Drama → `GSeriesDrama.bd`
- Matribhumi TV → `MatribhumiTV.bd`

A fresh exact-ID audit of the current main playlist found one remaining orphan: **Minimax.pk@SD**. It is a Pakistani Kids feed with no matching Pakistani primary identity. It remains in Backup, is tagged `tvg-content="Kids"`, and now carries an explicit owner-review reason. No URL was deleted, replaced, or moved.

### Sensitive and signed URL audit

The current playlist audit identifies:
- 9 YuppTV/Akamai `hdnts` signed URLs in active groups.
- 22 embedded Xtream-style credential paths, with values redacted.
- 1 `token=scn` parameter on Colors Bangla Cinema; the audit identifies it as a static route selector, not an authentication token. The row is in Review and is annotated accordingly.

The signed URLs and embedded credential paths were not rewritten or deleted because the standing owner-protection rule prohibits changing existing stream URLs. Replacing them requires verified same-channel alternatives or explicit owner authorization. No credential or token values are reproduced here.

### Missing Heritage+ logo

The only missing active logo is Heritage+ (`custom.heritage`). An official Samsung TV Plus source-logo URL and provenance hint have been added. The Playlist Logo Localization workflow runs on an IPTV playlist push and should download the image into `/logos` and rewrite the playlist reference to the repository-local asset. This remains pending the actual localization workflow result; it is not yet counted as a completed local-logo repair.

## Validation status

- New candidates audited: **9**
- Ineligible candidates moved to Review: **5**
- Eligible candidates retained in New Channels: **4**
- Existing primary stream URLs changed: **0**
- Existing channel numbers changed: **0**
- Existing primary group assignments changed: **0**
- Existing rows deleted: **0**
- Remaining exact-ID orphan Backup rows: **1 (Minimax.pk@SD, annotated)**
- Missing language fields: **0**
- Raw resolution/geoblock display-name suffixes: **0**
- Missing active logo source supplied: **1 (localization pending)**

## Owner decision still needed

The 9 signed YuppTV URLs may expire, and the 22 Xtream-style credential paths expose provider credentials in a public playlist. This patch preserves them to avoid violating the existing no-URL-change rule. A separate owner-approved migration is needed to replace/remove these entries or move their source credentials out of the public playlist. The audit intentionally redacts all credential values.
