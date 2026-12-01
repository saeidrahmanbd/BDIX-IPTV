# Google Metadata Reconciliation — Batch 3

Date: 2026-12-01  
Playlist: `IPTV-Playlist.m3u`

## Exact feed corrections

| Channel | Exact feed ID | Country | Language | Evidence |
|---|---|---:|---|---|
| WeatherSpy (India) | `WeatherSpy.in@SD` | IN | hin | Channel directory identifies the exact India feed as Hindi: [TVChannel.world — WeatherSpy India](https://tvchannel.world/channel/weatherspy-in/). |
| Metaleitor TV | `MetaleitorTV.us@SD` | US | spa | Independent channel directories identify the US feed and Spanish language: [TVChannel.world — Metaleitor TV US](https://tvchannel.world/channel/metaleitor-tv-us/) and [Sporio TV — Metaleitor TV](https://sporio.tv/hi/channel/metaleitor-tv). |

The corrections are exact-ID scoped in `scripts/iptv_metadata_backfill.py`. They do not apply to similarly named channels or other feeds.

## Validation and preservation

- Added regression assertions for both exact country and language overrides.
- Added a fixture test proving the two original stream URL lines remain byte-for-byte unchanged.
- No playlist rows, groups, channel numbers, logos, or stream URLs are edited by this metadata-rule change.
- No additional country or language was inferred from a generic group, audience, CDN, or programme origin.

## Deliberately unresolved

All other `tvg-language="und"` and blank-country records remain unchanged until exact feed evidence is available. In particular, the FILMBOX+ Emotion/Festival source listings conflict on the available audio-language set, so those feeds are not assigned a guessed language. DanceHits80's available listing confirms Russia but does not publish a specific audio language.
