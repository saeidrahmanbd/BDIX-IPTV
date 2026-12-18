# IPTV Channel Discovery

Generated: **2026-12-18T19:02:05+06:00** (Asia/Dhaka)

- Sources: iptv-org Bangladesh/India/Pakistan country feeds, South Asia regional feed, and Bengali/Hindi/Urdu/Punjabi/Tamil/Telugu/Malayalam/Kannada/Gujarati/Marathi/Odia/Assamese language feeds.
- **Country feeds are primary; supplemental region/language feeds are candidate discovery indexes only. Every supplemental candidate must independently resolve to BD, IN or PK from channel ID or tvg-country.**
- Bangladesh channels of all genres are eligible. Indian and Pakistani candidates must meet the existing positive genre gate and exclusions; no prohibited category is relaxed.
- Existing playlist rows are preserved except exact identities on the permanent owner denylist, which are removed from review queues during discovery.
- Existing playlist EXTINF/URL blocks, group assignments, channel numbers and relative order are preserved byte-for-byte.
- New candidates use only authentic matching local /logos/ assets; otherwise the logo field is left blank.
- Permanent denylist: E-Vidya 4–12, Friends TV, HSTV, and 31 additional channel IDs/names listed in the canonical permanent denylist.
- Country-group threshold: **5** legitimate primary identities
- Only new candidates are appended to the two discovery queues; every existing playlist entry remains unchanged.
- New channels: **0**
- New backups: **2**
- Rejected/held candidates: **3072**
- Country metadata and language from supplemental feeds are not trusted without BD/IN/PK identity evidence.

## Source coverage

- Bangladesh: eligible unique streams: 2
- Bangladesh: records: 36
- India: eligible unique streams: 2
- India: records: 820
- Pakistan: records: 105
- South Asia: records: 2113

## Rejection reasons

- Indian business channel is prohibited: 22
- Indian education channel is prohibited: 14
- Indian knowledge channel is prohibited: 6
- Indian news channel is prohibited: 877
- Pakistani news channel is prohibited: 86
- channel ID country conflicts with the resolved country: 24
- channel country AE is outside Bangladesh/India/Pakistan: 7
- channel country AF is outside Bangladesh/India/Pakistan: 16
- channel country AM is outside Bangladesh/India/Pakistan: 1
- channel country AT is outside Bangladesh/India/Pakistan: 1
- channel country AU is outside Bangladesh/India/Pakistan: 3
- channel country BR is outside Bangladesh/India/Pakistan: 1
- channel country CA is outside Bangladesh/India/Pakistan: 43
- channel country CH is outside Bangladesh/India/Pakistan: 5
- channel country CN is outside Bangladesh/India/Pakistan: 5
- channel country DE is outside Bangladesh/India/Pakistan: 3
- channel country ES is outside Bangladesh/India/Pakistan: 1
- channel country FR is outside Bangladesh/India/Pakistan: 8
- channel country ID is outside Bangladesh/India/Pakistan: 1
- channel country IL is outside Bangladesh/India/Pakistan: 1
- channel country IQ is outside Bangladesh/India/Pakistan: 1
- channel country IT is outside Bangladesh/India/Pakistan: 1
- channel country JP is outside Bangladesh/India/Pakistan: 3
- channel country KP is outside Bangladesh/India/Pakistan: 2
- channel country KR is outside Bangladesh/India/Pakistan: 2
- channel country LK is outside Bangladesh/India/Pakistan: 28
- channel country MC is outside Bangladesh/India/Pakistan: 1
- channel country MM is outside Bangladesh/India/Pakistan: 1
- channel country MN is outside Bangladesh/India/Pakistan: 2
- channel country MV is outside Bangladesh/India/Pakistan: 10
- channel country MY is outside Bangladesh/India/Pakistan: 7
- channel country NL is outside Bangladesh/India/Pakistan: 14
- channel country NP is outside Bangladesh/India/Pakistan: 13
- channel country PL is outside Bangladesh/India/Pakistan: 2
- channel country PT is outside Bangladesh/India/Pakistan: 2
- channel country RO is outside Bangladesh/India/Pakistan: 2
- channel country RU is outside Bangladesh/India/Pakistan: 35
- channel country SE is outside Bangladesh/India/Pakistan: 1
- channel country SG is outside Bangladesh/India/Pakistan: 8
- channel country SK is outside Bangladesh/India/Pakistan: 2
- channel country SR is outside Bangladesh/India/Pakistan: 1
- channel country TH is outside Bangladesh/India/Pakistan: 1
- channel country TN is outside Bangladesh/India/Pakistan: 1
- channel country TR is outside Bangladesh/India/Pakistan: 2
- channel country TT is outside Bangladesh/India/Pakistan: 1
- channel country TW is outside Bangladesh/India/Pakistan: 1
- channel country UK is outside Bangladesh/India/Pakistan: 46
- channel country US is outside Bangladesh/India/Pakistan: 45
- channel country VE is outside Bangladesh/India/Pakistan: 1
- channel country ZA is outside Bangladesh/India/Pakistan: 1
- channel has mixed or ambiguous genre signals: 6
- duplicate channel identity already staged in a discovery queue: 2
- duplicate stream URL: 876
- genre is not positively verified as an eligible category: 237
- known Indian prohibited MH One Prime channel is prohibited: 3
- known Indian prohibited brand/category is prohibited: 28
- non-Islamic religious channel is prohibited: 106
- non-permitted genre is not eligible for Indian/Pakistani discovery: 10
- permanently banned channel: 96
- proxy/worker host: 4
- religious channel is not confirmed Islamic: 294
- tokenized URL: 26
- unsupported stream path: 22

