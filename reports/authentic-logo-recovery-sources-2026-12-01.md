# Authentic Logo Recovery — Source Evidence and Run Status

Date: 2026-12-01  
Playlist: `IPTV-Playlist.m3u`

## Verified localization already completed

The first logo-localization run after the December 1 playlist audit completed successfully.

- **Sananda TV:** recovered an exact clean local asset from the repository's existing `logos/` / `unused/` collection.
- **Racing Victoria:** recovered from the official broadcaster's `Who We Are` page and localized as a repository PNG.
- Missing logo references fell from 21 to **19**: 18 active rows and one Review row.
- No generic fallback artwork was generated or assigned.
- One referenced WEBP asset elsewhere in the maintained playlists was converted to PNG.
- No stream URL was changed.

The run report is [playlist-logo-repair-results.md](https://github.com/saeidrahmanbd/BDIX-IPTV/blob/main/reports/playlist-logo-repair-results.md).

## New exact assets added to the source catalogue

| Channel | Asset source | Match evidence |
|---|---|---|
| Bang Bang TV | [YuppTV CDN PNG](https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/dxqsmq.png) | Exact YuppTV Bang Bang TV ENG feed and official channel page |
| Best Action TV | [YuppTV CDN PNG](https://d229kpbsb5jevy.cloudfront.net/yuppfast/content/common/channel/logos/qxnpms.png) | Exact Best Action TV feed matched to the YuppTV channel artwork |
| Pickle TV | [Unreel provider logo](https://media.unreel.me/prod/freelivesports/logo/63fba2fd-ea9b-485f-bc45-44b1eef221a5) | Same Wurl Pickle TV stream URL and logo URL appear together in a public M3U record |

These are now recorded as direct, source-attributed logo hints. The logo-localization workflow must download, validate, localize and publish each asset before it is counted as recovered.

## Additional official-page discovery hints

- RiC today — [YFE channel page](https://www.yfe.tv/ric-today). YFE confirms the current channel branding; the page is supplied to the localizer for an exact logo image.
- RS Sports 2 — [RS News channel-history page](https://www.rsnewswebtv.com.br/pagina/historia-dos-canais-da-rs-news). The official publisher confirms the channel identity and stream history; the localizer will accept only a matching channel-logo image if present.

## Mismatch prevention

- Do **not** use YuppTV's Escape TV logo for the playlist's Escape TV entry: the active stream is a separate SportsTribal EMEA feed.
- Do not substitute a generic Sky logo for Sky Sport LaLiga or Sky Sports GT.
- Do not use a Canadian Vision Punjab logo for the playlist's Vision Punjab feed without exact stream/broadcaster identity confirmation.
- Do not substitute the generic Alquran logo for Al-Ataba Al-Alawiya Quran TV until the exact shrine/channel identity is confirmed.
- No logo is generated from text, guessed from a channel name, or copied from a merely similar channel.

## Remaining manual/logo research targets

The current 19 unresolved references include Comedy Tadka, Vision Punjab, Cinevault Murder and Mayhem, EN / FX2, Four in a Bed, Genie K-Drama and Genie K-Movie, First Music Channel RU BY, RiC today, Al-Ataba Al-Alawiya Quran TV, Salam Bangla, MVMT Culture, Pickle TV, RS Sports 2, Sky Sport LaLiga, Sky Sports GT, SportOutdoor tv, Tennis TV Classics, and Sananda TV News.

The Genie K-Drama and Genie K-Movie source downloads previously failed because the runner could not resolve the Samsung CDN hostname. That is a network-resolution failure, not evidence that the artwork is invalid; retry on a later run.

## Current status

- 2 logo references recovered in the completed run.
- 3 additional direct logo assets are now curated for the next localization run.
- 2 official page hints added for targeted logo extraction.
- All unresolved entries remain without fabricated or unrelated artwork.
