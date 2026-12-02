# International Channel Discovery

- Last scan: 2026-12-02T07:17:57.229+06:00 (Asia/Dhaka)
- Source: `https://iptv-org.github.io/iptv/index.category.m3u`
- Source records parsed: 12249
- Existing playlist records: 4011
- Existing logo references localized/repaired: 0
- Existing logo references removed because no safe local asset was available: 0
- Exact source URLs already in playlist: 2341
- Duplicate URLs within source feed: 0
- New eligible source records after URL/policy filtering: 135
- New Adult candidates admitted: 0 (expected: 0 under the Movies/Music-only policy)
- Country threshold: 5 unique primary identities for every country except Bangladesh and India, including Pakistan.
New International discovery is restricted to clearly dedicated Movies and Music channels from any verified country, with no country-specific genre exemptions. News, Sports, Kids, Religious, Documentary/Wildlife, Fashion, Adult, general entertainment, TV-series and ambiguous or unverified genre candidates are rejected. Existing protected legacy rows remain governed by the preservation and permanent group-order rules; they are not discovery exceptions.
- Pakistan uses the Pakistani group only after five unique primary channel identities; below five, eligible Pakistani channels remain in International.
Eligible new candidates are staged in New Channels/New Backups for manual review. Ineligible or country-ambiguous candidates remain in Review. Existing protected legacy rows remain subject to preservation rules; new Adult channels are not eligible. Missing authentic logos are left blank rather than invented.
- Only discovery queues are filtered. Eligible orphan Backup rows with no matching primary identity are migrated into their primary group before the five-channel threshold is evaluated; valid alternate streams remain in Backup.
- The workflow probes newly discovered and queued stream URLs; inconclusive candidates remain in review queues for manual checking, and only definitively dead streams are removed.
- New Channels staged for manual review: 50
- New Backups staged for manual review: 2
- Category migrations: 4
- Existing discovery-queue entries removed: 0

## New primary channels

