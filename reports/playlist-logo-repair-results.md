# IPTV Playlist Logo Repair Results

Run time: **2026-12-14 16:18 UTC**  
Repository-first local logo search completed before external lookup.  
IPTV-org data: loaded  
Historical mapping index: loaded 336 historical name mappings

## Results by playlist

| Playlist | Entries | References changed | Active missing after | Review missing after | Adult missing metadata (untouched) | Adult entries skipped (all) | Generated fallbacks | Known generic/contaminated refs after | Unresolved repair targets |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| IPTV-Playlist.m3u | 1651 | 1 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| International-Playlist.m3u | 4117 | 3 | 9 | 8 | 374 | 397 | 0 | 0 | 17 |

## Repair log

| Playlist | Line | Channel | Previous logo | Replacement | Source | Attribution | Result |
|---|---:|---|---|---|---|---|---|
| IPTV-Playlist.m3u | 1554 | TVS Music Network | (missing) | tvs-music-network-9b5936f4006146e4e1e9.png | [Exact TVSMusicNetwork.us entry and matching logo reference in a public channel playlist](https://github.com/vbelevcev/SkyTV/blob/main/UzbaTVFull.m3u8) | Community playlist source attribution; original TVS branding rights retained by the broadcaster | replaced |
| IPTV-Playlist.m3u | 1654 | Heritage+ | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 1843 | Asia Flix TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 1849 | Bigscreen TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 1963 | Sine Plus | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 2129 | Barbie and Friends | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 2177 | Discovery Kids Brazil | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 3197 | Sky Sports GT | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 3491 | Four in a Bed | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 3929 | TVS Music Network | (missing) | tvs-music-network-9b5936f4006146e4e1e9.png | Reused repaired exact-name logo |  | replaced |
| International-Playlist.m3u | 4167 | Armenia Premium | (missing) | armenia-premium-9b5936f4006146e4e1e9.png | [Exact Armenia Premium channel listing](https://gist.github.com/Hyperat0m/d33781da55beef57e91956f9e35b31b3) | Broadcaster logo served by a community playlist; reuse rights not specified | replaced |
| International-Playlist.m3u | 4385 | CCTV-9 | (missing) | cctv-9-9b5936f4006146e4e1e9.png | [IPTV-org exact ID: CCTV9.cn](https://i.imgur.com/3tivvMm.png) | IPTV-org public logo dataset — https://github.com/iptv-org/database | replaced |
| International-Playlist.m3u | 4443 | Cinema | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4925 | Gopal Bhar TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4963 | Heritage+ | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 5369 | NewFlix | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 6057 | TV 21 International | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 6059 | TV 21 International | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 6083 | TVS Sports Bureau | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 6281 | Первый Музыкальный RU BY | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 8119 | 7 RadioVisione (720p) | (missing) | (none) | IPTV-org exact ID: 7RadioVisione.it |  | Download/validation failed: HTTP Error 523: <none> |
| International-Playlist.m3u | 8119 | 7 RadioVisione (720p) | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 8121 | Abdulmajeed Abdullah (1080p) | (missing) | (none) | IPTV-org exact ID: AbdulmajeedAbdullah.sa |  | Download/validation failed: HTTP Error 403: Forbidden |
| International-Playlist.m3u | 8121 | Abdulmajeed Abdullah (1080p) | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |

## Quality rule

- Exact, clean local assets are searched first; then curated, source-attributed external logo URLs are downloaded and validated.
- If no exact authentic asset is available, leave the logo unresolved for manual verification; never generate substitute artwork.
- Contaminated, mismatched, placeholder, generic, and generated-fallback assets are never assigned to tvg-logo.
- Nvision-branded filenames are prohibited in all maintained playlists.
- Original playlist entries, channel metadata, categories, and stream URLs are preserved.
