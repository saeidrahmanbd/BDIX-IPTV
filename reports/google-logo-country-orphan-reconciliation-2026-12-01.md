# Google Research: Logo, Country/Language and Backup Reconciliation

Date: 2026-12-01  
Playlist: `IPTV-Playlist.m3u`

## Scope and safety

The owner confirmed that every current stream plays. This pass therefore treats every existing URL as playback-confirmed and preserves every URL occurrence. No stream endpoint was tested or rewritten by this pass.

The changes are limited to exact identity/metadata repairs, seven owner-approved Backup-to-primary migrations, and source hints for the existing authentic-logo localizer. No unverified artwork or speculative country/language values are introduced.

## Owner follow-up corrections (2026-12-01)

This section supersedes the earlier orphan conclusions below for Channel 16, Kronehit and Dhoom Music.

- **Channel 16:** The active Israeli feed at ch16israel-cdn.encoders.immergo.tv is the Israeli Channel 16 launched in 2026, not the discontinued Bangladesh service. Its primary row is now identified as Channel16.il, moved to International, and corrected to country IL / language heb. The old Jagobd Bangladesh feeds remain in Review and are not conflated with the active Israeli channel. Evidence: [official Channel 16 website](https://www.ch16.co.il/), [official terms identifying the operating company](https://www.ch16.co.il/page/terms-and-conditions), and [stream identity trace](https://invisiblenetwork.ai/live/Channel16.il?play=1).
- **Kronehit:** The radio service is not a television channel and is absent from both current published playlists. No replacement or radio stream is retained. The Austrian regulator distinguishes KRONEHIT radio from a separate KRONEHIT TV internet service; neither is currently present in these playlists. Evidence: [RTR broadcaster register](https://www.rtr.at/migration/veranstalter/17e7e8aba7df4ab48b4a11ee6c1260e7) and [official imprint](https://www.kronehit.at/info/impressum/?channelId=5).
- **Groovy TV:** The generic GROOVE row is the Greek Groovy TV service: its exact stream URL is independently listed as GroovyTV.gr@SD in Greek-language channel directories. It is now named Groovy TV with ID GroovyTV.gr@SD and metadata GR / ell. The old generic logo reference was removed pending an exact, permitted asset. Evidence: [GreekTV status list](https://greektv.page/status/), [Greek-language channel catalogue](https://www.iptv-free.com/language/greek), [stream-matched listing](https://tocsindata.com/watch?channel_id=3438).
- **Sharjah Radio Quran:** The former generic “Quran Radio TV SMC” row uses the exact Kwikmotion stream listed by IPTV-org as SharjahRadioQuran.ae. It is now named Sharjah Radio Quran with country AE and language ara. The official Sharjah Media Council lists Quran Radio of Sharjah under the Sharjah Broadcasting Authority. Evidence: [IPTV-org exact channel record](https://iptv-org.github.io/channels/ae/SharjahRadioQuran), [official Sharjah Media Council](https://smc.ae/en/), [matching stream listing](https://publiciptv.com/channels/sharjahradioquranae).
- **Highway Thru Hell:** The exact dedicated FAST channel is based on the Canadian Great Pacific Media production, so its channel-origin country is set to CA. Its UK/Australia rollout and global availability are distribution territories, not origin. Evidence: [Banijay Rights launch announcement](https://www.banijay.com/blog/2024/03/12/great-pacific-medias-highway-thru-hell-expands-international-distribution-with-dedicated-fast-channel-from-banijay-rights/).

- **Tennis TV Classics:** The exact FAST channel is operated by ATP Media. ATP Media's official site places its headquarters in Wimbledon, London; under the repository's channel-origin convention, country GB is applied. The feed is globally distributed, so its audio language remains undetermined rather than guessed. Evidence: [ATP Media company profile](https://www.atpmedia.tv/about-us/), [official Tennis TV Classics launch announcement](https://www.trillertv.com/article/atp-media-tennistv-classics-channel/).

- **Dhoom Music:** Dhoom Music Bangla is treated as the same channel identity as Dhoom Music. The canonical display name and tvg-id DhoomMusic.in@SD are used. The current playlist has one primary entry and four distinct Backup URLs; all four backups are retained because the owner confirmed that all streams work. No URL is changed or discarded.

The active Channel 16 row is alphabetically placed in the International block. Its previous logo reference was removed because it was not verified as the Israeli broadcaster's artwork; no substitute logo is fabricated. A verified, permission-compatible logo source is still required.

## 1. Eligible orphan Backup promotions

Seven distinct, exact-identity Backup rows were promoted. The chosen URL is explicitly allowlisted by both `restore_protected_review.py` and `protect_main_playlist.py`; alternate working feeds remain in Backup.

| Channel | Target group | Country | Language | Exact promoted source |
|---|---|---:|---|---|
| B4U Kadak | Indian Entertainment | IN | hin | Amagi playout |
| Islamic TV | Bangladesh | BD | ben | GPCDN |
| Manoranjan TV | Indian Entertainment | IN | hin | FTA/eKTV |
| Only Music | Indian Music | IN | hin | UnlimitedCDN |
| Rajdhani TV | Bangladesh | BD | ben | GPCDN |
| SA TV | Bangladesh | BD | ben | GPCDN |
| Star Sports Select 1 | Sports | IN | eng | FTPBD Live |

Identity evidence:
- B4U Kadak: India/Hindi/movie channel, B4U network; [IPTV-org record](https://iptv-org.github.io/channels/in/B4UKadak), [IPTVs HUB feed record](https://iptvshub.net/channels/stations/in/b4ukadak/).
- Manoranjan TV: the broadcaster's own site identifies its Hindi movie/entertainment service; [official channel page](https://www.manoranjantv.com/index.html), [IPTV-org record](https://iptv-org.github.io/channels/in/ManoranjanTV), [TRAI FTA channel list](https://cms.trai.gov.in/sites/default/files/2024-12/FTA_channel_03122024.pdf).
- Only Music: [FYI Media Group](https://www.fyimediagroup.com/) identifies Only Music as its music television channel.
- Islamic TV: [official Islamic TV Bangladesh channel](https://www.youtube.com/@Islamictelevision.bangladesh).
- Rajdhani TV: [official site](https://rajdhani.tv/) and [channel identity record](https://publiciptv.com/channels/rajdhanitvbd).
- SA TV: [official broadcaster profile](https://www.satv.tv/about-satv/).
- Star Sports Select 1: [JioStar official logo catalogue](https://www.jiostar.com/mediatoolkit/all-logos/) and [Indian government broadcaster listing](https://new.broadcastseva.gov.in/digigov-portal-web-app/webHP?actionVal=userInformationSystem&requestType=ApplicationRH&screenId=2).

The seven original channel numbers were already vacant in the primary numbering map, so the existing values were reused without renumbering other channels.

### Existing backup identities reconciled

- The alternate Bangla TV row with the provider-specific ID `bangla_tv_hd` now uses the existing primary identity `BanglaTV.bd` and primary number 7.
- The alternate HUM Sitaray row now uses the existing primary identity `HUMSitaray.pk` and primary number 398.
- The Star Sports Select 2 primary row had the mismatched ID `starsportsselect1.in` despite the displayed channel being Select 2. It now uses `StarSportsSelect2.in@SD`; its matching Backup row carries primary number 1245.

No stream was removed. The Review versions remain in Review; this pass does not promote Review entries.

### Orphans deliberately retained

Four Backup rows remain across three identities:

1. **Channel 16** — not promoted. Bangladesh's Ministry of Information ordered the former broadcaster off-air in December 2014. A working stream alone does not prove that this old channel identity has been reactivated. Sources: [bdnews24](https://bdnews24.com/bangladesh/govt-orders-channel-16-off-the-air-in-bangladesh), [Prothom Alo](https://en.prothomalo.com/bangladesh/Govt-orders-closure-of-Channel-16).
2. **Kronehit** — not promoted into a TV group because the official imprint identifies it as a radio broadcaster: [Kronehit Impressum](https://www.kronehit.at/info/impressum/?channelId=5).
3. **Dhoom Music Bangla** — retained because the custom ID and alternate label overlap with the existing Dhoom Music primary brand, but the available source evidence does not establish whether this is a separate edition or a duplicate feed. Its two working URLs remain protected in Backup.

## 2. Country and language reconciliation

Four exact language identities were added to the persistent metadata backfill rules:

| Channel / ID | Country | Language | Evidence |
|---|---:|---|---|
| 1Mus / `1Mus` | BY | rus | [Belarus channel list](https://gitea.jpt.land/jpt/IPTV/src/commit/312a252b860c1e2698516cf4cb4b36afd7aad790/lists/belarus.md), [First Music Channel feed record](https://iptvshub.net/channels/stations/by/firstmusicchannel/) |
| First Music Channel / `FirstMusicChannel.by@SD` | BY | rus | [Exact feed-language record](https://iptvshub.net/channels/stations/by/firstmusicchannel/) |
| AVA Series / `AVASERIES` | IR | fas | [IPTV-org channel record](https://iptv-org.github.io/channels/ir/AVASeries), [official AVA Series site](http://avaseries.wns.live/) |
| BIZ Music / `custom.biz-music-uz-music` | UZ | uzb | [IPTV-org channel record](https://iptv-org.github.io/channels/uz/BIZMusic), [channel directory](https://www.worldradiotv.com/en-gb/tv/uz/biz-music-99753c42dc/) |

The two First Music Channel playlist rows (primary and Backup) both receive Russian metadata. Existing country values were already correct and were preserved.

No country was guessed for pan-regional feeds or where the channel's origin could not be distinguished from its carriage market. In particular, Bang Bang TV is confirmed English-language in the YuppTV catalogue, but the available evidence does not establish a unique originating country. Unknown language/country values remain visible for follow-up rather than being filled from group defaults.

## 3. Authentic logo recovery research

The repository's existing logo-localization engine already contains exact identity-matched source hints for:
- Genie K-Drama and Genie K-Movie — exact Samsung TV Plus channel IDs and Samsung CDN artwork; [Samsung channel playlist](https://github.com/apistech/project/blob/main/playlists/samsungtvplus_all.m3u).
- Comedy Tadka — exact YuppTV channel page: [YuppTV Comedy Tadka](https://www.yupptv.com/channels/comedy-tadka/live).
- SportOutdoor tv — [official broadcaster page](https://www.sportoutdoor.tv/chi_siamo).
- MVMT Culture — [The Grappling Network](https://thegrapplingnetwork.com/).
- Tennis TV Classics — [official Tennis TV page](https://www.tennistv.com/).
- FX2 — exact broadcaster page already in the source catalogue.

This pass added the [official Racing Victoria profile page](https://www.racingvictoria.com.au/about-us/who-we-are) as a logo-only extraction hint. The localizer will accept an image only if its image validation and source/provenance checks pass.

The following lookalikes remain explicitly rejected:
- Cinevault 80s/Westerns artwork is not Cinevault Murder and Mayhem.
- A generic Sky Sports logo is not Sky Sports GT or Sky Sport LaLiga.
- Pickleball Now artwork is not Pickle TV.
- Generic Quran artwork is not Al-Ataba Al-Alawiya Quran TV.
- No unrelated Sananda, Vision Punjab, Salam Bangla or RS Sports 2 artwork is substituted.

The missing-logo fields remain blank until an exact authentic local image is successfully recovered.

## 4. Post-change structural checks

| Check | Result |
|---|---:|
| Playlist entries | 1,745 |
| Stream URL occurrences preserved | 1,745 / 1,745 |
| Duplicate stream URLs | 0 |
| Duplicate primary identities | 0 |
| Duplicate primary channel numbers | 0 |
| Primary entries missing channel numbers | 0 |
| Backup entries missing channel numbers | 0 |
| Numbered Review entries | 0 |
| Orphan Backup rows | 4 across 3 identities |
| Undetermined language values | 94 |
| Missing country values | 42 |
| Missing logo references | 21 total (20 active, 1 Review) |

Group totals after promotion:

| Group | Entries |
|---|---:|
| Bangladesh | 66 |
| Indian Bangla | 35 |
| Indian Movies | 68 |
| Indian Music | 66 |
| Indian Entertainment | 173 |
| Pakistani | 21 |
| International | 303 |
| Documentary & Wildlife | 58 |
| Kids | 38 |
| Religious | 56 |
| Sports | 273 |
| Backup | 497 |
| Review | 91 |

The seven approved promotions are the only rows moved from Backup. All other pre-existing rows retain their relative order. Canonical group-block order is preserved.

## 5. Playback and publication

The owner reports that all streams play. This pass preserves the complete URL inventory; it does not claim an independent playback retest.

The PR changes the playlist and logo-source catalogue so the repository's push-triggered logo-localization workflow can fetch, validate and localize authentic assets after merge. The result of that workflow must be checked separately before declaring logo recovery complete.
