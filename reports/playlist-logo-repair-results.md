# IPTV Playlist Logo Repair Results

Run time: **2026-11-30 03:51 UTC**  
Repository-first local logo search completed before external lookup.  
IPTV-org data: loaded  
Historical mapping index: loaded 336 historical name mappings

## Results by playlist

| Playlist | Entries | References changed | Active missing after | Review missing after | Adult missing metadata (untouched) | Adult entries skipped (all) | Generated fallbacks | Known generic/contaminated refs after | Unresolved repair targets |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| IPTV-Playlist.m3u | 1418 | 3 | 2 | 0 | 0 | 0 | 0 | 0 | 2 |
| International-Playlist.m3u | 3379 | 0 | 5 | 14 | 364 | 372 | 0 | 0 | 19 |

## Repair log

| Playlist | Line | Channel | Previous logo | Replacement | Source | Attribution | Result |
|---|---:|---|---|---|---|---|---|
| IPTV-Playlist.m3u | 1500 | Sky Sport LaLiga | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| IPTV-Playlist.m3u | 1504 | Sky Sports GT | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| IPTV-Playlist.m3u | 1798 | One Golf | (missing) | one-golf-36270d54cd690374be10.png | [IPTV-org exact ID: OneGolf.pk](https://i.imgur.com/7JhaEW5.png) | IPTV-org public logo dataset — https://github.com/iptv-org/database | replaced |
| IPTV-Playlist.m3u | 1804 | PTV Home | (missing) | ptv-home-c2027c7a9e3a635dc6b6.png | [IPTV-org exact ID: PTVHome.pk](https://i.imgur.com/O1Bavlz.png) | IPTV-org public logo dataset — https://github.com/iptv-org/database | replaced |
| IPTV-Playlist.m3u | 1814 | Ten Sports Pakistan | (missing) | ten-sports-pakistan-34682c032cf2dc5d12e9.jpg | [IPTV-org exact ID: TenSportsPakistan.pk](https://i.imgur.com/58dIRkS.jpeg) | IPTV-org public logo dataset — https://github.com/iptv-org/database | replaced |
| International-Playlist.m3u | 1075 | DanceTV Algorhythm | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 1113 | Persiana Vibe | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 2249 | Asia Flix TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 2255 | Bigscreen TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 2399 | Sine Plus | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 3237 | Abdulmajeed Abdullah | (missing) | (none) | IPTV-org exact ID: AbdulmajeedAbdullah.sa |  | Download/validation failed: HTTP Error 403: Forbidden |
| International-Playlist.m3u | 3237 | Abdulmajeed Abdullah | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 3431 | Bangla Jago TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 3651 | Cinema | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 3723 | DanceTV EDM Mainstage | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 3725 | DanceTV Minimal Tech | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4127 | Gopal Bhar TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4211 | Id Investigation Discovery | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4609 | NewFlix | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4617 | Nick Jr East | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4725 | Persiana Latino | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 5253 | Trace Gospel Nigeria and East Africa | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 5255 | Trace Gospel Southern Africa | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 5299 | Travel Channel East | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 5331 | TV 21 International | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |

## Quality rule

- Exact, clean local assets are searched first; then curated, source-attributed external logo URLs are downloaded and validated.
- If no exact authentic asset is available, leave the logo unresolved for manual verification; never generate substitute artwork.
- Contaminated, mismatched, placeholder, generic, and generated-fallback assets are never assigned to tvg-logo.
- Nvision-branded filenames are prohibited in all maintained playlists.
- Original playlist entries, channel metadata, categories, and stream URLs are preserved.
