# Manual IPTV Queue Reconciliation — 6 December 2026

## Scope and baseline

- Source: `IPTV-Playlist.m3u` on `main`, after PR #540.
- Baseline blob: `23b45b5ae53fbfcc8d01983b8002d49c445c29bd`.
- The live file contained **37** rows in `New Channels` and **19** in `New Backups` (not 32 and 18 as previously reported).
- The 19 New Backups included two duplicate-source candidates; this audit therefore checked every row, not only the earlier reported count.
- No stream endpoint tests were run. The owner had already confirmed that the manually imported candidate streams played.

## Changes

### New Backups

- **11 verified alternate feeds** moved to `Backup`: Channel S, Desh Bangla TV, Duck TV, InWild, four PBS Kids regional feeds, Peace TV English, Peace TV Urdu and Zoo Moo.
- PBS Kids Alaska/Hawaii/Mountain/Pacific are time-zone variants. They retain the local PBS Kids logo and country/language metadata, but deliberately have no EPG ID because the regional schedules may not align with the primary feed.
- **5 ambiguous alternatives** moved to `Review`: History TV18, Setanta Sport, Sky Sports GT, Sport 1 and Sport 2. The repository already contains several language/country editions of these brands, so a generic name is not enough to assign a safe channel identity.
- **ducktv plus** was moved to `Review`, not Backup: it is a distinct service rather than a verified alternate for Duck TV, and its source path contains a `test_duck_plus` segment.
- **2 redundant candidates** were removed from the queue only: Matribhumi TV duplicated an existing Backup URL; PITAARA MOVIES pointed to the same underlying Pitaara stream endpoint with only a trailing empty query marker.
- No pre-existing primary or Backup row was removed or had its URL changed. The four removals were newly imported queue candidates that violated the explicit non-Bangladeshi-news exclusion.

### New Channels

21 first-time identities were promoted after positive identity/genre evidence:

| Channel | Destination | Evidence / metadata decision |
|---|---|---|
| NAN TV | Bangladesh | Existing `NANTV.bd@SD` identity and repository-local logo; no language guessed |
| Punjab Plus | Indian Entertainment | Official channel describes Punjabi film, music and entertainment programming; existing ID/logo retained |
| 247 Box TV | Indian Entertainment | Identified as an Iranian Persian entertainment channel; existing local logo reused |
| Ace TV | Indian Entertainment | Exact stream URL matched the US Ace TV listing; US/English metadata added |
| Ava Family | International | Identified as an Iranian Persian family channel; family content retained as such |
| Avang TV | Indian Music | Official Avang source and channel catalog identify Persian music programming; local logo reused |
| 4 Kurd | Indian Music | Channel catalog identifies 4Kurd as a Kurdish music channel; country/language metadata added |
| Generations TV | Indian Music | Official Generations site identifies its music/clip output and its hip-hop/soul programming |
| Magic TV | Indian Music | Antenna Group identifies Magic TV as a Romanian music television channel |
| NOST | Indian Entertainment | KlowdTV identifies The Nostalgia Network as an entertainment channel |
| Panik TV | Indian Music | Official Panik schedule is predominantly music programming; local logo reused |
| Rouge TV | Indian Entertainment | Swiss audiovisual service register classifies Rouge TV as Entertainment |
| Taraf TV | Indian Music | Official Taraf TV site describes it as a Romanian music television channel |
| Activa TV | Indian Music | Exact stream match in the Spanish catalogue identifies it as a music service |
| Finest TV | Indian Music | Exact stream match is catalogued as a German music channel; German/Turkish audio |
| Mas23 TV | Indian Music | Exact stream match is catalogued as a Panamanian Spanish-language music channel |
| P2M TV | Indian Music | Exact stream match is catalogued as a French-language music channel |
| SpektraTV | Indian Music | iptv-org channel record identifies a Spanish music channel |
| TMA | Indian Music | Official broadcaster describes itself as Antillean music television |
| Urbano TV | Indian Music | Exact stream match is catalogued as a Costa Rican music channel |
| Venus Media | Indian Music | Official Venus site carries the channel stream; catalogue identifies it as Paraguayan music television |

The owner’s existing group rule is content-based: Indian Music and Indian Entertainment accept qualifying programming regardless of broadcaster country/language. The active primary list was then normalized in canonical category order and natural A–Z order, with contiguous channel numbers **1–1,108**. This necessarily renumbered existing primary rows after insertion points; stream URLs and non-number metadata were preserved. No unsupported EPG IDs or external logos were invented.

