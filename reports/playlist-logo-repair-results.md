# IPTV Playlist Logo Repair Results

Run time: **2026-12-12 17:39 UTC**  
Repository-first local logo search completed before external lookup.  
IPTV-org data: loaded  
Historical mapping index: loaded 336 historical name mappings

## Results by playlist

| Playlist | Entries | References changed | Active missing after | Review missing after | Adult missing metadata (untouched) | Adult entries skipped (all) | Generated fallbacks | Known generic/contaminated refs after | Unresolved repair targets |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| IPTV-Playlist.m3u | 1650 | 0 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| International-Playlist.m3u | 4089 | 4 | 10 | 9 | 374 | 397 | 0 | 0 | 19 |

## Repair log

| Playlist | Line | Channel | Previous logo | Replacement | Source | Attribution | Result |
|---|---:|---|---|---|---|---|---|
| IPTV-Playlist.m3u | 1654 | Heritage+ | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 991 | Bangla Jago TV | (missing) | (none) | Official Bangla Jago TV website masthead logo |  | Download/validation failed: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1011)> |
| International-Playlist.m3u | 991 | Bangla Jago TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 1965 | Asia Flix TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 1967 | Bigscreen TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 1969 | Sine Plus | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 2107 | Barbie and Friends | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 2155 | Discovery Kids Brazil | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 3181 | Sky Sports GT | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 3469 | Four in a Bed | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4463 | Cinema | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4633 | Dove Channel | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4921 | Gopal Bhar TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4959 | Heritage+ | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 5341 | NewFlix | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 5983 | True History | (missing) | (none) | IPTV-org exact unique channel name: TrueHistory.us |  | Download/validation failed: HTTP Error 403: Forbidden |
| International-Playlist.m3u | 5983 | True History | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 5997 | TV 21 International | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 5999 | TV 21 International | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 6211 | Первый Музыкальный RU BY | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 8089 | 4Y | (missing) | 4y-c2051cfb54294e0612e4.svg | [IPTV-org exact ID: 4Y.lv](https://static.wikia.nocookie.net/logopedia/images/f/f5/4Y_2025.svg) | IPTV-org public logo dataset — https://github.com/iptv-org/database | replaced |
| International-Playlist.m3u | 8091 | 7 RadioVisione (720p) | (missing) | (none) | IPTV-org exact ID: 7RadioVisione.it |  | Download/validation failed: HTTP Error 523: <none> |
| International-Playlist.m3u | 8091 | 7 RadioVisione (720p) | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 8093 | Abdulmajeed Abdullah (1080p) | (missing) | (none) | IPTV-org exact ID: AbdulmajeedAbdullah.sa |  | Download/validation failed: HTTP Error 403: Forbidden |
| International-Playlist.m3u | 8093 | Abdulmajeed Abdullah (1080p) | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 8097 | AMC Europe Ukraine | (missing) | amc-europe-ukraine-6da084f825659b4e7d0e.png | [IPTV-org exact ID: AMCEurope.uk](https://upload.wikimedia.org/wikipedia/commons/thumb/3/34/AMC_logo_2019.svg/960px-AMC_logo_2019.svg.png) | IPTV-org public logo dataset — https://github.com/iptv-org/database | replaced |
| International-Playlist.m3u | 8145 | Film Mania Poland | (missing) | film-mania-poland-2d4c70546eef48721541.png | [IPTV-org exact ID: FilmMania.hu](https://i.imgur.com/crhsomk.png) | IPTV-org public logo dataset — https://github.com/iptv-org/database | replaced |
| International-Playlist.m3u | 8153 | Memorias TV Film (1080p) | (missing) | memorias-tv-film-e792e655d52e18e1df61.png | [IPTV-org exact ID: MemoriasTVFilm.co](https://i.imgur.com/vNfjW6Y.png) | IPTV-org public logo dataset — https://github.com/iptv-org/database | replaced |

## Quality rule

- Exact, clean local assets are searched first; then curated, source-attributed external logo URLs are downloaded and validated.
- If no exact authentic asset is available, leave the logo unresolved for manual verification; never generate substitute artwork.
- Contaminated, mismatched, placeholder, generic, and generated-fallback assets are never assigned to tvg-logo.
- Nvision-branded filenames are prohibited in all maintained playlists.
- Original playlist entries, channel metadata, categories, and stream URLs are preserved.
