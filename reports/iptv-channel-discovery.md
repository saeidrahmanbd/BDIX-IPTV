# IPTV Channel Discovery

Generated: **2026-12-04T04:06:01+06:00** (Asia/Dhaka)

- Sources: Bangladesh + India + Pakistan iptv-org country feeds
- **Discovery scope: Bangladesh, India and Pakistan. Candidate country must resolve from corroborated ID, source-feed and declared-country evidence; conflicting or unresolved country evidence is held out of automatic queues.**
- Bangladesh channels of all genres are eligible. Indian and Pakistani candidates must be dedicated Music, Movies or Entertainment channels; News, Sports, Kids, Religious, Education/Knowledge, Business/Finance, Documentary/Wildlife and all other genres are prohibited.
- Existing queue rows purged, migrated, normalized or logo-modified: **0** (append-only guarantee)
- Existing playlist EXTINF/URL blocks, group assignments, channel numbers and relative order are preserved byte-for-byte.
- New candidates use only authentic matching local /logos/ assets; otherwise the logo field is left blank.
- Permanent denylist: E-Vidya 4–12, Friends TV, HSTV, and 31 additional channel IDs/names listed in the canonical permanent denylist.
- Country-group threshold: **5** legitimate primary identities
- Only new candidates are appended to the two discovery queues; every existing playlist entry remains unchanged.
- New channels: **5**
- New backups: **2**
- Rejected/held candidates: **962**
- Country metadata, channel IDs, language and logos are advisory at this stage; retain uncertain values for owner review and repair later.

## Rejection reasons

- Indian business channel is prohibited: 9
- Indian education channel is prohibited: 5
- Indian kids channel is prohibited: 13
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
- duplicate channel identity already staged in a discovery queue: 1
- duplicate stream URL: 253
- genre is not positively verified as Music, Movies or Entertainment: 92
- known Indian prohibited MH One Prime channel is prohibited: 1
- known Indian prohibited brand/category is prohibited: 11
- non-permitted genre is not eligible for Indian/Pakistani discovery: 19
- permanently banned channel: 31
- proxy/worker host: 1
- tokenized URL: 9
- unsupported stream path: 6

## New Channels

- NAN TV (720p) (source feed: Bangladesh) — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/nantv.stream/live-orgin/nantv.stream/playlist.m3u8
- Malappuram Cable Vision (1080p) (source feed: India) — http://cloud.logichost.in:1935/live/mcvlive/playlist.m3u8
- Nattuvartha (1080p) (source feed: India) — https://live.skystream.in/live/nattuvartha5945/tracks-v1a1/mono.m3u8
- Punjab Plus (1080p) (source feed: India) — https://punjabplustv.akamaized.net/punjabplustv/master.m3u8
- Zodiak TV (1080p) (source feed: India) — https://ranacable.duckdns.org/ZodiakTv/index.m3u8

## New Backups

- Channel S (Bangladesh) (720p) (source feed: Bangladesh) — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/channels.stream/live-orgin/channels.stream/playlist.m3u8
- T Sports (1080p) (source feed: Bangladesh) — https://tvsen5.aynaott.com/TnMn5kZz8aLm/index.m3u8

## Existing queue-role corrections

- None. Existing queue rows were preserved unchanged.

## Stream verification

- Run timestamp: 2026-12-04T04:06:03+06:00
- Mode: iptv
- New discovery entries probed: 7
- Verified live media responses: 6
- Verified new primary channels added to permanent groups: 0
- Verified alternate streams retained in Backup: 0
- Inconclusive candidates retained for manual review: 0
- Inconclusive new International candidates moved to Review: 0
- Unverified backup streams moved to Review: 0
- Definitively dead new candidates removed: 1
- Duplicate newly discovered stream entries removed: 0
- Existing country groups changed by discovery: 0
- Logo references localized to authentic repository assets: 3
- Candidates retained without authentic local logos (no placeholder used): 3

### Stream probe details
- Kept Malappuram Cable Vision (1080p) in New Channels without tvg-logo — no authentic local repository asset was available.
- Kept Nattuvartha (1080p) in New Channels without tvg-logo — no authentic local repository asset was available.
- Kept Punjab Plus (1080p) in New Channels without tvg-logo — no authentic local repository asset was available.
- Removed newly discovered T Sports (1080p) from New Backups — HTTP 404.

## Final validation

- Run timestamp: 2026-12-04T04:06:03+06:00
- Validation status: PASS
- New manual-review candidates retained: 6
- New malformed EXTINF/URL pairs: 0
- New duplicate stream URL occurrences: 0
- New candidates missing an authentic local logo: 6 (warning only)
- New candidates with non-local logo references: 0 (warning only)
- New candidates with country metadata requiring manual review: 0 (warning only)
- New candidates outside New Channels/New Backups or approved Review holds: 0
- Out-of-scope/prohibited Indian rows remaining in New Channels/New Backups: 0
- Discovery queue rows with non-local/broken logos: 0
- New Backup identity/duplicate-primary issues: 0
- Existing unrelated playlist defects and incomplete nonessential country metadata do not block discovery.
- International new discovery accepts clearly identified Adult channels into Adult and dedicated Movies/Music channels into their permanent groups. Fashion TV and other non-Movie/Music genres remain excluded; ineligible or ambiguous candidates stay in Review.
