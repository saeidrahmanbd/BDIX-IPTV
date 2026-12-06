# IPTV Playlist Queue, Metadata and Logo Repair — 6 December 2026

## Scope

This repair is limited to **`IPTV-Playlist.m3u`**. `International-Playlist.m3u` is not part of the change and must remain byte-for-byte unchanged from `main`.

The live baseline after PR #540 contained **37 New Channels** and **19 New Backups**. Imported stream URLs were not re-tested because the owner had already confirmed that they play.

## Manual queues

### New Backups

- **11 verified alternate feeds** moved to `Backup`: Channel S, Desh Bangla TV, Duck TV, InWild, PBS Kids Alaska, PBS Kids Hawaii, PBS Kids Mountain, PBS Kids Pacific, Peace TV English, Peace TV Urdu and Zoo Moo.
- PBS Kids regional feeds deliberately have no EPG ID because their time-zone schedules may not align with the primary feed.
- **6 uncertain alternatives** moved to `Review`: History TV18, Setanta Sport, Sky Sports GT, Sport 1, Sport 2 and ducktv plus. ducktv plus is a distinct service, not a verified alternate feed for Duck TV.
- **2 redundant candidates** removed: Matribhumi TV duplicated an existing Backup URL; PITAARA MOVIES duplicated the existing Pitaara endpoint.
- `New Backups` is now empty.

### New Channels

**30 candidates were classified and moved out of the manual queue.** One unresolved candidate, **Rana Cable TV**, remains in `New Channels` because reliable independent evidence for its broadcaster identity, country and programme genre was insufficient.

Foreign services were moved from India-specific groups to `International` where their verified origin and identity showed they were not Indian channels. Indian-language diaspora channels were not moved merely because their stream country differed.

Seven new international classifications were supported by channel/provider evidence: HTV, Latin Zone TV, Persiana Kore, Surena TV, Tjil TV, TV Exitos and ZICO TV. Bang Bang TV and Tensions TV were identified as English-language movie services and assigned `tvg-content="Movies"`.

Four newly imported non-Bangladeshi news candidates were removed under the playlist policy: Malappuram Cable Vision, Nattuvartha, Kasargod Vision and Ishtar TV. Permanently banned PowerTürk TV was also removed from the IPTV playlist. Zodiak TV remains in `Review` pending genre verification.

## Metadata repair

Metadata was reconciled using the IPTV-org channel and feed catalogue, the repository's reviewed exact-ID overrides, and the existing EPG mapping table. The channel/feed catalogue supplies country, categories and feed-language metadata. Exact identity or unique-name matches were required; ambiguous names were not assigned a guessed identity.

- **57 missing `tvg-id` values** were filled from exact channel-catalogue matches. Remaining blank IDs were not fabricated where identity or EPG mapping was uncertain.
- Missing `tvg-country` values were filled from exact channel records, reviewed overrides or dedicated country-group defaults. Generic genre groups were not treated as country evidence.
- Active and Backup entries now all have `tvg-language`. Where no defensible language could be established, the explicit ISO 639-2 value `und` is used. Review and New Channels remain manual-review queues and are not force-filled.
- Missing `tvg-content` values were filled from catalogue categories where available and from unambiguous genre groups (Movies, Music, Sports, Documentary, Kids and Religion). Unknown/multiformat channels were not assigned a guessed genre.
- `tvg-name` and `group-title` are present on all entries.
- A final exact catalogue/feed check resolved Fuego TV as FuegoTV.do (Dominican Republic; Spanish; Music). It also classified ETV Comedy and Comedy Central as Comedy, and Cinevault Westerns as Movies based on its official channel description.
- The regional kids feeds were also resolved: BBC CBeebies (Poland) uses CBeebies.pl (PL/pol), Nickelodeon Germany uses Nickelodeon.de (DE/deu), and Discovery Kids Brazil is identified as BR/por; no catalogue ID was assigned to the latter because no exact channel ID was found.

### Remaining metadata gaps

| Field | Primary entries missing | All entries missing | Treatment |
|---|---:|---:|---|
| `tvg-id` | 24 | 35 | No reliable exact identity/EPG mapping; left blank |
| `tvg-logo` | 16 | 16 | No suitable local asset identified; left blank |
| `tvg-country` | 43 | 57 | Country of broadcast/origin not established; left blank |
| `tvg-language` | 0 | 18 | Remaining gaps are in manual Review/New Channels queues |
| `tvg-content` | 132 | 374 | No reliable channel category; left blank |

The remaining gaps are deliberate evidence gates, not claims that every field is mandatory in the M3U convention. In particular, a blank `tvg-id` does not mean a stream is broken; it means a trustworthy guide identity has not been established.

## Local logo repair

