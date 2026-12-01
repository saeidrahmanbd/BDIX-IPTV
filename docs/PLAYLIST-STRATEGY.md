# BDIX-IPTV Playlist Strategy

This document is the canonical statement of the purpose and positioning of the two public playlists. Use this distinction consistently in the README, GitHub Wiki, website pages, download listings, channel-discovery rules, automation documentation, and generated reports.

## 1. Master Playlist — IPTV-Playlist.m3u

The Master Playlist is the project's primary all-round collection. Its main focus is:

- Bangladeshi channels
- Indian channels
- Pakistani channels
- Sports channels
- Selected international channels

It also includes complementary categories that broaden the collection:

- Religious channels
- Kids channels
- Documentary and wildlife channels

These complementary categories are part of the Master Playlist, but they are not its primary identity. Do not describe the Master Playlist merely as a Bangladesh-and-India-only list, nor as a generic worldwide playlist.

## 2. International Playlist — International-Playlist.m3u

The International Playlist is the project's expanded worldwide collection. It contains **every channel included in IPTV-Playlist.m3u (the Master Playlist)** and adds further channels from multiple countries around the world. It also includes an **Adult** category that is exclusive to the International Playlist. It is therefore a superset of the Master Playlist, not a separate or mutually exclusive collection. The additional channels are organized by country and governed by the International Playlist's applicable genre/category rules. Adult channels must never be added to or copied into the Master Playlist.

Do not describe it merely as a small companion list of selected foreign movie and music channels, or imply that it omits channels already present in the Master Playlist.

## 3. Practical distinction

| Dimension | IPTV-Playlist.m3u | International-Playlist.m3u |
|---|---|---|
| Official role | Master Playlist | International Playlist |
| Primary identity | Bangladesh, India, Pakistan, sports and selected international channels | All Master Playlist channels, plus additional channels from multiple countries |
| Complementary content | Religious, kids, documentary and wildlife categories | Expanded worldwide country coverage |
| Main use | Primary all-round playlist, without adult channels | Complete expanded collection with broader worldwide coverage and an Adult category |

## 4. Documentation and automation requirements

- Use **Master Playlist** when referring to `IPTV-Playlist.m3u` in user-facing descriptions.
- Use **International Playlist** when referring to `International-Playlist.m3u`.
- Preserve the distinction in README files, Wiki pages, website copy and metadata, downloadable guides, reports, dashboards, and automation summaries.
- The International Playlist must retain the full Master Playlist channel set while adding its own eligible multi-country channels and its exclusive Adult category. Do not treat the two files as independent alternatives with unrelated channel inventories.
- Adult channels belong only in International-Playlist.m3u; they are prohibited from IPTV-Playlist.m3u.
- Discovery source scope does not redefine a playlist's editorial purpose. A workflow may scan only selected feeds while its target playlist retains the broader scope defined here.
- Keep channel eligibility and exclusions governed by the current country- and genre-specific policy. This strategy document defines each playlist's purpose; it does not override those detailed eligibility rules.
- Reports and dashboards must describe the International Playlist as a superset of the Master Playlist. Channel-count comparisons should make clear that its total includes the Master Playlist's channels plus additional international entries.

## 5. Canonical short description

**IPTV-Playlist.m3u (Master Playlist):** Primarily Bangladeshi, Indian, Pakistani, sports and selected international channels, with religious, kids and documentary channels as complementary categories.

**International-Playlist.m3u (International Playlist):** Every channel in the Master Playlist, plus additional channels from multiple countries worldwide and an Adult category exclusive to this playlist.
