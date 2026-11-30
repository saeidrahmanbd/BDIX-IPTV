# Google-researched IPTV metadata repairs

Date: 2026-11-30

This report documents metadata assigned in the accompanying playlist change. Missing country/language fields are filled only where research supports the value; one existing country conflict (360TuneBox) is also corrected using the regulator's origin-country record. All other existing non-empty metadata is preserved. Stream URLs, IDs, groups, channel numbers and logos are unchanged.

## Country assignments

| Channel | tvg-country | Evidence |
|---|---|---|
| 1Mus | BY | Exact stream URL and channel are cross-listed as 1Mus with FirstMusicChannel.by in a Belarus playlist reference: https://gitea.jpt.land/jpt/IPTV/src/commit/312a252b860c1e2698516cf4cb4b36afd7aad790/lists/belarus.md |
| AMC TV | TR | Exact Ayna OTT AMC stream path is independently identified as AMC TV; channel directory identifies the matching Ayna/WNS AMC TV service as Turkish: https://github.com/konanda-sg/Mrgify-Tv/blob/main/playlist.m3u ; https://iptv-org.github.io/channels/tr/AMCTV |
| America's Got Talent | US | Fremantle's official announcement identifies this as the US-origin America's Got Talent FAST channel: https://fremantle.com/news/fremantle-launches-first-ever-agt-fast-channel-to-mark-20-year-anniversary |
| BBC Top Gear | GB | BBC programme identity and UK-origin Top Gear channel branding; language/country values correspond to the BBC-origin service |
| Bravo | US | NBCUniversal's Bravo channel is identified as an American cable channel: https://www.tvsa.co.za/channels/viewchannel.aspx?channelid=21 |
| Family Feud | US | Tubi's official live channel listing confirms the FAST service: https://tubitv.com/live/400000196/family-feud |
| Four in a Bed | GB | Channel 4 confirms the programme as a Channel 4 daytime series: https://www.channel4.com/press/news/channel-4-brings-back-undercover-boss-and-four-bed |
| FX 1 Movies | IR | Satellite and broadcaster stream references identify FX 1 Movies as an Iran/Persian service: https://www.satfrq.com/EN/Channel/FX-1-Movies-HD ; https://fxtv.wns.live/ |
| Hot Ones | US | Official Hot Ones site and US audio listing: https://hotones.com/pages/about ; https://tv.apple.com/us/show/hot-ones/umc.cmc.5vx5tl4gks473bik6sw8o4z80 |
| Kiss Kiss Italia TV | IT | Channel identity and Italian-language programming: https://babaktv.com/kiss-kiss-italia-tv/ |
| MAD | GR | Official MAD site identifies the group as Greek and based in Athens: https://mad.tv/ |
| Saudi Quran | SA | Official Saudi Quran channel identity and broadcasts from the Grand Mosque: https://www.youtube.com/@SaudiQuran |
| Big 12 Studios | US | Official Big 12 Conference launch announcement: https://big12sports.com/news/2024/9/20/general-big-12-conference-launches-big-12-studios-leagues-first-ever-24-7-fast-channel-in-partnership-with-raycom-sports-2024.aspx |
| Canal+ Sport | FR | French audiovisual regulator's convention for Canal+ Sport: https://www.arcom.fr/sites/default/files/2025-09/Arcom-convention-Canal-Plus-Sport.pdf |
| Cornhole TV | US | Channel directory identifies ACL Cornhole TV as US/English: https://invisiblenetwork.ai/live/ACLCornholeTV.us |
| Cowboy TV | US | Stream endpoint identifies the Teton Ridge FAST service distributed by US DistroTV |
| FrankenPlus | DE | Bavarian media regulator identifies FrankenPlus as a regional German service: https://www.blm.de/de/wir-fuer-sie/sendersuche/tv/lokal/tvo.cfm |
| NASCAR | US | Tubi lists NASCAR as a live FAST channel: https://tubitv.com/category/recommended_linear_channels |
| Racing Australia | AU | Racing Victoria stream endpoint and Australian Racing identity |
| Speed Sports 1 | US | Stirr FAST distribution endpoint |
| 360TuneBox | PL | Canadian regulator's decision identifies 360TuneBox as originating in Poland: https://crtc.gc.ca/eng/archive/2017/2017-458.htm |
| ESPN CO | CO | Channel name/market designation identifies the Colombian ESPN feed |
| Win Sports 2 | CO | Colombian sports broadcaster identity |

