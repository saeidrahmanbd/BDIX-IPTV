# International Playlist Non-Stream Audit

- Audit date: 2026-12-29
- Playlist: `International-Playlist.m3u`
- Entries: 4,222
- Stream URL rows: 4,222
- Missing URL rows: 0
- Multiple URL rows per entry: 0
- Exact duplicate stream URLs: 0
- Malformed EXTINF records: 0
- Duplicate EXTINF attributes: 0
- Unexpected non-URL lines inside channel blocks: 0
- Empty `[ ]` placeholders: 0 (83 channel names cleaned in PR #748)
- Stream URL preservation: verified; all 4,222 URL lines remain byte-for-byte identical and in their original order.

## Metadata status

The following values were backfilled in PR #749 using exact, unique `tvg-id` matches against `IPTV-Playlist.m3u`:
- 24 `tvg-country` values, including the source's explicit `INT` values.
- 1 `tvg-language` value: Zee Telugu → `tel`.

Remaining gaps after those corrections:
- Missing `tvg-country`: 419
- Missing `tvg-language`: 146
- Missing `tvg-logo`: 382

No unique exact normalized local-logo filename matches were found for the 382 missing-logo entries. No artwork was guessed, downloaded, or assigned.

## Name and identity review

- 18 names contain possible quality/resolution tokens. These require individual identity checks; suffixes such as HD/HD+ may be part of the official channel name and were not removed.
- Repeated `tvg-id` values can represent multiple feeds or variants. No rows were merged or deleted based solely on repeated IDs.
- No country, language, or logo values were inferred from channel-name guesses.
- No group assignments, channel numbers, protected Review/Backup/Adult rows, or stream URLs were changed in the metadata correction.

## Validation scope

The playlist was checked for entry structure, URL cardinality, duplicate URL strings, malformed EXTINF records, duplicate attributes, and stray non-URL lines within entries. Playback/availability was not tested by this metadata-only audit.

## Remaining work

Resolve missing country/language/logo values only from authoritative identity evidence or verified artwork. Review the 18 possible quality labels individually. Keep unresolved fields absent rather than fabricating metadata.
