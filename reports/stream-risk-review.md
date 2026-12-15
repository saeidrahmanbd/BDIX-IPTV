# Stream Risk Review

Generated: **2026-12-15T06:03:56+00:00**
IPTV-Playlist.m3u SHA-256: **b52ff868271aa1133a801d33fb71ca8f99a6a818e0209c43a0ac041a3491d600**

Generated from the current playlist and latest available stream-health report. Credential-bearing routes are kept out of active groups by the quarantine rule; values remain redacted in this report.

## Summary

- /streamtest/ endpoints: **17**
- Signed/token-query endpoints: **9**
- Static route-selector parameters (not auth tokens): **1**
- Signed endpoints with expired embedded expiry: **0**
- Signed endpoints expiring within 72 hours: **0**
- Signed endpoints with no parseable expiry: **0**
- Xtream-style credential paths (credentials redacted): **22**
- Proxy/worker-host routes: **0** (0 primary, 0 Backup)
- /api/play/ relay routes: **0**
- Expiry is parsed only from explicit Unix timestamps; opaque signatures remain UNKNOWN and are never guessed.

## Latest Stream-Health Snapshot

| Metric | Count |
|---|---:|
| Streams tested | 1667 |
| Reachable | 1449 |
| Failed this check | 218 |
| Persistent failures (3+ consecutive) | 70 |

### Persistent failures

