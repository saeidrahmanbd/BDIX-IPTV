# IPTV Channel Discovery

Generated: **2026-12-02T09:47:31+06:00** (Asia/Dhaka)

- Sources: Bangladesh + India + Pakistan iptv-org country feeds
- **Discovery scope: Bangladesh, India and Pakistan. Candidate country must resolve from corroborated ID, source-feed and declared-country evidence; conflicting or unresolved country evidence is held out of automatic queues.**
- Bangladesh channels of all genres are eligible. Indian and Pakistani candidates must be dedicated Music, Movies or Entertainment channels; News, Sports, Kids, Religious, Education/Knowledge, Business/Finance, Documentary/Wildlife and all other genres are prohibited.
- Existing queue rows purged, migrated, normalized or logo-modified: **0** (append-only guarantee)
- Existing playlist EXTINF/URL blocks, group assignments, channel numbers and relative order are preserved byte-for-byte.
- New candidates use only authentic matching local /logos/ assets; otherwise the logo field is left blank.
- Permanent denylist: E-Vidya 4–12, Friends TV, HSTV, and 31 additional channel IDs/names listed in the canonical permanent denylist.
- Country-group threshold: **5** legitimate primary identities
- Only new candidates are appended to the two discovery queues; every existing playlist entry remains unchanged.
- New channels: **1**
- New backups: **1**
- Rejected/held candidates: **967**
- Country metadata, channel IDs, language and logos are advisory at this stage; retain uncertain values for owner review and repair later.

## Rejection reasons

- Indian business channel is prohibited: 9
- Indian education channel is prohibited: 5
- Indian kids channel is prohibited: 14
- Indian knowledge channel is prohibited: 2
- Indian news channel is prohibited: 304
- Indian religious channel is prohibited: 119
- Pakistani education channel is prohibited: 1
- Pakistani kids channel is prohibited: 8
- Pakistani news channel is prohibited: 31
- Pakistani religious channel is prohibited: 18
- channel ID country conflicts with the resolved country: 22
- channel country CA is outside Bangladesh/India/Pakistan: 1
- channel country NL is outside Bangladesh/India/Pakistan: 3
- channel has mixed or ambiguous genre signals: 2
- duplicate channel identity already staged in a discovery queue: 2
- duplicate stream URL: 256
- genre is not positively verified as Music, Movies or Entertainment: 92
- known Indian prohibited MH One Prime channel is prohibited: 1
- known Indian prohibited brand/category is prohibited: 11
- non-permitted genre is not eligible for Indian/Pakistani discovery: 19
- permanently banned channel: 31
- proxy/worker host: 1
- tokenized URL: 9
- unsupported stream path: 6

## New Channels

- Green TV (1080p) (source feed: Bangladesh) — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/greentv.stream/live-orgin/greentv.stream/playlist.m3u8

## New Backups

- T Sports (1080p) (source feed: Bangladesh) — https://tvsen5.aynaott.com/TnMn5kZz8aLm/index.m3u8

## Existing queue-role corrections

- None. Existing queue rows were preserved unchanged.

## Stream verification

- Run timestamp: 2026-12-02T09:47:32+06:00
- Mode: iptv
- New entries and discovery queues probed: 2
- Verified live media responses: 0
- Verified new primary channels retained in New Channels: 0
- Verified alternate streams retained in New Backups: 0
- Inconclusive candidates retained for manual review: 1
- Unverified backup streams moved to Review: 0
- Definitively dead new candidates removed: 1
- Duplicate newly discovered stream entries removed: 0
- Existing country groups changed by discovery: 0
- Logo references localized to authentic repository assets: 1
- Candidates retained without authentic local logos (no placeholder used): 0

### Stream probe details
- Retained Green TV (1080p) in New Channels for manual review — stream probe was inconclusive (HTTP 500; access/availability could not be confirmed).
- Removed newly discovered T Sports (1080p) from New Backups — HTTP 404.

## Final validation

- Run timestamp: 2026-12-02T09:47:32+06:00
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
- International new discovery accepts only dedicated Movies and Music channels from every country, including Bangladesh, India and Pakistan. Adult, Fashion TV and all other genres are excluded from new discovery; ineligible or ambiguous candidates stay in Review.
