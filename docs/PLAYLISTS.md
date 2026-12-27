# Multi-Country IPTV Playlists (M3U) — BDIX-IPTV

BDIX-IPTV maintains two deliberately distinct M3U collections. **IPTV-Playlist.m3u is the Master Playlist**, focused primarily on Bangladesh, India, Pakistan, sports and selected international channels; religious, kids and documentary channels are complementary categories. **International-Playlist.m3u is the expanded International Playlist**. It contains every channel in the Master Playlist plus additional channels from multiple countries worldwide. It is a superset of the Master Playlist, not a separate collection that omits the core channels.

The playlist files can be added to an M3U-compatible player such as VLC, Kodi, TiviMate, XCIPTV or IPTV Smarters. This repository publishes playlist references and metadata; it does not host television channels or video.

## Permanent IPTV-Playlist.m3u group order

The Master Playlist uses this exact owner-defined permanent order: Bangladesh → Indian Bangla → Indian Movies → Indian Music → Indian Entertainment → Pakistani → Sports → International → Documentaries → Kids → Religious → Backup → New Channels → New Backups → Review. Every maintenance, discovery, validation and publication workflow must preserve the order and exact group titles. The International playlist has its own independent order.

## Download the playlists

### Multi-Country Main Playlist — IPTV-Playlist.m3u

**[Open the main multi-country IPTV playlist](https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/IPTV-Playlist.m3u)**

Direct URL:

~~~text
https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/IPTV-Playlist.m3u
~~~

This is the project's **Master Playlist** and primary collection. Its main focus is Bangladesh, India, Pakistan, sports and selected international channels. Religious, kids and Documentaries channels are complementary categories. It is organized into country and genre groups, with channel eligibility governed by the established country- and genre-specific rules.

### International — International-Playlist.m3u

**[Open the International IPTV playlist](https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/International-Playlist.m3u)**

Direct URL:

~~~text
https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/International-Playlist.m3u
~~~

The **International Playlist** contains the complete Master Playlist channel set, plus additional eligible channels from various countries worldwide. It also includes an **Adult** category that is exclusive to this playlist. Its defining purpose is to provide the full core collection together with broader multi-country coverage and the additional Adult category. Country and genre eligibility rules govern the additional channels.

## Channel eligibility

| Origin / collection | IPTV-Playlist.m3u | International-Playlist.m3u |
|---|---|---|
| Bangladesh | Included; all genres are eligible. | All Master Playlist channels are retained, plus additional eligible channels under the International rules. |
| India | Included; News, Kids, Education, Knowledge, Business/Finance and all Religious channels are excluded. Sports remain eligible. | All Master Playlist channels are retained; additional channels follow the International playlist’s own rules. |
| Pakistan | Supported in the Pakistani group. News, religious, educational, business/finance, farming, kids and sports channels are excluded. The Indian kids and sports exception does not apply. | All Master Playlist channels are retained, plus additional eligible channels under the International rules. |
| Other countries | Eligible channels can appear in International or qualified country groups, subject to the established genre rules. | Additional eligible multi-country channels are included under the International playlist’s rules. |

**Adult content is exclusive to International-Playlist.m3u.** Adult channels must never be added to IPTV-Playlist.m3u or copied from the International Playlist into the Master Playlist. Clearly identified Adult channels stranded in Backup within the International Playlist are restored to its Adult group during reorganization.

The main playlist has three distinct non-numbered queues:

- **Review** is reserved for unresolved or questionable entries that the owner wants to check manually.
- **New Channels** is populated automatically by the scheduled Bangladesh/India discovery workflow when it finds a first validated stream for a new channel identity.
- **New Backups** is populated automatically by that workflow when it finds another validated stream for an existing or newly discovered channel identity.

