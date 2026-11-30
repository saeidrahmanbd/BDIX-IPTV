# IPTV Playlist Logo Repair Results

Run time: **2026-11-30 06:34 UTC**  
Repository-first local logo search completed before external lookup.  
IPTV-org data: loaded  
Historical mapping index: loaded 336 historical name mappings

## Results by playlist

| Playlist | Entries | References changed | Active missing after | Review missing after | Adult missing metadata (untouched) | Adult entries skipped (all) | Generated fallbacks | Known generic/contaminated refs after | Unresolved repair targets |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| IPTV-Playlist.m3u | 1464 | 0 | 2 | 0 | 0 | 0 | 0 | 0 | 2 |
| International-Playlist.m3u | 3379 | 0 | 5 | 14 | 364 | 372 | 0 | 0 | 19 |

## Repair log

| Playlist | Line | Channel | Previous logo | Replacement | Source | Attribution | Result |
|---|---:|---|---|---|---|---|---|
| IPTV-Playlist.m3u | 1648 | Sky Sport LaLiga | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| IPTV-Playlist.m3u | 1652 | Sky Sports GT | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 1121 | DanceTV Algorhythm | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 1159 | Persiana Vibe | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 2305 | Asia Flix TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 2311 | Bigscreen TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 2457 | Sine Plus | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 3297 | Abdulmajeed Abdullah | (missing) | (none) | IPTV-org exact ID: AbdulmajeedAbdullah.sa |  | Download/validation failed: HTTP Error 403: Forbidden |
| International-Playlist.m3u | 3297 | Abdulmajeed Abdullah | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 3487 | Bangla Jago TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 3707 | Cinema | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 3777 | DanceTV EDM Mainstage | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 3779 | DanceTV Minimal Tech | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4171 | Gopal Bhar TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4255 | Id Investigation Discovery | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4641 | NewFlix | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4649 | Nick Jr East | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4755 | Persiana Latino | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 5265 | Trace Gospel Nigeria and East Africa | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 5267 | Trace Gospel Southern Africa | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 5311 | Travel Channel East | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 5343 | TV 21 International | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |

## Quality rule

- Exact, clean local assets are searched first; then curated, source-attributed external logo URLs are downloaded and validated.
- If no exact authentic asset is available, leave the logo unresolved for manual verification; never generate substitute artwork.
- Contaminated, mismatched, placeholder, generic, and generated-fallback assets are never assigned to tvg-logo.
- Nvision-branded filenames are prohibited in all maintained playlists.
- Original playlist entries, channel metadata, categories, and stream URLs are preserved.