One India-origin candidate with no confirmed permitted genre was moved to `Review`: Zodiak TV. Four newly imported news candidates were removed from the playlist because the owner policy prohibits Indian and other non-Bangladeshi news in every group, including Review:
- Malappuram Cable Vision — Kerala Government media handbook identifies its news desk/reporting staff.
- Nattuvartha — its official site and Manorama News programme page identify it as Malayalam regional news.
- Kasargod Vision — Kerala Government media handbook identifies its chief editor, editor and reporters; classified as a news-led local service.
- Ishtar TV — the broadcaster says it carries daily news and Iraqi affairs; non-Bangladeshi news is prohibited.

The remaining **10** first-time candidates stay in `New Channels` because their channel identity, country or programme genre could not be established reliably: Bang Bang TV, HTV, Latin Zone TV, Persiana Kore, Rana Cable TV, Surena TV, Tensions TV, Tjil TV, TV Exitos and ZICO TV. They were not given guessed country codes, EPG IDs or logos.

## Validation

- Playlist entries: **1,831 → 1,825** (two duplicate queue candidates and four prohibited non-Bangladeshi news candidates removed).
- Active primary channels: **1,087 → 1,108**.
- Primary channel numbers: contiguous **1–1,108**, with **0** missing numbers.
- `New Backups`: **0** unresolved rows; only verified alternate identities remain in `Backup`.
- `New Channels`: **10** unresolved first-time identities, retained for manual research.
- No duplicate stream URL strings remain in the resulting playlist.
- Canonical group order and natural A–Z ordering restored for all approved primary groups.
- `International-Playlist.m3u` now contains **4,158** entries and represents every active primary stream from the master playlist; parity audit reports **0 missing**.
- All retained stream URLs were preserved; no endpoint tests or URL rewrites were performed.

## Research references

- [Punjab Plus TV — official channel profile](https://www.youtube.com/@PUNJABPLUSTVOFFICIAL)
- [Avang TV — official broadcaster site](https://avang.live/)
- [Generations — official site and video/clip section](https://generations.fr/)
- [Magic TV — Antenna Group](https://www.antenna-group.com/magic-tv/)
- [Panik TV — official programme schedule](https://panikmusic.gr/panik-tv/)
- [Taraf TV — official broadcaster site](https://www.taraftv.ro/)
- [Rouge TV — European Audiovisual Observatory Mavise register](https://mavise.obs.coe.int/advanced-search?provider=17467)
- [The Nostalgia Network — KlowdTV channel catalogue](https://www.klowdtv.com/channels.ktv)
- [247 Box TV — official site](https://247box.live/)
- [AVA Family — broadcaster site](https://avafamily.avatv.live/)
- [Ishtar TV — official About page](https://ishtartv.com/en/about.html)
- [Nattuvartha — official regional news site](https://www.nattuvartha.news/)
- [Manorama News — Nattuvartha news programme](https://www.manoramanews.com/daily-programs/nattuvartha.html)
- [Kerala Government Media Handbook — Malappuram Cable Vision](https://prd.kerala.gov.in/sites/default/files/pdf/Media%20Hand%20Book%202025_1.pdf)
- [Kerala Government Media Handbook — Kasargod Vision](https://prd.kerala.gov.in/sites/default/files/pdf/media-handbook-2019-final.pdf)
- [IPTV-org US stream catalogue — Ace TV stream identity](https://github.com/iptv-org/iptv/blob/master/streams/us.m3u)
- [IPTV-org Spain stream catalogue — Activa TV](https://github.com/iptv-org/iptv/blob/master/streams/es.m3u)
- [Finest TV — German channel listing](https://publiciptv.com/countries/de/m3u)
- [P2M TV — French music channel listing](https://tvizle.tr/en/watch/p2m-tv)
- [SpektraTV — iptv-org channel record](https://iptv-org.github.io/channels/es/SpektraTV)
- [TMA Caraïbes — official music television site](https://www.tmacaraibes.com/)
- [Urbano TV — Costa Rica stream catalogue](https://github.com/iptv-org/iptv/blob/master/streams/cr.m3u)
- [Venus Media — official TV page](https://www.venus.com.py/tv)
- [Mas23 TV — Panama music channel listing](https://www.worldradiotv.com/en/tv/pa/mas23-tv-aae710e4de/)
- [Public IPTV — PBS Kids Mountain regional feed identity](https://iptvshub.net/channels/stations/us/pbskidsmountain/)