- **AMC (United States) (1080p) [Geo-blocked]** — New Channels — US — http://41.205.93.154/AMC/index.m3u8
- **AMC Latin America (1080p)** — New Channels — US — http://15.204.246.24:8080/AMCHD/index.m3u8
- **Az Cinema (1080p)** — New Channels — MX — http://15.204.196.147:22880/CABLE-MAGES-AZCINEMA/video.m3u8
- **Film & Arts (1080p)** — New Channels — AR — http://15.204.246.24:8080/FilmArtsHD/index.m3u8
- **FilmUA Live** — New Channels — UA — https://dash2.antik.sk/live/test_film_life_atktv/playlist.m3u8
- **HomePlus** — New Channels — IR — https://homeplushls.wns.live/hls/stream.m3u8
- **ICC plus (1080p)** — New Channels — US — https://icchls.wns.live/hls/stream.m3u8
- **More TV Sci-fi** — New Channels — DE — https://jmp2.uk/plu-645e00d5d3fdde000829463a.m3u8
- **Mosfilm Gold Collection (576p)** — New Channels — RU — http://31.222.235.15/mosfilm/index.m3u8
- **Patriot (720p)** — New Channels — RU — https://stream.smotrim.ru/hls2/static/playlist_4.m3u8
- **Pluto TV Ferne Galaxien** — New Channels — DE — https://jmp2.uk/plu-68ada46d5190a45dc9c45af1.m3u8
- **Pluto TV Film Ancora Piu Romantici** — New Channels — DE — https://jmp2.uk/plu-699d87093d5dba980705cca8.m3u8
- **Pluto TV Notti di Sangue** — New Channels — DE — https://jmp2.uk/plu-6911c92b4316999535eb1e08.m3u8
- **Pluto TV Notti di Terrore** — New Channels — DE — https://jmp2.uk/plu-6911c8dd8caba6f046c5c5d5.m3u8
- **Pluto TV Weihnachten im Sommer** — New Channels — DE — https://jmp2.uk/plu-642ad072283aa4000806148c.m3u8
- **Rakuten TV Action Movies (1080p)** — New Channels — ES — https://a9c57ec7ec5e4b7daeacc6316a0bb404.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6069/master.m3u8
- **Rakuten TV Action Movies Finland (1080p)** — New Channels — ES — https://bca5a421a70c46ad911efd0a4767c4bf.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6075/master.m3u8
- **Rakuten TV Action Movies Germany (1080p)** — New Channels — ES — https://284824cf70404fdfb6ddf9349009c710.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6066/master.m3u8
- **Rakuten TV Action Movies Italy (1080p)** — New Channels — ES — https://87f2e2e5e7624e3bad85da1ca2ed31a7.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6067/master.m3u8
- **Rakuten TV Action Movies UK (1080p)** — New Channels — ES — https://54045f0c40fd442c8b06df076aaf1e85.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6065/master.m3u8
- **Rakuten TV Comedy Movies (1080p)** — New Channels — ES — https://71db867f03ce4d71a29e92155f07ab87.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6180/master.m3u8
- **Rakuten TV Comedy Movies Finland (1080p)** — New Channels — ES — https://a300af98e00746e2acf2346f43e47bd1.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6191/master.m3u8
- **Rakuten TV Comedy Movies Germany (1080p)** — New Channels — ES — https://ecac08c9e2214375b907d6825aaf9a01.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6182/master.m3u8
- **Rakuten TV Comedy Movies Italy (1080p)** — New Channels — ES — https://b8bc6c4b9be64bd6aeb3b92aa8521ed4.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6184/master.m3u8
- **Rakuten TV Comedy Movies UK (1080p)** — New Channels — ES — https://9be783d652cd4b099cf63e1dc134c4a3.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6181/master.m3u8
- **Rakuten TV Drama Movies (1080p)** — New Channels — ES — https://a7089c89d85f453d850c4a1518b43076.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6092/master.m3u8
- **Rakuten TV Drama Movies Finland (1080p)** — New Channels — ES — https://d7e8ee3c924d4305a0c1840fe94c5d36.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6102/master.m3u8
- **Rakuten TV Drama Movies Germany (1080p)** — New Channels — ES — https://968754c2483045c1a9a7f677caec35b6.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6096/master.m3u8
- **Rakuten TV Drama Movies Italy (1080p)** — New Channels — ES — https://f84e0b1628464fab846160df957f269e.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6094/master.m3u8
- **Rakuten TV Drama Movies UK (1080p)** — New Channels — ES — https://fee09fd665814f51b939b6d106cf5f66.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6093/master.m3u8
- **Rakuten TV Family Movies (1080p)** — New Channels — ES — https://b0d59c8c98974e708e5ccb9a27cdfdfc.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6205/master.m3u8
- **Rakuten TV Family Movies Finland (1080p)** — New Channels — ES — https://758ee983d61e400381dea6fa8154f4e0.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6227/master.m3u8
- **Rakuten TV Family Movies Germany (1080p)** — New Channels — ES — https://af230031eeac45f3b78d4f8a13265105.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6209/master.m3u8
- **Rakuten TV Family Movies Italy (1080p)** — New Channels — ES — https://3315fc3e7276420f895e19cf807dbee1.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6215/master.m3u8
- **Rakuten TV Family Movies UK (1080p)** — New Channels — ES — https://e3207568b726401995c25670faaf32e4.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6203/master.m3u8
- **Rakuten TV Nordic Films (1080p)** — New Channels — ES — https://4aa9ef08b70d4b0c8f3519c5950b1930.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6303/master.m3u8
- **Rakuten TV Top Movies (1080p)** — New Channels — ES — https://ff335120300e4742a2b135ee9a9e7df8.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-5983/master.m3u8
- **Rakuten TV Top Movies Finland (1080p)** — New Channels — ES — https://1d1b0d4cb6ae4c31985d13221795695b.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-6057/master.m3u8
- **Rakuten TV Top Movies Germany (1080p)** — New Channels — ES — https://cbb622b29f5d43b598991f3fa19de291.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-5985/master.m3u8
- **Rakuten TV Top Movies Italy (1080p)** — New Channels — ES — https://d4a4999341764c67a67e9ec9eb3790ab.mediatailor.eu-west-1.amazonaws.com/v1/master/0547f18649bd788bec7b67b746e47670f558b6b2/production-LiveChannel-5984/master.m3u8
- **Summer of Movies** — New Channels — US — https://jmp2.uk/plu-6654adb1f99922000854388c.m3u8
- **TVS Film Noir Network (720p)** — New Channels — US — https://rpn.bozztv.com/trn01/gusa-TVSFilmNoir/index.m3u8
- **Viasat Kino (Ukraine) Romania** — New Channels — UA — https://flash1.bogulus1.cfd/tivi10/usergenrxs4f7zc.m3u8
- **7 RadioVisione (720p)** — New Channels — IT — https://stream10.xdevel.com/video1s976543-1932/stream/playlist.m3u8
- **Andina RTV (720p)** — New Channels — PE — https://live-evg8.tv360.bitel.com.pe/bitel/andinatvSRT/playlist.m3u8
- **ATN Music (360p)** — New Channels — BD — https://app.ncare.live/c3VydmVyX8RpbEU9Mi8xNy8yMDE0GIDU6RgzQ6NTAgdEoaeFzbF92YWxIZTO0U0ezN1IzMyfvcGVMZEJCTEFWeVN3PTOmdFsaWRtaW51aiPhnPTI/atnmusic.stream/playlist.m3u8
- **BRIDGE Classic (576p)** — New Channels — RU — http://5.188.159.128:8070/Bridge_TV_Classic/index.m3u8
- **BRIDGE Hits (576p)** — New Channels — RU — http://5.188.159.128:8070/Bridge_TV_Hits/index.m3u8
- **Concert Channel (720p)** — New Channels — US — https://jmp2.uk/plu-6868152657543d1f8be4ece3.m3u8
- **D Music (1280p) [Not 24/7]** — New Channels — KH — http://43.252.18.195:5080/live/streams/WCVNews.playlist.m3u8

