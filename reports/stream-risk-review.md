# Stream Risk Review

Generated: **2026-11-30T09:17:43+00:00**
IPTV-Playlist.m3u SHA-256: **202a78d1e810ae3d88aa189518cb51d5f03459f0af63c2c9875532fb22e2b5a7**

Generated from the current playlist and latest available stream-health report. This review is non-destructive; no stream URL was changed or deleted.

## Summary

- /streamtest/ endpoints: **16**
- Signed/token-query endpoints: **16**
- Signed endpoints with expired embedded expiry: **1**
- Signed endpoints expiring within 72 hours: **0**
- Signed endpoints with no parseable expiry: **4**
- Xtream-style credential paths (credentials redacted): **16**
- Proxy/worker-host routes: **26** (1 primary, 25 Backup)
- /api/play/ relay routes: **0**
- Expiry is parsed only from explicit Unix timestamps; opaque signatures remain UNKNOWN and are never guessed.

## Latest Stream-Health Snapshot

| Metric | Count |
|---|---:|
| Streams tested | 1922 |
| Reachable | 1799 |
| Failed this check | 123 |
| Persistent failures (3+ consecutive) | 3 |

### Persistent failures

- **AMN TV** — Review — consecutive failed days: **4** — HTTP 404
- **Duronto TV** — Review — consecutive failed days: **4** — HTTP 404
- **RTV** — Review — consecutive failed days: **3** — 206

## /streamtest/ Endpoints

| Channel | Group | Host | Path |
|---|---|---|---|
| 8XM | Pakistani | vodzong.mjunoon.tv:8087 | /streamtest/8XM-131/playlist.m3u8 |
| A Plus | Pakistani | cdn4.mjunoon.tv:8087 | /streamtest/118M/chunks.m3u8 |
| Ary Digital | Pakistani | cdn4.mjunoon.tv:8087 | /streamtest/84M/chunks.m3u8 |
| AVT Khyber | Pakistani | vodzong.mjunoon.tv:8087 | /streamtest/AVTKhyber-114/playlist.m3u8 |
| Bol Entertainment | Pakistani | vodzong.mjunoon.tv:8087 | /streamtest/Channel5-159-4/playlist.m3u8 |
| Green Entertainment | Pakistani | cdn4.mjunoon.tv:8087 | /streamtest/166M/chunks.m3u8 |
| Jalwa TV | Pakistani | cdn4.mjunoon.tv:8087 | /streamtest/135M/chunks.m3u8 |
| KTN TV | Pakistani | vodzong.mjunoon.tv:8087 | /streamtest/KTN-149/playlist.m3u8 |
| See TV | Pakistani | vodzong.mjunoon.tv:8087 | /streamtest/SeeTV-156/playlist.m3u8 |
| Waseb TV | Pakistani | vodzong.mjunoon.tv:8087 | /streamtest/WASEB-130/playlist.m3u8 |
| Animal Planet | Documentary & Wildlife | vodzong.mjunoon.tv:8087 | /streamtest/Animal-Planet-158-3/playlist.m3u8 |
| Paighan TV | Religious | cdn4.mjunoon.tv:8087 | /streamtest/107M/chunks.m3u8 |
| Quran | Religious | vodzong.mjunoon.tv:8087 | /streamtest/SaudiQuran-142/playlist.m3u8 |
| 8XM | Backup | cdn4.mjunoon.tv:8087 | /streamtest/131M/chunks.m3u8 |
| Hum TV | Backup | cdn4.mjunoon.tv:8087 | /streamtest/82M/chunks.m3u8 |
| Jalwa TV | Backup | vodzong.mjunoon.tv:8087 | /streamtest/JalwaTV-135/live/135M/chunks.m3u8 |

## Signed / Token-Query Endpoints

Query values are omitted because they may be expiring signatures or access tokens.

Expiry is classified only when a numeric Unix timestamp is explicitly present (including the exp field inside hdnts). No signature/token values are written to this report.