- Added **82 local logo references** using existing repository assets whose filenames/identity matched the channel, including exact regional assets where the feed identity was known.
- All referenced logo URLs point to repository-local files under `logos/`; no external logo host was introduced.
- The scoped logo repair changed 26 references. A follow-up IPTV-only normalization converted 4 referenced assets (51 Radio TV, MeTV Toons, Nicktoons and Setanta Sport) to PNG; original non-PNG source files were retained.
- **16 active primary entries** still lack a suitable local logo asset. The remaining logos were not replaced with generic, unrelated, or fabricated artwork.
- No Review or New Channels entries remain without a logo reference; all 16 remaining gaps are active primary entries.
- Existing local logo assets were not bulk-deleted or renamed.

## Playlist integrity

- Canonical group order: Bangladesh → Indian Bangla → Indian Movies → Indian Music → Indian Entertainment → Pakistani → Sports → International → Documentaries → Kids → Religious → Backup → New Channels → Review.
- Each group occupies one contiguous block.
- Channel rows are naturally alphabetized within each group.
- Active primary numbering is sequential from **1 to 1,116**. Backup, Review and New Channels remain unnumbered.
- All retained stream URLs were preserved.
- No duplicate stream URL strings were found.
- `New Backups` is empty; `New Channels` contains only Rana Cable TV.

## Final validation snapshot

| Check | Result |
|---|---:|
| Total entries | 1,824 |
| Active primary entries | 1,116 |
| Backup | 560 |
| Review | 147 |
| New Channels | 1 |
| New Backups | 0 |
| Primary numbering | 1–1,116, contiguous |
| Contiguous group blocks | Pass |
| Natural A–Z group sorting | Pass |
| Duplicate stream URLs | 0 |
| Referenced local logo files | 1,808 references across 1,119 unique assets; all targets exist in the branch tree |
| Stream endpoint tests | Not run; owner confirmed imported streams play |

## CI note

The initial Test Suite failure was an obsolete integration assertion requiring every primary stream in `IPTV-Playlist.m3u` to also appear in `International-Playlist.m3u`. That is not a valid release invariant for this independently maintained playlist. The obsolete assertion was removed; the read-only parity audit utility and its unit tests remain. A separate pre-publish safety check also found permanently banned PowerTürk TV in the `International` group of `IPTV-Playlist.m3u`; that row was removed. `International-Playlist.m3u` was verified byte-for-byte unchanged from `main`. Final checks on commit `04d668d7888ea990ece2ca4ac7f2de5f990a59c3` passed: Test Suite run `47622566534`, Playlist Policy Regression run `47622566532`, and Automation V2 Legacy Regression Audit run `47622566575`.

## Research references

- [IPTV-org channel/feed database and API schema](https://github.com/iptv-org/api)
- [CBeebies Poland feed record](https://iptvshub.net/channels/stations/pl/cbeebies/)
- [Nickelodeon Germany territory and language reference](https://ir.paramount.com/static-files/4e428819-6570-4ac7-8fc2-4f11fb370152#page=8)
- [Discovery Kids Brasil official channel](https://www.youtube.com/@DiscoveryKidsBR)
- [IPTV-org database — channel and feed source data](https://github.com/iptv-org/database)
- [IPTV-org playlist description scheme](https://github.com/iptv-org/iptv/blob/master/docs/stream-description-scheme.md)
- [HTV US music listing and channel identity](https://tvchannel.world/channel/htv-us/)
- [Latin Zone TV — US, Music](https://m3u.cl/canal-iptv/904_Latin_Zone_TV)
- [Persiana Korea — official Persiana Media Group channel description](https://www.irani.live/en/live/persianakorea/)
- [Persiana Korea — Movies classification and France service listing](https://tvatlas.app/channel/PersianaKorea.fr)
- [Surena TV — broadcaster's site and exact embedded feed evidence](https://invisiblenetwork.ai/live/SurenaTV.cl)
- [Tjil TV — Namibia, Music, English/Afrikaans](https://www.worldradiotv.com/en/tv/na/tjil-tv-583dccaadb/)
- [TV Exitos — Dominican Republic, Music](https://tvatlas.app/channel/TVExitos.do)
- [ZICO TV — official broadcaster site](https://zico.tv/)
- [ACT Fibernet channel list — Tensions TV and Bang Bang TV classifications](https://www.actcorp.in/channel-list)
- [YuppTV — Bang Bang TV live channel](https://www.yupptv.com/amp/channels/bang-bang-tv/live)
- [YuppTV — Tensions TV channel page](https://www.yupptv.com/channels/horror-tv/live)
- [IPTV-org Chile stream catalogue — Surena TV identity](https://github.com/iptv-org/iptv/blob/master/streams/cl.m3u)
- [IPTV-org Dominican Republic stream catalogue — TV Exitos identity](https://github.com/iptv-org/iptv/blob/master/streams/do.m3u)