## New Channels


## New Backups

- T Sports (1080p) (source feed: Bangladesh) — https://tvsen5.aynaott.com/TnMn5kZz8aLm/index.m3u8
- FashionTV (India) (576p) (source feed: India) — https://fta.ektv.in/live/144/144_0.m3u8

## Existing queue-role corrections

- None. Existing queue rows were preserved unchanged.

## Stream verification

- Run timestamp: 2026-12-18T19:02:06+06:00
- Mode: iptv
- New discovery entries probed: 2
- Verified live media responses: 0
- Verified first-time identities retained in New Channels: 0
- Verified alternate streams retained in New Backups: 0
- Inconclusive candidates retained for manual review: 0
- Inconclusive new International candidates excluded from automatic queues: 0
- Unverified backup streams moved to Review: 0
- Definitively dead new candidates removed: 2
- Duplicate newly discovered stream entries removed: 0
- Existing country groups changed by discovery: 0
- Logo references localized to authentic repository assets: 0
- Candidates excluded without authentic local logos: 0
- Candidates retained without authentic local logos (no placeholder used): 0

### Stream probe details
- Removed newly discovered T Sports (1080p) from New Backups — HTTP 404.
- Removed newly discovered FashionTV (India) (576p) from New Backups — HTTP 404.

## Final validation

- Run timestamp: 2026-12-18T19:02:06+06:00
- Validation status: PASS
- New manual-review candidates retained: 0
- New malformed EXTINF/URL pairs: 0
- New duplicate stream URL occurrences: 0
- New candidates missing an authentic local logo: 0 (warning only)
- New candidates with non-local logo references: 0 (warning only)
- New candidates with country metadata requiring manual review: 0 (warning only)
- New candidates outside New Channels/New Backups or approved Review holds: 0
- Out-of-scope/prohibited Indian rows remaining in New Channels/New Backups: 0
- Discovery queue rows with non-local/broken logos: 0
- New Backup identity/duplicate-primary issues: 0
- Existing unrelated playlist defects and incomplete nonessential country metadata do not block discovery.
- International discovery retains only verified Movies/Music first-time identities in New Channels and verified alternates in New Backups; dead or inconclusive new streams are excluded. Existing permanent groups and legacy Review rows are preserved.
