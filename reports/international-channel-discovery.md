# International Channel Discovery

- Last scan: 2026-12-30T05:39:04+06:00 (Asia/Dhaka)
- Source: `https://iptv-org.github.io/iptv/index.category.m3u`
- Source records parsed: 11794
- Existing playlist records: 4222
- Existing stream blocks preserved byte-for-byte and in their original relative order.
- Exact source URLs already in playlist: 2230
- Duplicate URLs within source feed: 0
- New eligible source records after URL/policy filtering: 82
New International discovery accepts only clearly identified Movies and Music channels from any verified country. First-time eligible identities enter permanent groups; verified alternate streams for represented identities enter Backup. Fashion channels are always permitted in International. News, Sports, Kids, Religious, Documentary/Wildlife, general entertainment, TV-series and ambiguous or unverified genre candidates are rejected. No automatic promotion occurs; existing permanent, Review and Backup rows remain unchanged.
- Verified first-time identities are assigned to permanent groups; verified alternates for represented identities are assigned to Backup.
- No discovery queue is used; candidates are classified directly into permanent groups or Backup.
- Ambiguous, unknown-country, dead, inconclusive and prohibited candidates remain out of automatic queues and are reported as rejected/held.
Only authentic local /logos/ assets are assigned to new candidates; no remote, invented, or placeholder artwork is used.
- New primary identities assigned to permanent groups: 8
- Verified alternate streams assigned to Backup: 3

## New primary identities

- **Az Cinema (1080p)** — Mexico — MX — http://15.204.196.147:22880/CABLE-MAGES-AZCINEMA/video.m3u8
- **Celestial Classic Movies** — International — HK — http://70.39.201.210/gatt?id=gat%3A%3Acccm
- **EBC Movie** — International — TW — http://70.39.201.210/gatt?id=gat%3A%3Aebc-movie
- **now Baogu Movies** — International — HK — http://70.39.201.210/gatt?id=gat%3A%3Anow-baogu-y
- **TVS Film Noir Network (720p)** — United States — US — https://rpn.bozztv.com/trn01/gusa-TVSFilmNoir/index.m3u8
- **Videoland Movie** — International — TW — http://70.39.201.210/gatt?id=gat%3A%3Avideoland-movie
- **ATN Music (360p)** — Bangladesh — BD — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI/atnmusic.stream/playlist.m3u8
- **Mi Musica Hits (720p)** — United States — US — http://38.188.186.47:4000/play/a04n/index.m3u8

## Backup alternates

- **CineLatino** — MX — http://200.115.120.1:8000/play/ca129/index.m3u8
- **MultiPremier** — MX — https://streaming.onnethn.com/MULTIPREMIER/playlist.m3u8
- **8XM** — PK — https://cdn4.mjunoon.tv:8087/streamtest/131M/chunks.m3u8

## Rejections

- Indian news channel is prohibited: 291
- Indian religious channel is prohibited: 122
- News is outside the Movies/Music-only discovery policy: 756
- Pakistani news channel is prohibited: 19
- Pakistani religious channel is prohibited: 15
- TV series is not a dedicated Movie/Music channel: 24
- channel is not clearly Movies or Music: 47
- channel is not clearly dedicated to Movies or Music: 42
- country is unknown or ambiguous: 11
- general entertainment is not a dedicated Movie/Music channel: 54
- identity exists only in non-primary/holding or non-Movies/Music group(s): Backup, Indian Entertainment: 1
- identity exists only in non-primary/holding or non-Movies/Music group(s): Backup, Review: 1
- identity exists only in non-primary/holding or non-Movies/Music group(s): Review: 21
- known Indian prohibited brand/category is prohibited: 19
- non-Movie/Music genre is outside the discovery policy: 1375
- non-real/test channel: 1
- permanently banned channel: 17
- source category is not Movies or Music: 6315
- test/VOD/non-TV name: 307
- unsafe or tokenized URL: 115

## Stream verification

- Run timestamp: 2026-12-30T05:40:07+06:00
- Mode: international
- New discovery entries probed: 11
- Verified live media responses: 1
- Verified first-time identities retained in New Channels: 0
- Verified alternate streams retained in New Backups: 0
- Inconclusive candidates excluded from discovery queues: 0
- Inconclusive new International candidates excluded from automatic queues: 0
- Alternate streams classified as New Backups (primary queued this run): 0
- Alternates excluded because no surviving primary identity remained: 0
- Unverified Adult candidates excluded: 0
- Unverified candidates excluded before manual-queue insertion: 0
- Definitively dead new candidates removed: 10
- Duplicate newly discovered stream entries removed: 0
- Duplicate primary candidates reclassified as alternate streams: 0
- Existing country groups changed by discovery: 0
- Probed entries localized to authentic repository logo assets (including entries later removed): 0
- Probed entries excluded without authentic local logos: 0
- Probed entries retained without authentic local logos (no placeholder used): 0

### Probe results by host
- 70.39.201.210: dead=4; examples: Celestial Classic Movies, EBC Movie, now Baogu Movies
- 15.204.196.147: dead=1; examples: Az Cinema
- 200.115.120.1: dead=1; examples: CineLatino
- 38.188.186.47: dead=1; examples: Mi Musica Hits
- app.ncare.live: dead=1; examples: ATN Music
- cdn4.mjunoon.tv: dead=1; examples: 8XM
- rpn.bozztv.com: dead=1; examples: TVS Film Noir Network
- streaming.onnethn.com: verified=1; examples: MultiPremier

### Stream probe details
- Excluded newly discovered ATN Music from Bangladesh — HTTP 404 confirmed by 3 independent attempts.
- Excluded newly discovered Celestial Classic Movies from International — HTTP 404 confirmed by 3 independent attempts.
- Excluded newly discovered EBC Movie from International — HTTP 404 confirmed by 3 independent attempts.
- Excluded newly discovered now Baogu Movies from International — HTTP 404 confirmed by 3 independent attempts.
- Excluded newly discovered Videoland Movie from International — HTTP 404 confirmed by 3 independent attempts.
- Excluded newly discovered Az Cinema from Mexico — HTTP 404 confirmed by 3 independent attempts.
- Excluded newly discovered Mi Musica Hits from United States — HTTP 404 confirmed by 3 independent attempts.
- Excluded newly discovered TVS Film Noir Network from United States — HTTP 404 confirmed by 3 independent attempts.
- Excluded newly discovered 8XM from Backup — HTTP 404 confirmed by 3 independent attempts.
- Excluded newly discovered CineLatino from Backup — HTTP 404 confirmed by 3 independent attempts.

## Final validation

- Run timestamp: 2026-12-30T05:40:09+06:00
- Validation status: PASS
- M3U entries parsed: 4223
- Malformed EXTINF/URL pairs: 0
- Duplicate stream URLs: 0
- International permanent group order ordering: passed
- Discovery entries missing a logo (left blank rather than using a placeholder): 0
- Non-local discovery logo references: 0
- Geography/content policy issues: 0
- Existing non-discovery entries were not removed by the stream-validation step.
- Verified first-time identities are assigned to permanent country/genre groups; verified alternates are assigned to Backup.
- Inconclusive new streams are retained in Review; definitive dead streams are excluded.
- New permanent-group entries in this run: 0
- New Backup entries in this run: 1
- New Review entries in this run: 0