| Channel | Group | Host | Parameter names | Expiry status | Expiry (UTC) |
|---|---|---|---|---|---|
| Colors Bangla Cinema | Indian Bangla | 103.114.11.37:8081 | token | UNKNOWN | Not exposed |
| ETV Cinema | Indian Movies | yupplivegcpusa.yuppcdn.net | hdnts | FUTURE | 2028-03-05T19:51:28+00:00 |
| Boogle Bollywood | Indian Music | yuppnimrestreammum.akamaized.net | hdnts | FUTURE | 2028-03-05T19:51:28+00:00 |
| Songdew TV | Indian Music | yuppnimrestreammum.akamaized.net | hdnts | FUTURE | 2028-03-05T19:51:28+00:00 |
| Wah Punjabi | Indian Music | yuppnimrestreammum.akamaized.net | hdnts | FUTURE | 2028-03-05T19:51:28+00:00 |
| Colors Super | Indian Entertainment | d1rc86nwwc9fag.cloudfront.net | hdnts | FUTURE | 2028-03-05T19:51:28+00:00 |
| Zee Kannada | Indian Entertainment | yuppnimresmum.akamaized.net | hdnts | FUTURE | 2028-03-05T19:51:28+00:00 |
| WOW Kidz Hindi | Kids | yuppparoriglin.akamaized.net | hdnts | FUTURE | 2028-03-05T19:51:28+00:00 |
| WOW Kidz Tamil | Kids | yuppparoriglin.akamaized.net | hdnts | FUTURE | 2028-03-05T19:51:28+00:00 |
| WOW Kidz Telugu | Kids | yuppparoriglin.akamaized.net | hdnts | FUTURE | 2028-03-05T19:51:28+00:00 |
| Major League Cricket | Sports | bl.rutube.ru | e | FUTURE | 2035-09-29T13:14:34+00:00 |
| PTV Sports HD | Sports | tvsen7.aynaott.com | e | EXPIRED | 2026-07-15T08:04:11+00:00 |
| Star Sports 1 | Sports | 103.114.11.37:8081 | token | UNKNOWN | Not exposed |
| Star Sports Select 1 | Sports | 103.114.11.37:8081 | token | UNKNOWN | Not exposed |
| Star Sports Select 2 | Sports | 103.114.11.37:8081 | token | UNKNOWN | Not exposed |
| Studio Yuva | Backup | d2gvyg6lvauoko.cloudfront.net | hdnts | FUTURE | 2028-03-05T19:51:28+00:00 |

## Xtream-Style Credential Paths

Credentials are intentionally redacted; only the host and safe route pattern are shown.

| Channel | Group | Host | Redacted path |
|---|---|---|---|
| Independent TV | Bangladesh | premiumtvs.space | /live/[REDACTED]/[REDACTED]/423.ts |
| BEIN SPORTS 4 | Sports | foxbleu-cdn.com | /live/[REDACTED]/[REDACTED]/78381.ts |
| BEIN SPORTS 5 | Sports | foxbleu-cdn.com | /live/[REDACTED]/[REDACTED]/78382.ts |
| beIN Sports 7 | Sports | rgkkw.live | /live/[REDACTED]/[REDACTED]/652316.ts |
| Fox Sports 501 HD | Sports | rgkkw.live | /live/[REDACTED]/[REDACTED]/4748.ts |
| SKY SPORTS 4K | Sports | rgkkw.live | /live/[REDACTED]/[REDACTED]/581307.ts |
| Sony Sports Ten 3 HD Hindi | Sports | rgkkw.live:8080 | /live/[REDACTED]/[REDACTED]/98863.ts |
| Star Sports Select 2 HD | Sports | rgkkw.live | /live/[REDACTED]/[REDACTED]/148801.ts |
| Ten Sports HD | Sports | rgkkw.live | /live/[REDACTED]/[REDACTED]/98.ts |
| beIN SPORTS 3 | Backup | foxbleu-cdn.com | /live/[REDACTED]/[REDACTED]/89342.ts |
| beIN SPORTS 6 | Backup | foxbleu-cdn.com | /live/[REDACTED]/[REDACTED]/78383.ts |
| CricBuzz | Backup | rgkkw.live | /live/[REDACTED]/[REDACTED]/2494.ts |
| Disney Channel | Backup | rgkkw.live | /live/[REDACTED]/[REDACTED]/19741.ts |
| Zee Action | Backup | rgkkw.live:80 | /live/[REDACTED]/[REDACTED]/967.ts |
| Zee Anmol | Backup | rgkkw.live:80 | /live/[REDACTED]/[REDACTED]/203.ts |
| Zee Bangla | Backup | rgkkw.live:80 | /live/[REDACTED]/[REDACTED]/98881.ts |

