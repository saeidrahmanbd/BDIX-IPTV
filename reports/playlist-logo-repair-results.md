# IPTV Playlist Logo Repair Results

Run time: **2026-12-07 05:40 UTC**  
Repository-first local logo search completed before external lookup.  
IPTV-org data: loaded  
Historical mapping index: loaded 336 historical name mappings

## Results by playlist

| Playlist | Entries | References changed | Active missing after | Review missing after | Adult missing metadata (untouched) | Adult entries skipped (all) | Generated fallbacks | Known generic/contaminated refs after | Unresolved repair targets |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| IPTV-Playlist.m3u | 1623 | 3 | 1 | 0 | 0 | 0 | 0 | 0 | 1 |
| International-Playlist.m3u | 4133 | 3 | 8 | 9 | 374 | 397 | 0 | 0 | 17 |

## Repair log

| Playlist | Line | Channel | Previous logo | Replacement | Source | Attribution | Result |
|---|---:|---|---|---|---|---|---|
| IPTV-Playlist.m3u | 1671 | Heritage+ | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| IPTV-Playlist.m3u | 1751 | Xplore | (missing) | xplore-b53d74b3c122cf03662f.png | [Samsung TV Plus India catalogue entry INBA4900023QJ; exact channel identity and Samsung CDN logo URL matched](https://i.mjh.nz/SamsungTVPlus/in.m3u8) | Artwork served from Samsung's official CDN; source attribution only, no separate reuse licence asserted. | replaced |
| IPTV-Playlist.m3u | 1807 | Mattel Jr. | (missing) | mattel-jr-fbdeef4fd77c18e5f64e.png | [Samsung TV Plus channel asset US4500002UB, corroborated by Samsung's official Mattel channel launch announcement](https://news.samsung.com/us/samsung-mattel-brings-barbie-hot-wheels-action-mattel-jr-samsung-tv-plus/) | Artwork served from Samsung's official CDN; source attribution only, no separate reuse licence asserted. | replaced |
| IPTV-Playlist.m3u | 1889 | Al-Ataba Al-Alawiya Quran TV | (missing) | al-ataba-al-alawiya-quran-tv-aed574e01676be422f78.webp | [Official Alawi Shrine live page links its Al-Ataba Al-Alawiya Satellite Channel; the adjacent tv_logo.webp is the channel-section mark](https://www.imamali.net/?page=live) | Artwork hosted by the official shrine website; source attribution only, no separate reuse licence asserted. | replaced |
| International-Playlist.m3u | 1051 | Bangla Jago TV | (missing) | (none) | Official Bangla Jago TV website masthead logo |  | Download/validation failed: <urlopen error [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: unable to get local issuer certificate (_ssl.c:1011)> |
| International-Playlist.m3u | 1051 | Bangla Jago TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 1901 | Asia Flix TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 1907 | Bigscreen TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 2031 | Sine Plus | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 2191 | Barbie and Friends | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 2239 | Discovery Kids Brazil | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 2309 | Mattel Jr | (missing) | mattel-jr-fbdeef4fd77c18e5f64e.png | Reused repaired exact-name logo |  | replaced |
| International-Playlist.m3u | 2709 | Al-Ataba Al-Alawiya Quran TV | (missing) | al-ataba-al-alawiya-quran-tv-aed574e01676be422f78.webp | Reused repaired exact-name logo |  | replaced |
| International-Playlist.m3u | 3279 | Sky Sports GT | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 3571 | Four in a Bed | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4517 | Cinema | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4697 | Dove Channel | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 4993 | Gopal Bhar TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 5031 | Heritage+ | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 5427 | NewFlix | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 6097 | True History | (missing) | (none) | IPTV-org exact unique channel name: TrueHistory.us |  | Download/validation failed: HTTP Error 403: Forbidden |
| International-Playlist.m3u | 6097 | True History | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 6113 | TV 21 International | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 6115 | TV 21 International | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| International-Playlist.m3u | 6265 | Xplore | (missing) | xplore-b53d74b3c122cf03662f.png | Reused repaired exact-name logo |  | replaced |
| International-Playlist.m3u | 6335 | Первый Музыкальный RU BY | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |

## Quality rule

- Exact, clean local assets are searched first; then curated, source-attributed external logo URLs are downloaded and validated.
- If no exact authentic asset is available, leave the logo unresolved for manual verification; never generate substitute artwork.
- Contaminated, mismatched, placeholder, generic, and generated-fallback assets are never assigned to tvg-logo.
- Nvision-branded filenames are prohibited in all maintained playlists.
- Original playlist entries, channel metadata, categories, and stream URLs are preserved.
