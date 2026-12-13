# IPTV Channel Discovery

Generated: **2026-12-13T16:00:50+06:00** (Asia/Dhaka)

- Sources: Bangladesh + India + Pakistan iptv-org country feeds
- **Discovery scope: Bangladesh, India and Pakistan. Candidate country must resolve from corroborated ID, source-feed and declared-country evidence; conflicting or unresolved country evidence is held out of automatic queues.**
- Bangladesh channels of all genres are eligible. Indian and Pakistani candidates must be dedicated Music, Movies or Entertainment channels; News, Sports, Kids, Religious, Education/Knowledge, Business/Finance, Documentary/Wildlife and all other genres are prohibited.
- Existing queue rows purged, migrated, normalized or logo-modified: **0** (append-only guarantee)
- Existing playlist EXTINF/URL blocks, group assignments, channel numbers and relative order are preserved byte-for-byte.
- New candidates use only authentic matching local /logos/ assets; otherwise the logo field is left blank.
- Permanent denylist: E-Vidya 4–12, Friends TV, HSTV, and 31 additional channel IDs/names listed in the canonical permanent denylist.
- Country-group threshold: **5** legitimate primary identities
- Only new candidates are appended to the two discovery queues; every existing playlist entry remains unchanged.
- New channels: **0**
- New backups: **3**
- Rejected/held candidates: **958**
- Country metadata, channel IDs, language and logos are advisory at this stage; retain uncertain values for owner review and repair later.

## Rejection reasons

- Indian business channel is prohibited: 9
- Indian education channel is prohibited: 5
- Indian knowledge channel is prohibited: 2
- Indian news channel is prohibited: 301
- Pakistani news channel is prohibited: 31
- channel ID country conflicts with the resolved country: 24
- channel country CA is outside Bangladesh/India/Pakistan: 1
- channel country NL is outside Bangladesh/India/Pakistan: 3
- channel has mixed or ambiguous genre signals: 2
- duplicate channel identity already staged in a discovery queue: 2
- duplicate stream URL: 298
- genre is not positively verified as an eligible category: 82
- known Indian prohibited MH One Prime channel is prohibited: 1
- known Indian prohibited brand/category is prohibited: 9
- non-Islamic religious channel is prohibited: 34
- non-permitted genre is not eligible for Indian/Pakistani discovery: 3
- permanently banned channel: 31
- proxy/worker host: 1
- religious channel is not confirmed Islamic: 103
- tokenized URL: 9
- unsupported stream path: 7

## New Channels


## New Backups

- T Sports (1080p) (source feed: Bangladesh) — https://tvsen5.aynaott.com/TnMn5kZz8aLm/index.m3u8
- B4U Bhojpuri Plus (576p) [Geo-blocked] (source feed: India) — https://b4u-bhojpuri.cdn.runn.tv/master.m3u8
- FashionTV (India) (576p) (source feed: India) — https://fta.ektv.in/live/144/144_0.m3u8

## Existing queue-role corrections

- None. Existing queue rows were preserved unchanged.

## Stream verification

- Run timestamp: 2026-12-13T16:00:51+06:00
- Mode: iptv
- New discovery entries probed: 3
- Verified live media responses: 0
- Verified first-time identities retained in New Channels: 0
- Verified alternate streams retained in New Backups: 0
- Inconclusive candidates retained for manual review: 0
- Inconclusive new International candidates excluded from automatic queues: 0
- Unverified backup streams moved to Review: 1
- Definitively dead new candidates removed: 2
- Duplicate newly discovered stream entries removed: 0
- Existing country groups changed by discovery: 0
- Logo references localized to authentic repository assets: 0
- Candidates excluded without authentic local logos: 0
- Candidates retained without authentic local logos (no placeholder used): 1

### Stream probe details
- Removed newly discovered T Sports (1080p) from New Backups — HTTP 404.
- Moved unverified alternate stream B4U Bhojpuri Plus (576p) [Geo-blocked] from New Backups to Review — probe was inconclusive (HTTP 403; access/availability could not be confirmed).
- Kept B4U Bhojpuri Plus (576p) [Geo-blocked] in New Backups without tvg-logo — no authentic local repository asset was available.
- Removed newly discovered FashionTV (India) (576p) from New Backups — HTTP 404.

## Final validation

- Run timestamp: 2026-12-13T16:00:51+06:00
- Validation status: PASS
- New manual-review candidates retained: 1
- New malformed EXTINF/URL pairs: 0
- New duplicate stream URL occurrences: 0
- New candidates missing an authentic local logo: 1 (warning only)
- New candidates with non-local logo references: 0 (warning only)
- New candidates with country metadata requiring manual review: 0 (warning only)
- New candidates outside New Channels/New Backups or approved Review holds: 0
- Out-of-scope/prohibited Indian rows remaining in New Channels/New Backups: 0
- Discovery queue rows with non-local/broken logos: 0
- New Backup identity/duplicate-primary issues: 0
- Existing unrelated playlist defects and incomplete nonessential country metadata do not block discovery.
- International discovery retains only verified Movies/Music first-time identities in New Channels and verified alternates in New Backups; dead or inconclusive new streams are excluded. Existing permanent groups and legacy Review rows are preserved.