## Adult candidates (new discovery excludes Adult)


## Backup alternates

- **HBO Asia** — SG — http://103.148.210.190:8000/play/a0s8/index.m3u8
- **8XM** — PK — https://cdn4.mjunoon.tv:8087/streamtest/131M/chunks.m3u8

## Country Migrations

- **FashionTV (India)**: `Indian Entertainment` → `Review`
- **FashionTV (India)**: `Indian Entertainment` → `Review`
- **FashionTV Paris L'Original**: `Fashion TV` → `Review`
- **FashionTV Paris L'Original**: `Fashion TV` → `Review`

## Existing discovery-queue entries removed


## Rejections

- Indian news channel is prohibited: 289
- Indian religious channel is prohibited: 122
- News is outside the Movies/Music-only discovery policy: 757
- Pakistani news channel is prohibited: 29
- Pakistani religious channel is prohibited: 16
- TV series is not a dedicated Movie/Music channel: 24
- channel is not clearly dedicated to Movies or Music: 33
- country is unknown or ambiguous: 11
- general entertainment is not a dedicated Movie/Music channel: 67
- known Indian prohibited brand/category is prohibited: 19
- non-Movie/Music genre is outside the discovery policy: 1412
- non-real/test channel: 1
- permanently banned channel: 11
- source category is not Movies or Music: 6485
- test/VOD/non-TV name: 301
- unsafe or tokenized URL: 196

## Stream verification

- Run timestamp: 2026-12-02T05:34:31+06:00
- Mode: international
- New entries and discovery queues probed: 52
- Verified live media responses: 1
- Verified new primary channels retained in New Channels: 1
- Verified alternate streams retained in New Backups: 0
- Inconclusive candidates retained for manual review: 0
- Unverified backup streams moved to Review: 1
- Definitively dead new candidates removed: 50
- Duplicate newly discovered stream entries removed: 0
- Country-group rows consolidated after stream probing: 0
- Logo references localized to authentic repository assets: 0
- Candidates retained without authentic local logos (no placeholder used): 0