- **Jalsha Movies** — Backup — consecutive failed days: **5** — HTTP 404
- **Jalsha Movies** — Backup — consecutive failed days: **5** — HTTP 404
- **Nagorik TV** — Backup — consecutive failed days: **5** — HTTP 404
- **Nagorik TV** — Bangladesh — consecutive failed days: **5** — HTTP 404
- **Jalsha Movies** — Indian Bangla — consecutive failed days: **5** — HTTP 404
- **8XM** — Review — consecutive failed days: **16** — HTTP 404
- **A Sports** — Review — consecutive failed days: **7** — HTTP 404
- **AMN TV** — Review — consecutive failed days: **19** — HTTP 404
- **ATN Bangla** — Review — consecutive failed days: **7** — HTTP 404
- **ATN Bangla** — Review — consecutive failed days: **7** — HTTP 404
- **ATN Music** — Review — consecutive failed days: **16** — HTTP 404
- **ATN News** — Review — consecutive failed days: **7** — HTTP 404
- **Ananda TV** — Review — consecutive failed days: **7** — HTTP 404
- **Ananda TV** — Review — consecutive failed days: **7** — HTTP 404
- **Asian TV** — Review — consecutive failed days: **7** — HTTP 404
- **Asian TV** — Review — consecutive failed days: **7** — HTTP 404
- **Bangla TV** — Review — consecutive failed days: **7** — HTTP 404
- **Bangla TV** — Review — consecutive failed days: **7** — HTTP 404
- **Bangla Vision** — Review — consecutive failed days: **7** — HTTP 404
- **Bangla Vision** — Review — consecutive failed days: **7** — HTTP 404
- **Bijoy TV** — Review — consecutive failed days: **7** — HTTP 404
- **Boishakhi TV** — Review — consecutive failed days: **7** — HTTP 404
- **Boishakhi TV** — Review — consecutive failed days: **7** — HTTP 404
- **Bollywood** — Review — consecutive failed days: **15** — HTTP 404
- **CC NET** — Review — consecutive failed days: **7** — HTTP 404
- **CCV** — Review — consecutive failed days: **8** — HTTP 404
- **CNN** — Review — consecutive failed days: **7** — HTTP 404
- **Channel 1** — Review — consecutive failed days: **7** — HTTP 500
- **Channel 24** — Review — consecutive failed days: **7** — HTTP 404
- **Channel I** — Review — consecutive failed days: **7** — HTTP 404
- **DBC News** — Review — consecutive failed days: **7** — HTTP 404
- **DD Girnar** — Review — consecutive failed days: **8** — HTTP 404
- **Desh TV** — Review — consecutive failed days: **7** — HTTP 404
- **Duronto TV** — Review — consecutive failed days: **7** — HTTP 404
- **Duronto TV** — Review — consecutive failed days: **19** — HTTP 404
- **Ekattor TV** — Review — consecutive failed days: **7** — HTTP 404
- **Ekhon TV** — Review — consecutive failed days: **7** — HTTP 404
- **Ekushey TV** — Review — consecutive failed days: **7** — HTTP 404
- **Ekushey TV** — Review — consecutive failed days: **7** — HTTP 404
- **Global TV** — Review — consecutive failed days: **7** — HTTP 404
- **Green TV** — Review — consecutive failed days: **14** — HTTP 404
- **Hindi Hits** — Review — consecutive failed days: **16** — HTTP 404
- **Independent TV** — Review — consecutive failed days: **6** — HTTP 404
- **Jamuna TV** — Review — consecutive failed days: **7** — HTTP 404
- **Kalika TV** — Review — consecutive failed days: **11** — HTTP 404
- **Maasranga TV** — Review — consecutive failed days: **7** — HTTP 404
- **Maasranga TV** — Review — consecutive failed days: **7** — HTTP 404
- **Marquee Sports Network** — Review — consecutive failed days: **7** — HTTP 404
- **Mix Hollywood** — Review — consecutive failed days: **8** — HTTP 404
- **Mohona TV** — Review — consecutive failed days: **7** — HTTP 404
- **Mohona TV** — Review — consecutive failed days: **7** — HTTP 404
- **My TV** — Review — consecutive failed days: **7** — HTTP 404
- **NFL Network** — Review — consecutive failed days: **7** — HTTP 404
- **NTV** — Review — consecutive failed days: **7** — HTTP 404
- **NTV** — Review — consecutive failed days: **7** — HTTP 404
- **News 24** — Review — consecutive failed days: **7** — HTTP 404
- **Nexus TV** — Review — consecutive failed days: **7** — HTTP 404
- **Only Music** — Review — consecutive failed days: **15** — HTTP 404
- **RTV** — Review — consecutive failed days: **7** — HTTP 404
- **SA TV** — Review — consecutive failed days: **7** — HTTP 404
- **Somoy TV** — Review — consecutive failed days: **7** — HTTP 404
- **Star News** — Review — consecutive failed days: **7** — HTTP 500
- **Star Sports 2** — Review — consecutive failed days: **7** — HTTP 404
- **T Sports** — Review — consecutive failed days: **7** — HTTP 404
- **Thanima** — Review — consecutive failed days: **11** — HTTP 404
- **Untold Stories of the E R** — Review — consecutive failed days: **8** — HTTP 404
- **Zee Bangla** — Review — consecutive failed days: **7** — HTTP 404
- **Zee Bangla** — Review — consecutive failed days: **17** — HTTP 404
- **beIN SPORTS** — Review — consecutive failed days: **7** — HTTP 404
- **Real Madrid TV** — Sports — consecutive failed days: **5** — HTTP 404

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
| Animal Planet | Documentaries | vodzong.mjunoon.tv:8087 | /streamtest/Animal-Planet-158-3/playlist.m3u8 |
| Paighan TV | Religious | cdn4.mjunoon.tv:8087 | /streamtest/107M/chunks.m3u8 |
| Quran | Religious | vodzong.mjunoon.tv:8087 | /streamtest/SaudiQuran-142/playlist.m3u8 |
| Hum TV | Backup | cdn4.mjunoon.tv:8087 | /streamtest/82M/chunks.m3u8 |
| Jalwa TV | Backup | vodzong.mjunoon.tv:8087 | /streamtest/JalwaTV-135/live/135M/chunks.m3u8 |
| Minimax | Backup | vodzong.mjunoon.tv:8087 | /streamtest/disckids-157-1/playlist.m3u8 |
| 8XM | Review | cdn4.mjunoon.tv:8087 | /streamtest/131M/chunks.m3u8 |

## Signed / Token-Query Endpoints

Query values are omitted because they may be expiring signatures or access tokens.

Expiry is classified only when a numeric Unix timestamp is explicitly present (including the exp field inside hdnts). No signature/token values are written to this report.

| Channel | Group | Host | Parameter names | Expiry status | Expiry (UTC) |
|---|---|---|---|---|---|
| Boogle Bollywood | Review | yuppnimrestreammum.akamaized.net | hdnts | FUTURE | 2028-03-05T19:51:28+00:00 |
| Colors Super | Review | d1rc86nwwc9fag.cloudfront.net | hdnts | FUTURE | 2028-03-05T19:51:28+00:00 |
| ETV Cinema | Review | yupplivegcpusa.yuppcdn.net | hdnts | FUTURE | 2028-03-05T19:51:28+00:00 |
| Songdew TV | Review | yuppnimrestreammum.akamaized.net | hdnts | FUTURE | 2028-03-05T19:51:28+00:00 |
| Wah Punjabi | Review | yuppnimrestreammum.akamaized.net | hdnts | FUTURE | 2028-03-05T19:51:28+00:00 |
| WOW Kidz Hindi | Review | yuppparoriglin.akamaized.net | hdnts | FUTURE | 2028-03-05T19:51:28+00:00 |
| WOW Kidz Tamil | Review | yuppparoriglin.akamaized.net | hdnts | FUTURE | 2028-03-05T19:51:28+00:00 |
| WOW Kidz Telugu | Review | yuppparoriglin.akamaized.net | hdnts | FUTURE | 2028-03-05T19:51:28+00:00 |
| Zee Kannada | Review | yuppnimresmum.akamaized.net | hdnts | FUTURE | 2028-03-05T19:51:28+00:00 |