The Bangladesh/India discovery workflow runs daily at **05:08 Asia/Dhaka** and can be started manually. Discovery automatically adds candidates to New Channels/New Backups, but it does not approve or promote them into curated groups. Manual review is required before promotion. All three queues are excluded from Xtream and have no channel numbers. Every country except Bangladesh and India, including Pakistan, needs five unique primary channel identities before it receives a dedicated country group; eligible channels below the threshold remain in International. Backup alternates do not count, while an eligible orphan Backup row without a matching primary is promoted before threshold calculation.

## Add an M3U playlist to your player

1. Copy the M3U URL for the collection you want.
2. Open an M3U-compatible player such as VLC, Kodi, TiviMate, XCIPTV or IPTV Smarters.
3. Choose **Add playlist by URL** (the exact menu name varies by player).
4. Paste the URL, save and refresh the channel list.

## XMLTV EPG programme guide

The repository's XMLTV EPG endpoint is:

**[Open the BDIX-IPTV XMLTV guide](https://raw.githubusercontent.com/saeidrahmanbd/BDIX-IPTV/main/epg/epg.xml)**

The guide is refreshed and published after its generation, freshness and quality checks pass. Schedule coverage varies by channel and source availability.

## Discovery scope

The main playlist is multi-country, but individual discovery workflows can have narrower source-feed scopes. For example, the IPTV new-channel discovery workflow may scan selected Bangladesh and India feeds; this does not define or limit the country coverage of the curated main playlist. The International discovery workflow handles eligible movie/music candidates from other countries.

## About BDIX and stream availability

BDIX-IPTV is focused on Bangladesh and BDIX-related IPTV use cases, but the project does not claim that every listed stream is routed inside every ISP's BDIX network. Access, quality and availability depend on the individual provider, region, network route and player.

The repository does not host TV channels or video content. Users are responsible for complying with applicable laws, broadcaster rights, provider terms and local regulations.

## Project links

- [Main README and repository overview](../README.md)
- [International and IPTV playlist files](../README.md#playlists)
- [EPG documentation](../epg/README.md)
- [Download Center](DOWNLOADS.md)
- [GitHub repository](https://github.com/saeidrahmanbd/BDIX-IPTV)
- [Report an issue](https://github.com/saeidrahmanbd/BDIX-IPTV/issues)


## New-channel discovery eligibility — owner clarification, 1 December 2026

These rules apply to newly discovered candidates. Their destination differs by playlist; they do not authorize broad deletion or reclassification of existing curated entries.

- **IPTV-Playlist.m3u:** Bangladesh live TV channels of any genre are eligible. Indian and Pakistani candidates are eligible only when dedicated to Music, Movies or Entertainment. Reject Indian/Pakistani News, Sports, Kids, Religious, Education/Knowledge, Business/Finance, Farming/Agriculture, Documentary/Wildlife, lifestyle and other genres. Require verified country and positive genre evidence.
- **International-Playlist.m3u:** dedicated Movies and Music channels from any verified country are eligible; existing Adult entries remain preserved in the permanent Adult group; new Adult discovery is prohibited. Reject Entertainment, News, Sports, Kids, Religious, Education/Knowledge, Business/Finance, Farming/Agriculture, Documentary/Wildlife and all other unapproved genres. Fashion channels are always permitted in International, including new discoveries. Require verified country and positive identity/genre evidence.
- **IPTV-Playlist.m3u:** keep first-time channel identities in `New Channels` and verified alternate streams in `New Backups` for the owner’s manual review. Neither queue is auto-promoted.
- **International-Playlist.m3u:** do not create discovery queues. Add first-time eligible identities directly to their permanent country/category groups and represented-identity alternates directly to `Backup`. Unknown, conflicting or ineligible candidates remain in `Review`.
- These discovery policies are independent of each playlist's permanent group-order contract. Preserve all existing playlist rows and their order during discovery.


## Owner clarification — separate discovery destinations (2 December 2026)

The queue policy is playlist-specific. The Master Playlist retains `New Channels` and `New Backups` for manual owner review. The automation-controlled International Playlist uses permanent country/category groups for new primary channels and `Backup` for verified alternates; it must not create either discovery queue. The two playlist registries and discovery policies must never be interchanged.
