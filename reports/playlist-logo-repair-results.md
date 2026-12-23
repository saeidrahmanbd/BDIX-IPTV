# IPTV Playlist Logo Repair Results

Run time: **2026-12-23 07:41 UTC**  
Repository-first local logo search completed before external lookup.  
IPTV-org data: loaded  
Historical mapping index: loaded 336 historical name mappings

## Results by playlist

| Playlist | Entries | References changed | Active missing after | Review missing after | Adult missing metadata (untouched) | Adult entries skipped (all) | Generated fallbacks | Known generic/contaminated refs after | Unresolved repair targets |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| IPTV-Playlist.m3u | 1547 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| International-Playlist.m3u | 4232 | 0 | 4 | 9 | 374 | 397 | 0 | 0 | 13 |

## Repair log

| Playlist | Line | Channel | Previous logo | Replacement | Source | Attribution | Result |
|---|---:|---|---|---|---|---|---|
| International-Playlist.m3u | 2187 | Sky Cinema Comedy | (missing) | (none) | IPTV-org exact ID: SkyCinemaComedy.it |  | Download/validation failed: HTTP Error 404: Not Found |
| International-Playlist.m3u | 2187 | Sky Cinema Comedy | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 2189 | Sky Cinema Drama | (missing) | (none) | IPTV-org exact ID: SkyCinemaDrama.it |  | Download/validation failed: HTTP Error 404: Not Found |
| International-Playlist.m3u | 2189 | Sky Cinema Drama | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4305 | Armenia Premium | (missing) | (none) | Exact Armenia Premium channel listing |  | Download/validation failed: source response is not a valid supported image |
| International-Playlist.m3u | 4305 | Armenia Premium | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4545 | CCTV-9 | (missing) | (none) | IPTV-org exact ID: CCTV9.cn |  | Download/validation failed: source response is not a valid supported image |
| International-Playlist.m3u | 4545 | CCTV-9 | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4605 | Cinema | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 5185 | Gopal Bhar TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 5703 | NewFlix | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 6447 | TV 21 International | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 6449 | TV 21 International | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 6477 | TVS Sports Bureau | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 6689 | Первый Музыкальный RU BY | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 7481 | Sky Cinema Comedy | (missing) | (none) | IPTV-org exact ID: SkyCinemaComedy.it |  | Download/validation failed: HTTP Error 404: Not Found |
| International-Playlist.m3u | 7481 | Sky Cinema Comedy | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 7483 | Sky Cinema Drama | (missing) | (none) | IPTV-org exact ID: SkyCinemaDrama.it |  | Download/validation failed: HTTP Error 404: Not Found |
| International-Playlist.m3u | 7483 | Sky Cinema Drama | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |

## Quality rule

- Exact, clean local assets are searched first; then curated, source-attributed external logo URLs are downloaded and validated.
- If no exact authentic asset is available, leave the logo unresolved for manual verification; never generate substitute artwork.
- Contaminated, mismatched, placeholder, generic, and generated-fallback assets are never assigned to tvg-logo.
- Nvision-branded filenames are prohibited in all maintained playlists.
- Original playlist entries, channel metadata, categories, and stream URLs are preserved.
