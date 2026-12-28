# IPTV Playlist Logo Repair Results

Run time: **2026-12-28 23:52 UTC**  
Repository-first local logo search completed before external lookup.  
IPTV-org data: loaded  
Historical mapping index: loaded 336 historical name mappings

## Results by playlist

| Playlist | Entries | References changed | Active missing after | Review missing after | Adult missing metadata (untouched) | Adult entries skipped (all) | Generated fallbacks | Known generic/contaminated refs after | Unresolved repair targets |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| IPTV-Playlist.m3u | 1574 | 12 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| International-Playlist.m3u | 4231 | 0 | 0 | 8 | 374 | 397 | 0 | 0 | 8 |

## Repair log

| Playlist | Line | Channel | Previous logo | Replacement | Source | Attribution | Result |
|---|---:|---|---|---|---|---|---|
| IPTV-Playlist.m3u | 2778 | Rupashi Bangla TV (720p) | (missing) | rupashi-bangla-tv.png | [Exact clean asset found in repository /logos (including /unused)](https://github.com/saeidrahmanbd/BDIX-IPTV/tree/main/logos) |  | replaced |
| IPTV-Playlist.m3u | 2780 | Abzy Dhakad (480p) | (missing) | abzy-dhakad-7dca30448c8821ab3ced.png | [Exact clean asset found in repository /logos (including /unused)](https://github.com/saeidrahmanbd/BDIX-IPTV/tree/main/logos) |  | replaced |
| IPTV-Playlist.m3u | 2782 | APN | (missing) | apn.png | [Exact clean asset found in repository /logos (including /unused)](https://github.com/saeidrahmanbd/BDIX-IPTV/tree/main/logos) |  | replaced |
| IPTV-Playlist.m3u | 2786 | Cine Jomjomat (1080p) | (missing) | cine-jomjomat.png | [Exact clean asset found in repository /logos (including /unused)](https://github.com/saeidrahmanbd/BDIX-IPTV/tree/main/logos) |  | replaced |
| IPTV-Playlist.m3u | 2788 | Filamchi Bhojpuri (1080p) | (missing) | filamchi-bhojpuri.png | [Exact clean asset found in repository /logos (including /unused)](https://github.com/saeidrahmanbd/BDIX-IPTV/tree/main/logos) |  | replaced |
| IPTV-Playlist.m3u | 2790 | Mango Mobile TV (1080p) | (missing) | mango-mobile-tv.png | [Exact clean asset found in repository /logos (including /unused)](https://github.com/saeidrahmanbd/BDIX-IPTV/tree/main/logos) |  | replaced |
| IPTV-Playlist.m3u | 2792 | Nijam TV KB | (missing) | nijam-tv-kb-dd26fe60e9ecb4ac23f8.png | [Exact clean asset found in repository /logos (including /unused)](https://github.com/saeidrahmanbd/BDIX-IPTV/tree/main/logos) |  | replaced |
| IPTV-Playlist.m3u | 2794 | Periyar Vision (1080p) | (missing) | periyar-vision-a12b57416fc2319332e8.png | [Exact clean asset found in repository /logos (including /unused)](https://github.com/saeidrahmanbd/BDIX-IPTV/tree/main/logos) |  | replaced |
| IPTV-Playlist.m3u | 2796 | Powran Media (720p) [Not 24/7] | (missing) | powran-media-d326e8b214151a457ce1.png | [Exact clean asset found in repository /logos (including /unused)](https://github.com/saeidrahmanbd/BDIX-IPTV/tree/main/logos) |  | replaced |
| IPTV-Playlist.m3u | 2798 | SRK TV | (missing) | srk-tv-f30ff7145477e90b31d8.png | [Exact clean asset found in repository /logos (including /unused)](https://github.com/saeidrahmanbd/BDIX-IPTV/tree/main/logos) |  | replaced |
| IPTV-Playlist.m3u | 2800 | Zee Biskope (576p) | (missing) | zee-biskope.png | [Exact clean asset found in repository /logos (including /unused)](https://github.com/saeidrahmanbd/BDIX-IPTV/tree/main/logos) |  | replaced |
| IPTV-Playlist.m3u | 2803 | Zee Tamil HD (720p) | (missing) | zee-tamil.png | [Exact clean asset found in repository /logos (including /unused)](https://github.com/saeidrahmanbd/BDIX-IPTV/tree/main/logos) |  | replaced |
| International-Playlist.m3u | 5789 | Armenia Premium | (missing) | (none) | Exact Armenia Premium channel listing |  | Download/validation failed: source response is not a valid supported image |
| International-Playlist.m3u | 5789 | Armenia Premium | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 5945 | CCTV-9 | (missing) | (none) | IPTV-org exact ID: CCTV9.cn |  | Download/validation failed: source response is not a valid supported image |
| International-Playlist.m3u | 5945 | CCTV-9 | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 5991 | Cinema | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 6375 | Gopal Bhar TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 6767 | NewFlix | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 7253 | TV 21 International | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 7255 | TV 21 International | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 7281 | TVS Sports Bureau | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |

## Quality rule

- Exact, clean local assets are searched first; then curated, source-attributed external logo URLs are downloaded and validated.
- If no exact authentic asset is available, leave the logo unresolved for manual verification; never generate substitute artwork.
- Contaminated, mismatched, placeholder, generic, and generated-fallback assets are never assigned to tvg-logo.
- Nvision-branded filenames are prohibited in all maintained playlists.
- Original playlist entries, channel metadata, categories, and stream URLs are preserved.