## Static Route Selector Parameters

The exact token=scn marker is a static route selector, not a per-user authentication token.

| Channel | Group | Host | Parameter |
|---|---|---|---|
| Colors Bangla Cinema | Review | 103.114.11.37:8081 | token=scn |

## Xtream-Style Credential Paths

Credentials are intentionally redacted; only the host and safe route pattern are shown.

| Channel | Group | Host | Redacted path |
|---|---|---|---|
| beIN SPORTS 3 | Review | foxbleu-cdn.com | /live/[REDACTED]/[REDACTED]/89342.ts |
| BEIN SPORTS 4 | Review | foxbleu-cdn.com | /live/[REDACTED]/[REDACTED]/78381.ts |
| BEIN SPORTS 5 | Review | foxbleu-cdn.com | /live/[REDACTED]/[REDACTED]/78382.ts |
| beIN SPORTS 6 | Review | foxbleu-cdn.com | /live/[REDACTED]/[REDACTED]/78383.ts |
| beIN Sports 7 | Review | rgkkw.live | /live/[REDACTED]/[REDACTED]/652316.ts |
| Colors Bangla | Review | premiumtvs.space:80 | /live/[REDACTED]/[REDACTED]/98882.ts |
| Cricbuzz | Review | rgkkw.live | /live/[REDACTED]/[REDACTED]/2494.ts |
| Fox Sports 501 | Review | rgkkw.live | /live/[REDACTED]/[REDACTED]/4748.ts |
| Independent TV | Review | premiumtvs.space | /live/[REDACTED]/[REDACTED]/423.ts |
| Nexus TV | Review | premiumtvs.space | /live/[REDACTED]/[REDACTED]/411.ts |
| SKY SPORTS | Review | rgkkw.live | /live/[REDACTED]/[REDACTED]/581307.ts |
| Sony Entertainment | Review | rgkkw.live:80 | /live/[REDACTED]/[REDACTED]/144.ts |
| Sony Max | Review | rgkkw.live:80 | /live/[REDACTED]/[REDACTED]/151.ts |
| Sony Sports Ten 3 | Review | rgkkw.live:8080 | /live/[REDACTED]/[REDACTED]/98863.ts |
| Star Movies | Review | rgkkw.live | /live/[REDACTED]/[REDACTED]/98842.ts |
| Star Sports Select 2 | Review | rgkkw.live | /live/[REDACTED]/[REDACTED]/148801.ts |
| Ten Sports | Review | rgkkw.live | /live/[REDACTED]/[REDACTED]/98.ts |
| TLC | Review | rgkkw.live:80 | /live/[REDACTED]/[REDACTED]/36.ts |
| Travel XP Bangla | Review | premiumtvs.space | /live/[REDACTED]/[REDACTED]/20622.ts |
| Zee Action | Review | rgkkw.live:80 | /live/[REDACTED]/[REDACTED]/967.ts |
| Zee Anmol | Review | rgkkw.live:80 | /live/[REDACTED]/[REDACTED]/203.ts |
| Zee Bangla | Review | rgkkw.live:80 | /live/[REDACTED]/[REDACTED]/98881.ts |

## Proxy / Worker-Host Routes

Worker routes are relayed endpoints, not direct broadcaster sources. The Sananda primary is the highest-priority route to replace with a verified direct source. Backup candidates are retained pending verification.

| Channel | Group | Host |
|---|---|---|
| — | — | — |

## Hosted /api/play/ Relay Routes

| Channel | Group | Host | Route type |
|---|---|---|---|
| — | — | — | — |

## Recommendations

- Keep fragile routes unchanged until a working, authorized replacement is confirmed.
- Test streamtest endpoints in the target IPTV player; the path name alone does not prove a route is dead.
- Do not strip or rewrite signed query parameters blindly; they may be source/session-bound.
- Keep Xtream credential paths and signed-token routes out of active playback groups; Review preserves them only for owner investigation.
- Rotate account credentials that appeared in a public repository revision; moving a row to Review does not remove values from Git history.
- Replace primary proxy/worker routes with verified direct URLs where possible; do not silently delete Backup entries.
