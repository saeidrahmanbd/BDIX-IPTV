# IPTV Playlist Logo Repair Results

Run time: **2026-12-21 09:13 UTC**  
Repository-first local logo search completed before external lookup.  
IPTV-org data: loaded  
Historical mapping index: loaded 336 historical name mappings

## Results by playlist

| Playlist | Entries | References changed | Active missing after | Review missing after | Adult missing metadata (untouched) | Adult entries skipped (all) | Generated fallbacks | Known generic/contaminated refs after | Unresolved repair targets |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| IPTV-Playlist.m3u | 1608 | 1 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| International-Playlist.m3u | 4185 | 2 | 4 | 14 | 374 | 397 | 0 | 0 | 18 |

## Repair log

| Playlist | Line | Channel | Previous logo | Replacement | Source | Attribution | Result |
|---|---:|---|---|---|---|---|---|
| IPTV-Playlist.m3u | 1668 | Heritage+ | (missing) | heritage-plus.png | [Exact clean asset found in repository /logos (including /unused)](https://github.com/saeidrahmanbd/BDIX-IPTV/tree/main/logos) |  | replaced |
| International-Playlist.m3u | 1871 | Asia Flix TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 1875 | Bigscreen TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 1985 | Sine Plus | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 3093 | Sky Sports GT | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 3927 | 7 RadioVisione | (missing) | (none) | IPTV-org exact ID: 7RadioVisione.it |  | Download/validation failed: HTTP Error 523: <none> |
| International-Playlist.m3u | 3927 | 7 RadioVisione | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 3979 | Abdulmajeed Abdullah | (missing) | (none) | IPTV-org exact ID: AbdulmajeedAbdullah.sa |  | Download/validation failed: HTTP Error 403: Forbidden |
| International-Playlist.m3u | 3979 | Abdulmajeed Abdullah | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4115 | Armenia Premium | (missing) | (none) | Exact Armenia Premium channel listing |  | Download/validation failed: source response is not a valid supported image |
| International-Playlist.m3u | 4115 | Armenia Premium | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4381 | CCTV-9 | (missing) | (none) | IPTV-org exact ID: CCTV9.cn |  | Download/validation failed: source response is not a valid supported image |
| International-Playlist.m3u | 4381 | CCTV-9 | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4449 | Cinema | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 5065 | Gopal Bhar TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 5129 | Heritage+ | (missing) | heritage-plus.png | Reused repaired exact-name logo |  | replaced |
| International-Playlist.m3u | 5475 | Mohammed Abdo | (missing) | (none) | IPTV-org exact ID: MohammedAbdo.sa |  | Download/validation failed: HTTP Error 403: Forbidden |
| International-Playlist.m3u | 5475 | Mohammed Abdo | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 5613 | NewFlix | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 5897 | Rouge TV | (missing) | rouge-tv-5bb327e21ce347ceaa99.png | [IPTV-org exact ID: RougeTV.ch](https://i.imgur.com/hx3exCH.png) | IPTV-org public logo dataset — https://github.com/iptv-org/database | replaced |
| International-Playlist.m3u | 5995 | Sky Cinema Comedy | (missing) | (none) | IPTV-org exact ID: SkyCinemaComedy.it |  | Download/validation failed: HTTP Error 404: Not Found |
| International-Playlist.m3u | 5995 | Sky Cinema Comedy | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 5997 | Sky Cinema Drama | (missing) | (none) | IPTV-org exact ID: SkyCinemaDrama.it |  | Download/validation failed: HTTP Error 404: Not Found |
| International-Playlist.m3u | 5997 | Sky Cinema Drama | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 6411 | TV 21 International | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 6413 | TV 21 International | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 6439 | TVS Sports Bureau | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 6653 | Первый Музыкальный RU BY | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |

## Quality rule

- Exact, clean local assets are searched first; then curated, source-attributed external logo URLs are downloaded and validated.
- If no exact authentic asset is available, leave the logo unresolved for manual verification; never generate substitute artwork.
- Contaminated, mismatched, placeholder, generic, and generated-fallback assets are never assigned to tvg-logo.
- Nvision-branded filenames are prohibited in all maintained playlists.
- Original playlist entries, channel metadata, categories, and stream URLs are preserved.
