# International Channel Discovery

- Last scan: 2027-01-01T05:51:59+06:00 (Asia/Dhaka)
- Source: `https://iptv-org.github.io/iptv/index.category.m3u`
- Source records parsed: 11864
- Existing playlist records: 4218
- Existing stream blocks preserved byte-for-byte and in their original relative order.
- Exact source URLs already in playlist: 2217
- Duplicate URLs within source feed: 0
- New eligible source records after URL/policy filtering: 105
New International discovery accepts only clearly identified Movies and Music channels from any verified country. First-time eligible identities enter permanent groups; verified alternate streams for represented identities enter Backup. Fashion channels are always permitted in International. News, Sports, Kids, Religious, Documentary/Wildlife, general entertainment, TV-series and ambiguous or unverified genre candidates are rejected. No automatic promotion occurs; existing permanent, Review and Backup rows remain unchanged.
- Verified first-time identities are assigned to permanent groups; verified alternates for represented identities are assigned to Backup.
- No discovery queue is used; candidates are classified directly into permanent groups or Backup.
- Ambiguous, unknown-country, dead, inconclusive and prohibited candidates remain out of automatic queues and are reported as rejected/held.
Only authentic local /logos/ assets are assigned to new candidates; no remote, invented, or placeholder artwork is used.
- New primary identities assigned to permanent groups: 14
- Verified alternate streams assigned to Backup: 5

## New primary identities

- **Az Cinema (1080p)** — Mexico — MX — http://15.204.196.147:22880/CABLE-MAGES-AZCINEMA/video.m3u8
- **Celestial Classic Movies** — International — HK — http://70.39.201.210/gatt?id=gat%3A%3Acccm
- **EBC Movie** — International — TW — http://70.39.201.210/gatt?id=gat%3A%3Aebc-movie
- **Film4 (United Kingdom) (576p) [Geo-blocked]** — United Kingdom — GB — https://olsp.live.dash.c4assets.com/dash_iso_sp_tl/live/channel(f4)/manifest_sd.mpd
- **Film Now HD (1080i)** — Romania — RO — https://ranapkz.site/RANAPKX73/MAXCDN9/play.php?id=1444125
- **HBO 2 (Romania) HD (1080i)** — Romania — RO — https://ranapkz.site/RANAPKX73/MAXCDN9/play.php?id=1444135
- **HBO 3 (Romania) HD (1080i)** — Romania — RO — https://ranapkz.site/RANAPKX73/MAXCDN9/play.php?id=1444137
- **HBO (Romania) HD (1080i)** — Romania — RO — https://ranapkz.site/RANAPKX73/MAXCDN9/play.php?id=1444133
- **now Baogu Movies** — International — HK — http://70.39.201.210/gatt?id=gat%3A%3Anow-baogu-y
- **TVS Film Noir Network (720p)** — United States — US — https://rpn.bozztv.com/trn01/gusa-TVSFilmNoir/index.m3u8
- **Videoland Movie** — International — TW — http://70.39.201.210/gatt?id=gat%3A%3Avideoland-movie
- **ATN Music (360p)** — Bangladesh — BD — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI/atnmusic.stream/playlist.m3u8
- **Match Music (1080p)** — Italy — IT — https://5a1178b42cc03.streamlock.net/MATCHMUSIC/MATCHMUSIC/playlist.m3u8
- **Mi Musica Hits (720p)** — United States — US — http://38.188.186.47:4000/play/a04n/index.m3u8

## Backup alternates

- **CineLatino** — MX — http://200.115.120.1:8000/play/ca129/index.m3u8
- **DHE** — US — http://45.130.161.15:8000/play/a02r/index.m3u8
- **SkyShowtime 1** — RO — https://ranapkz.site/RANAPKX73/MAXCDN9/play.php?id=1444131
- **SkyShowtime 2** — RO — https://ranapkz.site/RANAPKX73/MAXCDN9/play.php?id=1444132
- **One TV** — LB — https://hms-cdn-mtv-datacamp.pfsdns.com/live/one/playlist.m3u8

## Rejections

- Indian news channel is prohibited: 291
- Indian religious channel is prohibited: 122
- News is outside the Movies/Music-only discovery policy: 761
- Pakistani news channel is prohibited: 23
- Pakistani religious channel is prohibited: 15
- TV series is not a dedicated Movie/Music channel: 24
- ambiguous cross-group identity match: 1
- channel is not clearly Movies or Music: 58
- channel is not clearly dedicated to Movies or Music: 45
- country is unknown or ambiguous: 11
- general entertainment is not a dedicated Movie/Music channel: 56
- identity exists only in non-primary/holding or non-Movies/Music group(s): Backup, Indian Entertainment: 1
- identity exists only in non-primary/holding or non-Movies/Music group(s): Backup, Review: 1
- identity exists only in non-primary/holding or non-Movies/Music group(s): Review: 23
- known Indian prohibited brand/category is prohibited: 19
- non-Movie/Music genre is outside the discovery policy: 1411
- non-real/test channel: 1
- permanently banned channel: 17
- source category is not Movies or Music: 6329
- test/VOD/non-TV name: 307
- unsafe or tokenized URL: 112

## Stream verification

