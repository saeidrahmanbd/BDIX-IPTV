# BDIX-IPTV Playlist Strategy

This document is the canonical statement of the purpose and positioning of the two public playlists. Use this distinction consistently in the README, GitHub Wiki, website pages, download listings, channel-discovery rules, automation documentation, and generated reports.

## 1. Master Playlist — IPTV-Playlist.m3u

The Master Playlist is the project's primary all-round collection. Its main focus is:

- Bangladeshi channels
- Indian channels
- Sports channels
- Selected international channels

It also contains complementary categories that broaden the collection:

- Pakistani channels
- Religious channels
- Kids channels
- Documentary and wildlife channels

These complementary categories are part of the Master Playlist, but they are not its primary identity. Do not describe the Master Playlist merely as a Bangladesh-and-India-only list, nor as a generic worldwide playlist.

## 2. International Playlist — International-Playlist.m3u

The International Playlist is primarily a worldwide collection. It brings together channels from various countries around the world, organized by country and applicable genre/category rules.

Do not describe it merely as a small companion list of selected foreign movie and music channels, or as a Bangladesh-and-India-focused alternative. Bangladesh and India may appear where the current playlist rules permit, but they do not define this playlist's primary purpose.

## 3. Practical distinction

| Dimension | IPTV-Playlist.m3u | International-Playlist.m3u |
|---|---|---|
| Official role | Master Playlist | International Playlist |
| Primary identity | Bangladesh, India, sports and selected international channels | Worldwide channels from various countries |
| Complementary content | Pakistani, religious, kids, documentary and wildlife categories | Country-based international selection |
| Main use | Primary all-round playlist, with strong Bangladesh/India and sports focus | Broader international/worldwide viewing |

## 4. Documentation and automation requirements

- Use **Master Playlist** when referring to `IPTV-Playlist.m3u` in user-facing descriptions.
- Use **International Playlist** when referring to `International-Playlist.m3u`.
- Preserve the distinction in README files, Wiki pages, website copy and metadata, downloadable guides, reports, dashboards, and automation summaries.
- Discovery source scope does not redefine a playlist's editorial purpose. A workflow may scan only selected feeds while its target playlist retains the broader scope defined here.
- Keep channel eligibility and exclusions governed by the current country- and genre-specific policy. This strategy document defines each playlist's purpose; it does not override those detailed eligibility rules.
- When a report compares the two playlists, describe them according to their official roles rather than assuming they are parallel collections with identical scope.

## 5. Canonical short description

**IPTV-Playlist.m3u (Master Playlist):** Primarily Bangladesh, India, sports and selected international channels, with Pakistani, religious, kids and documentary channels as complementary categories.

**International-Playlist.m3u (International Playlist):** A worldwide channel collection featuring channels from various countries around the world.