## Proxy / Worker-Host Routes

Worker routes are relayed endpoints, not direct broadcaster sources. The Sananda primary is the highest-priority route to replace with a verified direct source. Backup candidates are retained pending verification.

| Channel | Group | Host |
|---|---|---|
| Enter TV | Review | iptvlive.ahmed-bd-org.workers.dev |
| ATN Bangla | Backup | iptvlive.ahmed-bd-org.workers.dev |
| ATN News | Backup | iptv-proxy.ahmed-bd-org.workers.dev |
| Bangla TV | Backup | iptvlive.ahmed-bd-org.workers.dev |
| Bangla Vision | Backup | iptvlive.ahmed-bd-org.workers.dev |
| Bhojpuri Cinema | Backup | iptvlive.ahmed-bd-org.workers.dev |
| Boishakhi TV | Backup | iptvlive.ahmed-bd-org.workers.dev |
| Channel I | Backup | iptvlive.ahmed-bd-org.workers.dev |
| Channel S | Backup | iptvlive.ahmed-bd-org.workers.dev |
| DBC News | Backup | iptvlive.ahmed-bd-org.workers.dev |
| Enterr10 Bangla | Backup | iptvlive.ahmed-bd-org.workers.dev |
| Epic Music | Backup | iptvlive.ahmed-bd-org.workers.dev |
| Jago News 24 | Backup | iptvlive.ahmed-bd-org.workers.dev |
| Jamuna TV | Backup | iptv-proxy.ahmed-bd-org.workers.dev |
| Jamuna TV | Backup | iptvlive.ahmed-bd-org.workers.dev |
| ME TV | Backup | iptvlive.ahmed-bd-org.workers.dev |
| Movie Bangla | Backup | iptvlive.ahmed-bd-org.workers.dev |
| News 24 | Backup | iptvlive.ahmed-bd-org.workers.dev |
| NTV | Backup | iptvlive.ahmed-bd-org.workers.dev |
| PTC Music | Backup | iptvlive.ahmed-bd-org.workers.dev |
| Rongeen TV | Backup | iptvlive.ahmed-bd-org.workers.dev |
| SA TV | Backup | iptvlive.ahmed-bd-org.workers.dev |
| SA TV | Backup | iptvlive.ahmed-bd-org.workers.dev |
| Sananda | Backup | iptvlive.ahmed-bd-org.workers.dev |
| Somoy TV | Backup | iptvlive.ahmed-bd-org.workers.dev |
| Zee Bangla | Backup | iptvlive.ahmed-bd-org.workers.dev |

## Hosted /api/play/ Relay Routes

| Channel | Group | Host | Route type |
|---|---|---|---|
| — | — | — | — |

## Recommendations

- Keep fragile routes unchanged until a working, authorized replacement is confirmed.
- Test streamtest endpoints in the target IPTV player; the path name alone does not prove a route is dead.
- Do not strip or rewrite signed query parameters blindly; they may be source/session-bound.
- Move Xtream credentials out of the public playlist when authorized replacement routing exists, and rotate exposed credentials as appropriate.
- Replace primary proxy/worker routes with verified direct URLs where possible; do not silently delete Backup entries.