## Language assignments

Language codes use ISO 639-3. The following channel-specific language evidence was used: 1HD Music Television (Russian) https://amo.watch/live-tv/channel/1hd-music-television/ ; 247 Box TV (Persian) https://publiciptv.com/channels/247boxtvir ; 4 Music (Persian) https://tvchannel.world/channel/4-music-fr/ ; 4 Kurd (Kurdish) https://invisiblenetwork.ai/tv/world/language/kur ; Alb UK TV (Albanian and English) https://iptvshub.net/channels/stations/gb/albuktv/ ; Ajyal TV (Arabic) https://publiciptv.com/channels/ajyaltvps ; 360TuneBox (90% English-language feed) https://crtc.gc.ca/eng/archive/2017/2017-458.htm ; Family Feud (English) https://tubitv.com/series/300001965/family-feud ; Four in a Bed (Channel 4, English-language UK series) https://www.channel4.com/press/news/channel-4-brings-back-undercover-boss-and-four-bed ; Hot Ones (English audio) https://tv.apple.com/us/show/hot-ones/umc.cmc.5vx5tl4gks473bik6sw8o4z80 ; MAD (Greek media group) https://mad.tv/ ; Big 12 Studios (US channel) https://big12studios.com/ ; Canal+ Sport (French-language regulatory convention) https://www.arcom.fr/sites/default/files/2025-09/Arcom-convention-Canal-Plus-Sport.pdf ; and the official channel/brand records cited above.

YuppTV's published channel schedule identifies Bang Bang TV as English, and the same English-language catalog lists Horror TV, Kung Fu, Space Series, Tensions TV and Unchained TV: https://dmca.yupptv.com/DMCA/BossIPTV/YuppTV_USA_Complaint%2822-May-2025%29.pdf

Latin American ESPN, DSports, DIRECTV Sports, TUDN and Win Sports 2 entries use Spanish-language feed metadata. ESPN's Latin American feed listing distinguishes regional versions, so no single country is assigned to the pan-regional feeds: https://newikis.com/en/ESPN_International ; https://newikis.com/en/DSports

## Backup channel-number reconciliation

- 633 Backup rows received the existing primary `tvg-chno` for the same exact `tvg-id` / `channel-id` identity, where the primary number was unique.
- 3 Backup rows remain without a number because no unambiguous primary match exists. No new numbers were invented.
- Existing Backup numbers and all primary numbers were preserved.

## Validation after this repair

- Playlist entries: 1,919 (unchanged)
- Stream URLs: unchanged
- Remaining active primary metadata gaps: 58 missing `tvg-country`; 55 missing `tvg-logo`
- Remaining `tvg-language=\"und\"` rows: 301 (unknown/ambiguous languages remain explicitly undetermined)
- Remaining Backup rows without `tvg-chno`: 3

## Deliberately left unresolved

No country is assigned where the evidence identifies a pan-regional feed or does not uniquely establish the channel's originating country. The CRTC source identifies 360TuneBox as originating in Poland; its prior NL tag was corrected to PL. XITE 90s Throwback remains unresolved because the available Canadian carriage evidence establishes distribution, not country of origin or audio language. Four missing logos were repaired using matching repository-local artwork: G Series Drama (stream path `gseriesDrama`), The Graham Norton Show (the dedicated show channel), More Than Sports TV (official channel logo), and Win Sports (shared brand identity for Win Sports 2). The remaining logo gaps require exact artwork matching and local asset verification.
