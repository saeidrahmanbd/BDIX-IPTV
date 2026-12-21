# IPTV Playlist Logo Repair Results

Run time: **2026-12-21 23:52 UTC**  
Repository-first local logo search completed before external lookup.  
IPTV-org data: loaded  
Historical mapping index: loaded 336 historical name mappings

## Results by playlist

| Playlist | Entries | References changed | Active missing after | Review missing after | Adult missing metadata (untouched) | Adult entries skipped (all) | Generated fallbacks | Known generic/contaminated refs after | Unresolved repair targets |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| IPTV-Playlist.m3u | 1590 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| International-Playlist.m3u | 4185 | 0 | 7 | 11 | 374 | 397 | 0 | 0 | 18 |

## Repair log

| Playlist | Line | Channel | Previous logo | Replacement | Source | Attribution | Result |
|---|---:|---|---|---|---|---|---|
| International-Playlist.m3u | 1911 | Asia Flix TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 1915 | Bigscreen TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 2039 | Sine Plus | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 2139 | 7 RadioVisione | (missing) | (none) | IPTV-org exact ID: 7RadioVisione.it |  | Download/validation failed: HTTP Error 522: <none> |
| International-Playlist.m3u | 2139 | 7 RadioVisione | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 2185 | Sky Cinema Comedy | (missing) | (none) | IPTV-org exact ID: SkyCinemaComedy.it |  | Download/validation failed: HTTP Error 404: Not Found |
| International-Playlist.m3u | 2185 | Sky Cinema Comedy | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 2187 | Sky Cinema Drama | (missing) | (none) | IPTV-org exact ID: SkyCinemaDrama.it |  | Download/validation failed: HTTP Error 404: Not Found |
| International-Playlist.m3u | 2187 | Sky Cinema Drama | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 3207 | Sky Sports GT | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4145 | Abdulmajeed Abdullah | (missing) | (none) | IPTV-org exact ID: AbdulmajeedAbdullah.sa |  | Download/validation failed: HTTP Error 403: Forbidden |
| International-Playlist.m3u | 4145 | Abdulmajeed Abdullah | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4267 | Armenia Premium | (missing) | (none) | Exact Armenia Premium channel listing |  | Download/validation failed: source response is not a valid supported image |
| International-Playlist.m3u | 4267 | Armenia Premium | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4513 | CCTV-9 | (missing) | (none) | IPTV-org exact ID: CCTV9.cn |  | Download/validation failed: source response is not a valid supported image |
| International-Playlist.m3u | 4513 | CCTV-9 | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4575 | Cinema | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 5165 | Gopal Bhar TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 5541 | Mohammed Abdo | (missing) | (none) | IPTV-org exact ID: MohammedAbdo.sa |  | Download/validation failed: HTTP Error 403: Forbidden |
| International-Playlist.m3u | 5541 | Mohammed Abdo | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 5679 | NewFlix | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 6415 | TV 21 International | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 6417 | TV 21 International | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 6443 | TVS Sports Bureau | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 6653 | Первый Музыкальный RU BY | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |

## Quality rule

- Exact, clean local assets are searched first; then curated, source-attributed external logo URLs are downloaded and validated.
- If no exact authentic asset is available, leave the logo unresolved for manual verification; never generate substitute artwork.
- Contaminated, mismatched, placeholder, generic, and generated-fallback assets are never assigned to tvg-logo.
- Nvision-branded filenames are prohibited in all maintained playlists.
- Original playlist entries, channel metadata, categories, and stream URLs are preserved.
