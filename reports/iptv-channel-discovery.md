# IPTV Channel Discovery

Generated: **2026-12-01T05:28:14+06:00** (Asia/Dhaka)

- Sources: Bangladesh + India iptv-org country feeds
- **Discovery scope: Bangladesh and India source feeds. Feed context sets content-policy scope; country metadata is retained as supplied and is not a discovery gate.**
- Bangladesh channels of all genres are eligible. Indian News, Kids, Education, Knowledge, Business/Finance and non-Islamic Religious channels are prohibited in this IPTV playlist; Indian Sports channels are allowed, and Islamic religious channels remain eligible.
- Previously admitted prohibited Indian queue rows purged: **0**
- Existing orphan New Backups moved to New Channels: **0**
- Existing New Channels moved to New Backups because a primary channel already exists: **0**
- Duplicate queue rows removed during role normalization: **0**
- Existing discovery-queue logo URLs were converted to verified local /logos/ paths or removed when no matching local asset existed; no placeholder art was used.
- Permanent denylist: E-Vidya 4–12, Friends TV, HSTV, and 31 additional channel IDs/names listed in the canonical permanent denylist.
- Country-group threshold: **5** legitimate primary identities
- Only discovery queue rows were purged, reclassified or logo-normalized; unrelated primary playlist entries were preserved.
- New channels: **7**
- New backups: **6**
- Rejected/held candidates: **886**
- Country metadata, channel IDs, language and logos are advisory at this stage; retain uncertain values for owner review and repair later.

## Rejection reasons

- Indian business channel is prohibited: 9
- Indian education channel is prohibited: 7
- Indian kids channel is prohibited: 15
- Indian knowledge channel is prohibited: 2
- Indian news channel is prohibited: 309
- Indian religious channel is prohibited: 124
- channel country CA is outside Bangladesh/India: 1
- channel country NL is outside Bangladesh/India: 2
- channel country PK is outside Bangladesh/India: 1
- duplicate stream URL: 340
- known Indian prohibited MH One Prime channel is prohibited: 1
- known Indian prohibited brand/category is prohibited: 12
- permanently banned channel: 32
- proxy/worker host: 2
- tokenized URL: 10
- unsupported stream path: 19

## New Channels

- Green TV (1080p) (source feed: Bangladesh) — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/greentv.stream/live-orgin/greentv.stream/playlist.m3u8
- NAN TV (720p) (source feed: Bangladesh) — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI2/nantv.stream/live-orgin/nantv.stream/playlist.m3u8
- Kasargod Vision (576p) (source feed: India) — https://live.skystream.in/live/kasaragodvsn/index.m3u8
- Malabar Channel Live (720p) (source feed: India) — http://cloud.logichost.in:1935/live/malabarnews/index.m3u8
- Nattuvartha (1080p) (source feed: India) — https://live.skystream.in/live/nattuvartha5945/tracks-v1a1/mono.m3u8
- Punjabi Beats HD (576p) (source feed: India) — https://mumt01.tangotv.in/O5aw8Zn3STVHARYANANEWS/index.m3u8
- Win TV (576p) (source feed: India) — https://mumbai-edge.smartplaytv.in/WINTV/index.m3u8

## New Backups

- Boishakhi TV (source feed: Bangladesh) — https://boishakhi.sonarbanglatv.com/boishakhi/boishakhitv/index.m3u8
- T Sports (1080p) (source feed: Bangladesh) — https://tvsen5.aynaott.com/TnMn5kZz8aLm/index.m3u8
- DD Manipur (576p) (source feed: India) — https://fta.ektv.in/live/671/master.m3u8
- DD Nagaland (576p) (source feed: India) — https://fta.ektv.in/live/670/master.m3u8
- DD Tripura (576p) (source feed: India) — https://fta.ektv.in/live/661/master.m3u8
- Travelxp 4K HDR (2160p) [Geo-blocked] (source feed: India) — https://deltatesttatasky.akamaized.net/out/i/968284.m3u8

## Existing queue-role corrections

## Stream verification

- Run timestamp: 2026-12-01T05:28:16+06:00
- Mode: iptv
- New entries and discovery queues probed: 13
- Verified live media responses: 3
- Verified new primary channels retained in New Channels: 0
- Verified alternate streams retained in New Backups: 0
- Inconclusive candidates retained for manual review: 0
- Unverified backup streams moved to Review: 1
- Definitively dead new candidates removed: 9
- Duplicate newly discovered stream entries removed: 0
- Country-group rows consolidated after stream probing: 0
- Logo references localized to authentic repository assets: 1
- Candidates retained without authentic local logos (no placeholder used): 3

### Stream probe details
- Removed newly discovered Green TV (1080p) from New Channels — HTTP 404.
- Removed newly discovered Kasargod Vision (576p) from New Channels — HTTP 404.
- Kept Malabar Channel Live (720p) in New Channels without tvg-logo — no authentic local repository asset was available.
- Kept Nattuvartha (1080p) in New Channels without tvg-logo — no authentic local repository asset was available.
- Removed newly discovered Punjabi Beats HD (576p) from New Channels — HTTP 404.
- Removed newly discovered Win TV (576p) from New Channels — HTTP 404.
- Removed newly discovered Boishakhi TV from New Backups — HTTP 404.
- Removed newly discovered T Sports (1080p) from New Backups — HTTP 404.
- Removed newly discovered DD Manipur (576p) from New Backups — HTTP 404.
- Removed newly discovered DD Nagaland (576p) from New Backups — HTTP 404.
- Removed newly discovered DD Tripura (576p) from New Backups — HTTP 404.
- Moved unverified alternate stream Travelxp 4K HDR (2160p) [Geo-blocked] from New Backups to Review — probe was inconclusive (HTTP 403; access/availability could not be confirmed).
- Kept Travelxp 4K HDR (2160p) [Geo-blocked] in New Backups without tvg-logo — no authentic local repository asset was available.

## Final validation

- Run timestamp: 2026-12-01T05:28:16+06:00
- Validation status: PASS
- New manual-review candidates retained: 4
- New malformed EXTINF/URL pairs: 0
- New duplicate stream URL occurrences: 0
- New candidates missing an authentic local logo: 3 (warning only)
- New candidates with non-local logo references: 0 (warning only)
- New candidates with country metadata requiring manual review: 0 (warning only)
- New candidates outside New Channels/New Backups or approved Review holds: 0
- Out-of-scope/prohibited Indian rows remaining in New Channels/New Backups: 0
- Discovery queue rows with non-local/broken logos: 0
- New Backup identity/duplicate-primary issues: 0
- Existing unrelated playlist defects and incomplete nonessential country metadata do not block discovery.
- International discovery applies Bangladesh/Pakistan unrestricted genres, India-specific exclusions with Kids/Sports allowed, and Movies/Music-only eligibility elsewhere. Adult remains protected; ineligible or ambiguous candidates stay in Review.
