# Researched IPTV metadata corrections — 2026-11-30

## Exact channel corrections

| Channel identity | Field | Value | Evidence |
|---|---|---|---|
| Highway Thru Hell | `tvg-country` | CA | Canadian docuseries and Canadian production origin; Banijay confirms the FAST channel is the dedicated channel for the Canadian series: https://www.banijay.com/blog/2024/03/12/great-pacific-medias-highway-thru-hell-expands-international-distribution-with-dedicated-fast-channel-from-banijay-rights/ |
| SL 1 | `tvg-country` | IR | Exact iptv-org channel record identifies SL 1 as an Iranian service: https://iptv-org.github.io/channels/ir/SL1 |
| SL 1 | `tvg-language` | fas | Same exact iptv-org record identifies Persian as the feed language: https://iptv-org.github.io/channels/ir/SL1 |
| YourTime TV | `tvg-country` | US | LyngSat's exact YourTime TV listing identifies the service as United States: https://www.lyngsat.com/tvchannels/us/YourTime-TV.html |
| YourTime TV | `tvg-language` | fas | LyngSat lists the feed's audio language as Persian: https://www.lyngsat.com/tvchannels/us/YourTime-TV.html |
| TUDN | `tvg-country` | US | TUDN is the US-origin sports network formerly branded Univision Deportes: https://en.wikipedia.org/wiki/TUDN_(brand) |

## Integrity

- Applied only to exact `tvg-id` identities.
- No stream URLs, row count, channel IDs, channel numbers, or group order changed.
- Matching Backup rows are covered by the exact-ID backfill rules.
- No EPG IDs or logo assets were invented.


## Country-assignment re-review (2026-11-30)

A second source review withdrew two provisional country assignments:

- **Highway Thru Hell**: the source confirms a Canadian-origin series and a FAST channel launched first in the UK and then Australia, but does not establish the channel feed's own country of origin. The playlist country is therefore left blank rather than equating programme origin with channel origin.
- **TUDN**: the regional-feed review confirms distinct US and Mexico editions and says the generic stream does not identify which edition is used. The provisional US value is removed; the country remains blank.

Both exact-ID country overrides were removed from the backfill script so future maintenance cannot reintroduce the unsupported values. Language metadata and all stream URLs remain unchanged.
