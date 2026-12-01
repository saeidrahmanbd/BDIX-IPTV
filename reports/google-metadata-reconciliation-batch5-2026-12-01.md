# Google Metadata Reconciliation — Batch 5

Date: 2026-12-01  
Playlist: `IPTV-Playlist.m3u`

## Exact feed corrections

| Channel | Exact identity | Correction | Evidence |
|---|---|---|---|
| Vevo Pop Germany | `tvg-id=Vevo Pop`, `tvg-name=Vevo Pop Germany`, exact Rakuten-DE Amagi URL | Country DE; language deu | The exact Amagi URL is listed as VEVO Pop Deutschland in a German TV stream directory; German channel directories list Vevo Pop Germany, and ZassTV records German language: https://forum.digitalfernsehen.de/threads/interessante-streams-musik-tv.454714/page-2/, https://famelack.com/de/de/, https://zasstv.com/tv/germany/vevo-pop-germany |
| Poker Night In America | `Poker Night In America` | eng | A channel-specific listing identifies the US channel and English broadcast language: https://tv.10dailythings.com/channel/us/poker-night-in-america |
| Rana Cable Music | `custom.ranacablemusic` | ben | Jagobd places the exact Indian Rana Cable Music service in its Bangla Channel directory: https://www.jagobd.com/category/bangla-channel. A public playlist record carries the same channel name and Rana Cable stream family: https://pastecode.dev/s/jyvnvyjc |

## Feed-specific safety

Vevo Pop has a generic `tvg-id`, so its correction is keyed by the exact combination of ID, display name and full stream URL. A second fixture with the same ID and name but a different URL remains unchanged. This prevents the Germany correction from leaking to another Vevo Pop regional feed.

## Validation and preservation

- Regression tests cover these three corrections and the previously merged WeatherSpy, Metaleitor, Best Action TV and Red Apple 21 overrides.
- All stream URL lines are asserted unchanged.
- No channel rows, groups, logos, or channel numbers are modified.
- No language is assigned to DanceHits80 because the researched sources conflict between Russian-only and English/Russian.
- No language is assigned to Citi Channel Online because the channel directory explicitly reports it as undetermined.