- Run timestamp: 2027-01-01T05:53:13+06:00
- Mode: international
- New discovery entries probed: 19
- Verified live media responses: 4
- Verified first-time identities retained in New Channels: 0
- Verified alternate streams retained in New Backups: 0
- Inconclusive candidates excluded from discovery queues: 0
- Inconclusive new International candidates excluded from automatic queues: 0
- Alternate streams classified as New Backups (primary queued this run): 0
- Alternates excluded because no surviving primary identity remained: 0
- Unverified Adult candidates excluded: 0
- Unverified candidates excluded before manual-queue insertion: 0
- Definitively dead new candidates removed: 7
- Duplicate newly discovered stream entries removed: 0
- Duplicate primary candidates reclassified as alternate streams: 0
- Existing country groups changed by discovery: 0
- Probed entries localized to authentic repository logo assets (including entries later removed): 0
- Probed entries excluded without authentic local logos: 0
- Probed entries retained without authentic local logos (no placeholder used): 2

### Probe results by host
- ranapkz.site: unknown=6; examples: Film Now, HBO 2 (Romania), HBO 3 (Romania)
- 70.39.201.210: dead=3; examples: Celestial Classic Movies, now Baogu Movies, Videoland Movie
- 15.204.196.147: dead=1; examples: Az Cinema
- 200.115.120.1: unknown=1; examples: CineLatino
- 38.188.186.47: dead=1; examples: Mi Musica Hits
- 45.130.161.15: verified=1; examples: DHE
- 5a1178b42cc03.streamlock.net: verified=1; examples: Match Music
- 70.39.201.210: unknown=1; examples: EBC Movie
- app.ncare.live: dead=1; examples: ATN Music
- hms-cdn-mtv-datacamp.pfsdns.com: verified=1; examples: One TV
- olsp.live.dash.c4assets.com: verified=1; examples: Film4 (United Kingdom) [ ]
- rpn.bozztv.com: dead=1; examples: TVS Film Noir Network

### Stream probe details
- Excluded newly discovered ATN Music from Bangladesh — HTTP 404 confirmed by 3 independent attempts.
- Excluded newly discovered Celestial Classic Movies from International — HTTP 404 confirmed by 3 independent attempts.
- quarantined in Review: inconclusive International candidate EBC Movie — not confirmed dead or live: connection could not be confirmed: URLError.
- Excluded newly discovered now Baogu Movies from International — HTTP 404 confirmed by 3 independent attempts.
- Excluded newly discovered Videoland Movie from International — HTTP 404 confirmed by 3 independent attempts.
- Kept Match Music in Italy without tvg-logo — no authentic local repository asset was available.
- Excluded newly discovered Az Cinema from Mexico — HTTP 404 confirmed by 3 independent attempts.
- quarantined in Review: inconclusive International candidate Film Now — not confirmed dead or live: connection could not be confirmed: TimeoutError.
- quarantined in Review: inconclusive International candidate HBO 2 (Romania) — not confirmed dead or live: connection could not be confirmed: TimeoutError.
- quarantined in Review: inconclusive International candidate HBO 3 (Romania) — not confirmed dead or live: connection could not be confirmed: TimeoutError.
- quarantined in Review: inconclusive International candidate HBO (Romania) — not confirmed dead or live: connection could not be confirmed: TimeoutError.
- Kept Film4 (United Kingdom) [ ] in United Kingdom without tvg-logo — no authentic local repository asset was available.
- Excluded newly discovered Mi Musica Hits from United States — HTTP 404 confirmed by 3 independent attempts.
- Excluded newly discovered TVS Film Noir Network from United States — HTTP 404 confirmed by 3 independent attempts.
- quarantined in Review: inconclusive International candidate CineLatino — not confirmed dead or live: connection could not be confirmed: URLError.
- quarantined in Review: inconclusive International candidate SkyShowtime 1 — not confirmed dead or live: connection could not be confirmed: TimeoutError.
- quarantined in Review: inconclusive International candidate SkyShowtime 2 — not confirmed dead or live: connection could not be confirmed: TimeoutError.

## Final validation

- Run timestamp: 2027-01-01T05:53:14+06:00
- Validation status: FAIL
- M3U entries parsed: 4230
- Malformed EXTINF/URL pairs: 0
- Duplicate stream URLs: 0
- International permanent group order ordering: passed
- Discovery entries missing a logo (left blank rather than using a placeholder): 2
- Non-local discovery logo references: 0
- Geography/content policy issues: 3
- Existing non-discovery entries were not removed by the stream-validation step.
- Verified first-time identities are assigned to permanent country/genre groups; verified alternates are assigned to Backup.
- Inconclusive new streams are retained in Review; definitive dead streams are excluded.
- New permanent-group entries in this run: 3
- New Backup entries in this run: 1
- New Review entries in this run: 8

### Blockers
- International still contains 2 channel name(s) from 'Colombia', which has 17 unique primary channel names; promote them into the country group or move alternate streams to Backup. Remaining names: Claro Musica TV, Supermusica TV.
- International still contains 6 channel name(s) from 'United Kingdom', which has 35 unique primary channel names; promote them into the country group or move alternate streams to Backup. Remaining names: Film 4, Film 4, GREAT! Movies, GREAT! Movies, GREAT! Romance, GREAT! Romance, Totalmusic, Totalmusic 80s, Trace UK, Trace UK.
- International still contains 5 channel name(s) from 'Italy', which has 35 unique primary channel names; promote them into the country group or move alternate streams to Backup. Remaining names: Kiss Kiss Italia TV, RDS Social TV, RDS Social TV, RDS Social TV, Radio Bruno TV, RadioItaliaTV, V2 Beat, V2 Beat.
