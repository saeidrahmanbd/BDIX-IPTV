# EPG Scope and Coverage Repair — 11 December 2026

## Confirmed scope

EPG generation, coverage reporting and additional-source mapping are configured against **IPTV-Playlist.m3u only**. The generator's playlist list is exactly `IPTV-Playlist.m3u`; the coverage audit uses the same playlist. Backup, Review, Test, New Channels and New Backups are excluded from programme publication. A regression test now locks this scope and prevents International-Playlist.m3u from becoming an EPG target.

## Baseline before the new source changes

The latest committed EPG coverage report at the time of this repair recorded:

- 983 active unique IPTV identities.
- 521 mapped identities (53.0%).
- 476 identities with usable current/future schedules (48.4%).
- Bangladesh: 67 active identities, 5 mapped, 4 with usable current/future schedules.
- Pakistan: 17 active identities, 2 mapped, 2 with usable current/future schedules.
- The last maintenance audit confirmed a published XMLTV guide with 49,100 programme entries.

The Free-EPG Pakistan endpoint was returning HTTP 503 and contributed no channel IDs or programme rows.

## Source and mapping improvements added

### Open-EPG Pakistan

Added `https://www.open-epg.com/files/pakistan.xml.gz` to the generator and coverage source lists, with explicit Pakistan region detection. Extended the additional-source mapping pass to include active Pakistani identities and to reject cross-country matches. Queue/Review/Backup entries are now excluded from this mapping-discovery pass.

The public Pakistan guide index exposes 14 channel IDs. Exact playlist identity candidates include:

- `PTVHome.pk@SD` → `PTVHome.pk`
- `PTVSports.pk@SD` → `PTVSports.pk`
- `green.entertainment.pk` → `GreenEntertainment.pk`

The mapping pass will add these only when the downloaded feed contains a unique exact display-name match. It marks an ID-only match as `MAPPED_ID_ONLY`; programme coverage is not claimed until valid current/future programme intervals are found.

The source remains marked `REVIEW_REQUIRED` in the rights register because public redistribution terms have not been explicitly confirmed. It is technically enabled in the same public-source ingestion path already used for Open-EPG India. Recheck the generated guide and source-rights position before treating the feed as unrestricted.

### RTV Bangladesh daily schedule

The official RTV website currently publishes dated Bengali daily programme schedules under its Entertainment section. The 11 December article contains explicit programme times. The adapter now searches that section in addition to its existing feed and Bangladesh-section sources.

A regression test uses the current article format and verifies that the parser produces at least eight valid programme intervals, with correct channel ID and positive durations. The next EPG run must confirm the live fetch succeeds and the RTV channel receives usable current/future rows.

### PTV official TV guide

PTV's official portal exposes guide pages for PTV Home, Global, Sports, News, Bolan, AJK and National. The current page rendering exposes weekday navigation but did not provide a reliably extractable programme payload in this audit. It is registered as a source candidate, but no PTV guide data has been ingested from those pages.

## Validation added

- Generator and coverage scope are locked to the primary IPTV playlist.
- Open-EPG Pakistan source is region-classified as PK.
- Exact name mappings are country-scoped; an Indian feed cannot map a Pakistani channel with the same display name.
- Only active primary playlist entries are considered for new mapping discovery.
- Existing mappings and strict identity locks remain preserved.
- ID-only matches do not inflate usable programme coverage.

## Remaining verification

The code changes require the repository's CI suite and a fresh EPG refresh. After publication, compare the new coverage report against the baseline above, especially Pakistan and Bangladesh. Do not claim coverage improvement unless the published XMLTV contains valid current/future programme intervals for additional IPTV channel IDs.
