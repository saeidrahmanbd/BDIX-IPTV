# IPTV Review Queue Reconciliation — 6 December 2026

## Scope
This repair changes only `IPTV-Playlist.m3u`, its local logo/source registry and regression tests. `International-Playlist.m3u` remains byte-for-byte unchanged.

## Results
The starting Review queue contained 169 rows. Evidence-backed classification moved 84 channel identities into permanent groups. Another 71 entries were alternative streams for channel identities already represented in primary groups and were moved to Backup. All stream URLs were preserved.

### Classification rules
- Bangladesh channels and Bangla diaspora services are allowed, including Bangladesh news.
- Indian Bangla excludes news. Indian movie, music and entertainment channels are grouped by genre, regardless of language.
- Indian Kids and Sports remain eligible under the owner's current rules.
- Pakistani movie, music and entertainment services go to Pakistani; sports go to Sports; verified Islamic channels go to Religious.
- International channels are classified by verified genre.
- Duplicate channel identities/alternate streams are kept in Backup rather than duplicated as primary rows.
- Ambiguous Indian news, education, knowledge, business and non-Islamic religious feeds are not promoted.

### Additional source-verified classifications
- 70-80 TV → International (music): https://tvchannel.world/channel/70-80-tv-it/
- Madras FM TV → International (music): https://invisiblenetwork.ai/live/MadrasFMTV.gp?play=1
- The Pet Collective India → Documentaries (animal/pet programming): https://www.thepetcollective.tv/about
- Chithiram → Kids: https://publiciptv.com/channels/chithiramin
- Paighan TV → Religious (Pakistani Urdu religious service): https://webtv.pk/channel/paighantv-pk
- Indian Aamar Bangla was renamed separately from Bangladesh Amar Bangla to distinguish the two broadcaster identities.

### Remaining Review entries
| Channel | Reason retained |
|---|---|
| AMN TV | Exact genre/news status not established |
| BVG | Education programming; excluded category pending further evidence |
| CCTV Kunnamkulam | Local channel genre uncertain |
| DD Uttar Pradesh | Mixed public-service programming; news/education scope unclear |
| DD Yadagiri | Mixed public-service programming; news/education scope unclear |
| FGN Channel | Indian religious identity may be out of policy |
| iPlus TV | Urdu programming and channel genre uncertain |
| Life+Style | Lifestyle is not sufficient proof that it is a Fashion channel |
| N Vision | Indian regional channel; news status needs confirmation |
| NewStar | Indian channel; news status needs confirmation |
| Powran Media | Broadcaster identity and genre not sufficiently verified |
| R Plus Gold | Conflicting references on entertainment vs news programming |
| Salam Bangla | Indian Bangla channel; exact genre/religious status uncertain |
| Thanima | Malayalam channel; exact genre/religious status uncertain |

## Logo repair
Added `logos/history2.png` for the exact `History2` identity and attached it to `custom.history2`. Source: https://commons.wikimedia.org/wiki/File:Logo_History2.png

Nine entries still lack authentic local logos: RADIO CLUB DJ TV, Vintage Radio Tv, Heritage+, History Hunters, Untold Stories of the E.R., Xplore, LooLoo Kids TV, Mattel Jr. and Al-Ataba Al-Alawiya Quran TV. No lookalike, generic or generated artwork was assigned. The 4K Heritage logo was rejected because its ID/brand does not match the current `custom.heritage` feed.

## Integrity snapshot
- Total entries/URLs: 1,735; all URLs preserved.
- Primary: 1,151; Backup: 570; Review: 14.
- New Channels and New Backups: empty.
- Primary numbering: sequential 1–1,151; primary IDs unique.
- Duplicate stream URLs: 0.
- Missing required identity metadata (`tvg-id`, `channel-id`, `tvg-country`, `tvg-language`): 0.
- External/invalid local logo references: 0; missing logo attributes: 9.
- Group blocks contiguous and A–Z sorted.
- Fashion channels retained; Indian Bangla news not promoted; no Indian religious service in Religious.
- International-Playlist.m3u unchanged byte-for-byte.

Full CI is required on the PR head before merge.