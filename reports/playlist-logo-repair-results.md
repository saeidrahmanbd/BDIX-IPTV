# IPTV Playlist Logo Repair Results

Run time: **2026-12-06 08:35 UTC**  
Repository-first local logo search completed before external lookup.  
IPTV-org data: loaded  
Historical mapping index: loaded 336 historical name mappings

## Results by playlist

| Playlist | Entries | References changed | Active missing after | Review missing after | Adult missing metadata (untouched) | Adult entries skipped (all) | Generated fallbacks | Known generic/contaminated refs after | Unresolved repair targets |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| IPTV-Playlist.m3u | 1824 | 0 | 16 | 0 | 0 | 0 | 0 | 0 | 16 |

## Post-repair PNG normalization

The scoped IPTV-only follow-up converted the four remaining non-PNG references:

| Channel | Previous local asset | Final local asset |
|---|---|---|
| 51 Radio TV | 51-radio-tv-e8d259fe6ea7ecbc097d.webp | 51-radio-tv-e8d259fe6ea7ecbc097d.png |
| MeTV Toons | metv-toons-cc4c8bbba73b8caa0b02.jpg | metv-toons-cc4c8bbba73b8caa0b02.png |
| Nicktoons | nicktoons-ac0a77e3852327846d3f.jpg | nicktoons-ac0a77e3852327846d3f.png |
| Setanta Sport | setanta-sport-ba0b75e241d4dde4da38.jpg | setanta-sport-ba0b75e241d4dde4da38.png |

- All four new PNG files were decoded and validated before playlist references were changed.
- Original WEBP/JPEG files were retained; no source asset was deleted.
- Final IPTV playlist: **0 non-PNG logo references**, **1,808 logo references**, **1,119 unique local logo assets**, and **0 missing referenced files**.
- International-Playlist.m3u remained byte-for-byte unchanged.

## Repair log

| Playlist | Line | Channel | Previous logo | Replacement | Source | Attribution | Result |
|---|---:|---|---|---|---|---|---|
| IPTV-Playlist.m3u | 1446 | Dove Channel | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| IPTV-Playlist.m3u | 1538 | Latin Zone TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| IPTV-Playlist.m3u | 1676 | RADIO CLUB DJ TV | (missing) | (none) | IPTV-org exact ID: RADIOCLUBDJTV.pl |  | Download/validation failed: source response is not a valid supported image |
| IPTV-Playlist.m3u | 1676 | RADIO CLUB DJ TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| IPTV-Playlist.m3u | 1814 | Vintage Radio Tv | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| IPTV-Playlist.m3u | 1896 | History Hunters | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| IPTV-Playlist.m3u | 1954 | True History | (missing) | (none) | IPTV-org exact ID: TrueHistory.us |  | Download/validation failed: HTTP Error 403: Forbidden |
| IPTV-Playlist.m3u | 1954 | True History | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| IPTV-Playlist.m3u | 1958 | Untold Stories of the E.R. | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| IPTV-Playlist.m3u | 1980 | Xplore | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| IPTV-Playlist.m3u | 1992 | Barbie and Friends | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| IPTV-Playlist.m3u | 1994 | BBC CBeebies (Poland) | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| IPTV-Playlist.m3u | 2004 | Discovery Kids Brazil | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| IPTV-Playlist.m3u | 2042 | LooLoo Kids TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| IPTV-Playlist.m3u | 2044 | Mattel Jr. | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| IPTV-Playlist.m3u | 2066 | Nick Jr. CEE | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| IPTV-Playlist.m3u | 2070 | Nicktoons CEE | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |
| IPTV-Playlist.m3u | 2134 | Al-Ataba Al-Alawiya Quran TV | (missing) | (none) | none |  | No exact authentic logo source; logo left missing for manual review |

## Quality rule

- Exact, clean local assets are searched first; then curated, source-attributed external logo URLs are downloaded and validated.
- If no exact authentic asset is available, leave the logo unresolved for manual verification; never generate substitute artwork.
- Contaminated, mismatched, placeholder, generic, and generated-fallback assets are never assigned to tvg-logo.
- Nvision-branded filenames are prohibited in all maintained playlists.
- Original playlist entries, channel metadata, categories, and stream URLs are preserved.