### Stream probe details
- Removed newly discovered 8XM from New Backups — HTTP 404.
- Moved unverified alternate stream HBO Asia from New Backups to Review — probe was inconclusive (connection could not be confirmed: URLError).
- Removed newly discovered 7 RadioVisione (720p) from New Channels — HTTP 404.
- Removed newly discovered AMC (United States) (1080p) [Geo-blocked] from New Channels — HTTP 404.
- Removed newly discovered AMC Latin America (1080p) from New Channels — HTTP 404.
- Removed newly discovered Andina RTV (720p) from New Channels — HTTP 404.
- Removed newly discovered ATN Music (360p) from New Channels — HTTP 404.
- Removed newly discovered Az Cinema (1080p) from New Channels — HTTP 404.
- Removed newly discovered BRIDGE Classic (576p) from New Channels — HTTP 404.
- Removed newly discovered Concert Channel (720p) from New Channels — HTTP 404.
- Removed newly discovered D Music (1280p) [Not 24/7] from New Channels — HTTP 404.
- Removed newly discovered Film & Arts (1080p) from New Channels — HTTP 404.
- Removed newly discovered FilmUA Live from New Channels — HTTP 404.
- Removed newly discovered HomePlus from New Channels — HTTP 404.
- Removed newly discovered ICC plus (1080p) from New Channels — HTTP 404.
- Removed newly discovered More TV Sci-fi from New Channels — HTTP 404.
- Removed newly discovered Mosfilm Gold Collection (576p) from New Channels — HTTP 404.
- Removed newly discovered Patriot (720p) from New Channels — HTTP 404.
- Removed newly discovered Pluto TV Ferne Galaxien from New Channels — HTTP 404.
- Removed newly discovered Pluto TV Film Ancora Piu Romantici from New Channels — HTTP 404.
- Removed newly discovered Pluto TV Notti di Sangue from New Channels — HTTP 404.
- Removed newly discovered Pluto TV Notti di Terrore from New Channels — HTTP 404.
- Removed newly discovered Pluto TV Weihnachten im Sommer from New Channels — HTTP 404.
- Removed newly discovered Rakuten TV Action Movies (1080p) from New Channels — HTTP 404.
- Removed newly discovered Rakuten TV Action Movies Finland (1080p) from New Channels — HTTP 404.
- Removed newly discovered Rakuten TV Action Movies Germany (1080p) from New Channels — HTTP 404.
- Removed newly discovered Rakuten TV Action Movies Italy (1080p) from New Channels — HTTP 404.
- Removed newly discovered Rakuten TV Action Movies UK (1080p) from New Channels — HTTP 404.
- Removed newly discovered Rakuten TV Comedy Movies (1080p) from New Channels — HTTP 404.
- Removed newly discovered Rakuten TV Comedy Movies Finland (1080p) from New Channels — HTTP 404.
- Removed newly discovered Rakuten TV Comedy Movies Germany (1080p) from New Channels — HTTP 404.
- Removed newly discovered Rakuten TV Comedy Movies Italy (1080p) from New Channels — HTTP 404.
- Removed newly discovered Rakuten TV Comedy Movies UK (1080p) from New Channels — HTTP 404.
- Removed newly discovered Rakuten TV Drama Movies (1080p) from New Channels — HTTP 404.
- Removed newly discovered Rakuten TV Drama Movies Finland (1080p) from New Channels — HTTP 404.
- Removed newly discovered Rakuten TV Drama Movies Germany (1080p) from New Channels — HTTP 404.
- Removed newly discovered Rakuten TV Drama Movies Italy (1080p) from New Channels — HTTP 404.
- Removed newly discovered Rakuten TV Drama Movies UK (1080p) from New Channels — HTTP 404.
- Removed newly discovered Rakuten TV Family Movies (1080p) from New Channels — HTTP 404.
- Removed newly discovered Rakuten TV Family Movies Finland (1080p) from New Channels — HTTP 404.
- Removed newly discovered Rakuten TV Family Movies Germany (1080p) from New Channels — HTTP 404.
- Removed newly discovered Rakuten TV Family Movies Italy (1080p) from New Channels — HTTP 404.
- Removed newly discovered Rakuten TV Family Movies UK (1080p) from New Channels — HTTP 404.
- Removed newly discovered Rakuten TV Nordic Films (1080p) from New Channels — HTTP 404.
- Removed newly discovered Rakuten TV Top Movies (1080p) from New Channels — HTTP 404.
- Removed newly discovered Rakuten TV Top Movies Finland (1080p) from New Channels — HTTP 404.
- Removed newly discovered Rakuten TV Top Movies Germany (1080p) from New Channels — HTTP 404.
- Removed newly discovered Rakuten TV Top Movies Italy (1080p) from New Channels — HTTP 404.
- Removed newly discovered Summer of Movies from New Channels — HTTP 404.
- Removed newly discovered TVS Film Noir Network (720p) from New Channels — HTTP success returned an HTML/error page, not a TV stream.
- Removed newly discovered Viasat Kino (Ukraine) Romania from New Channels — HTTP success returned an HTML/error page, not a TV stream.

## Final validation

- Run timestamp: 2026-12-02T05:34:32+06:00
- Validation status: SUPERSEDED — the original validator did not detect existing-row reordering; see Preservation repair section.
- M3U entries parsed: 4013
- Malformed EXTINF/URL pairs: 0
- Duplicate stream URLs: 0
- Review/Backup/Not Playing/Adult ordering: passed
- Discovery entries missing a logo (left blank rather than using a placeholder): 0
- Non-local discovery logo references: 0
- Geography/content policy issues: 0
- Existing non-discovery entries were not removed by the stream-validation step.

## Preservation repair and independent revalidation

- Repair timestamp: **2026-12-02T07:17:04.663+06:00** (Asia/Dhaka)
- The previous discovery publication had reordered existing entries and moved two legacy Fashion TV rows. Those changes were not authorized by discovery.
- Restored the exact **4,011** pre-discovery EXTINF blocks, including their original URLs, metadata, group assignments, channel numbers, and relative order.
- Retained only the two newly discovered rows: **BRIDGE Hits (576p)** in New Channels (verified Music channel, Russia) and **HBO Asia** in Review (Movies identity, Singapore; alternate stream probe inconclusive).
- Both retained rows now reference authentic local assets under `/logos/`; no external or placeholder artwork is used.
- Restored the original International group registry and appended the two discovery queue titles after the existing groups. IPTV group order was not copied.
- Independent reconstruction checks: **4,013** total entries; **0** malformed EXTINF/URL pairs; **0** duplicate stream URLs; **4,011/4,011** original blocks preserved byte-for-byte and in order; present groups follow the restored registry.
- No existing playlist entry was deleted, reclassified, regrouped, renumbered, or reordered during this repair.
- The corrected workflow's official GitHub Actions validation remains required after merge; this local reconstruction check is not a substitute for that run.
