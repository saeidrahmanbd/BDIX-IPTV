# Google Metadata Reconciliation — Batch 2

Date: 2026-12-01  
Playlist: `IPTV-Playlist.m3u`

## Scope

This follow-up extends the first Google-researched metadata pass. It uses exact channel/feed identity, broadcaster or regulator pages, IPTV-org records, and exact-feed channel listings. Existing stream URLs are preserved; the owner's playback confirmation remains the playback source of truth.

## 1. Country and channel-ID corrections

| Playlist channel | Previous identity/country | Corrected identity/country | Language |
|---|---|---|---|
| Óčko | `cko.us` / US | `Ocko.cz` / CZ | ces |
| NosTV Bonaire 2 | `NOST.us@SD` / US | `NosTVBonaire2.bq` / BQ | pap;nld |
| Key TV Florida | `YTV.ca` / CA | `custom.keytvflorida` / US | eng |
| MN+ | `MN` | `MNPlus.mn` / MN | mon |
| Al-Mahdi TV | `AlMahdiTV.pk` / PK | `AlMahdiTV.us` / US | fas |

Evidence:
- Óčko is a Czech music television service: [official broadcaster](https://ocko.tv/), [IPTV-org channel record](https://iptv-org.github.io/channels/cz/Ocko), [Czech media regulator record](https://rrtv.gov.cz/files/106/RRTV_11328_2025-blu.pdf).
- NosTV Bonaire 2 is a Bonaire service with Papiamento and Dutch: [official station](https://www.nostvbonaire.com/), [IPTV-org channel record](https://iptv-org.github.io/channels/bq/NosTVBonaire2).
- Key TV Florida is the Florida Keys local station, not Canada's YTV: [Florida Keys business directory](https://visitfloridakeys.com/business-directory/keys-tv), [station app listing](https://play.google.com/store/apps/details?id=com.dnet_ktv).
- MN+ is Mongolia's Skytel channel: [IPTV-org channel record](https://iptv-org.github.io/channels/mn/MNPlus), [channel listing](https://iptvshub.net/channels/stations/mn/mnplus/).
- Al-Mahdi TV is a US-based Persian-language religious channel, not a Pakistani channel: [official broadcaster](https://almahditv.com/), [IPTV-org record](https://iptv-org.github.io/channels/us/AlMahdiTV).

## 2. Additional language corrections

The following exact IDs are now covered by persistent `FORCED_LANGUAGE_OVERRIDES`, so future metadata refreshes do not regress to `und`.

### India and South Asia
- DS9 Music — `tel` (the exact same stream URL is labelled Telugu in an independent playlist record)
- Sristi TV — `ben`
- B+ TV — `eng;kin`
- Al-Mahdi TV — `fas`
- Amozhgary TV — `kur`
- Eslah TV — `pus`

### Europe and regional feeds
- AXN Movies — `por`
- Disco Polo Music — `pol`
- Fast&FunBox — `eng`
- FightBox — `eng`
- Tjil TV — `eng;afr`
- MN+ — `mon`
- Óčko — `ces`
- NosTV Bonaire 2 — `pap;nld`
- Kanal1 Sport and Kanal1 XTRA — `slk`
- Sport Extra — `ron`
- AntenaPlay Events — `ron;eng`
- Setanta Sports 1 — `eng;rus`
- Setanta Sports 2 — `eng;rus;kaz`
- Setanta Sport Qazaqstan — `kaz;rus`
- Sky Racing 2 and SKY SPORTS NZ — `eng`
- TNA Wrestling Channel — `eng`

### Americas and international sports/entertainment
- AXS, AMG TV, Ace TV, Artflix Movie Classics, Cinevault 80s, Comedy TV, Dry Bar Comedy, Great Entertainment Television, LAFF TV, Positiv TV, BEK TV Sports, Fox Sports 501, Lacrosse TV, RightNow TV — `eng`
- Cinemax East — `eng;spa`
- Claro Musica TV, AS3 Sport TV, AYM Sports, Bicolor+ Premium, CDN Deportes, Claro Sports, Golden Premier 2 — `spa`
- beIN Sports 7 — `ara`
- ON Sports and ON Sports+ — `vie`

Selected source records:
- [Sristi TV](https://sristitelevision.com/) and [TRAI channel carriage list](https://www.trai.gov.in/sites/default/files/DPO_Hathway_Digital.pdf#page=25).
- [DS9 Music exact feed metadata](https://github.com/DheerCodes/fork-amaze-m3u/blob/main/smartplay.m3u).
- [B+ TV language record](https://iptv-org.github.io/channels/rw/BPlusTV).
- [Amozhgary TV](https://iptv-org.github.io/channels/iq/AmozhgaryTV) and [Eslah TV](https://iptv-org.github.io/channels/af/EslahTV).
- [Fast&FunBox regulator record](https://registrs.neplp.lv/kabeloperatora-apraides-kanali/103) and [FightBox feed record](https://iptvshub.net/channels/stations/nl/fightbox/).
- [Tjil TV language record](https://tvizle.tr/en/watch/tjil-tv).
- [Al-Mahdi TV language and country record](https://iptv-org.github.io/channels/us/AlMahdiTV).
- [Comedy.TV exact channel record](https://invisiblenetwork.ai/live/ComedyTV.us), [Cinevault 80s](https://invisiblenetwork.ai/live/Cinevault80s.us), [Dry Bar Comedy+](https://invisiblenetwork.ai/live/DryBarComedyPlus.us), and [Great Entertainment Television](https://invisiblenetwork.ai/live/GreatEntertainmentTelevision.us).
- [LAFF exact feed language](https://iptvshub.net/channels/stations/us/laff/) and [Positiv TV official site](https://positiv.tv/).
- [Cinemax network language information](https://en.wikipedia.org/wiki/Cinemax).
- [AntenaPlay Events](https://invisiblenetwork.ai/live/AntenaPlayEvents.ro), [AS3 Sport TV](https://invisiblenetwork.ai/live/AS3SportTV.ve), [AYM Sports](https://invisiblenetwork.ai/live/AYMSports.mx), [beIN Sports 7](https://invisiblenetwork.ai/live/BeINSPORTS7.qa).
- [BEK TV Sports](https://invisiblenetwork.ai/live/BEKSportsWest.us), [Bicolor+ Premium](https://invisiblenetwork.ai/live/BicolorPlusPremium.pe), [CDN Deportes](https://invisiblenetwork.ai/live/CDNDeportes.do), [Claro Sports](https://invisiblenetwork.ai/live/ClaroSports.mx).
- [Setanta Sports 1 language record](https://epg.today/c/ru/ch/240) and [Setanta Sports 2 language record](https://epg.today/c/ru/ch/242?lang=en).
- [TNA Wrestling Channel](https://sporio.tv/channel/tna-wrestling-channel-1), [Tennis TV Classics official announcement](https://www.trillertv.com/article/atp-media-tennistv-classics-channel/).

## 3. Deliberately unresolved values

The pass does not infer a country from a CDN location, an audience region, a group name, or a channel suffix alone. Remaining ambiguous identities/languages are intentionally left unresolved, including:
- Bang Bang TV's originating country
- Rana Cable Movie / Rana Cable Music, Citi Channel Online and SGCN Music
- GROOVE, Music Reload and Music Time
- Cinevault Murder and Mayhem, EPIX TV, Pickle TV, ACE TV Sports, HOOP TV and Sky Sports GT
- ESPN S2, Eliminatorias CONCACAF, Quran Radio TV SMC
- Setanta Sport Moldova and Setanta Sport Premium UA

The channel-specific values are not defaulted from a neighboring channel or a generic country group.

## 4. Post-change validation

| Check | Result |
|---|---:|
| Entries | 1,745 |
| Original stream URL occurrences preserved | 1,745 / 1,745 |
| Duplicate URLs | 0 |
| Duplicate primary identities | 0 |
| Duplicate primary channel numbers | 0 |
| Primary entries missing channel numbers | 0 |
| Backup entries missing channel numbers | 0 |
| Numbered Review entries | 0 |
| Orphan Backup rows | 4 across 3 identities |
| `tvg-language="und"` rows | 43 |
| Missing `tvg-country` rows | 42 |
| Missing `tvg-logo` references | 21 (20 active, 1 Review) |

All existing channel groups and row counts remain unchanged by this metadata-only follow-up. The prior seven owner-approved Backup promotions remain in place.

The repository's logo-localization workflow is separate from metadata backfill. Its run status must be checked before claiming any missing logo has been recovered and localized.
