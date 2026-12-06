# IPTV-Playlist.m3u Queue Research and Repair — 6 December 2026

## Scope

This repair is limited to **`IPTV-Playlist.m3u`**. `International-Playlist.m3u` is not part of the change and has been restored byte-for-byte to the current `main` version on this branch.

The live baseline after PR #540 contained **37 New Channels** and **19 New Backups** (rather than the earlier reported 32 and 18). The imported stream URLs were not re-tested because the owner had already confirmed that they play.

## New Backups: resolved

- **11 verified alternate feeds** moved to `Backup`: Channel S, Desh Bangla TV, Duck TV, InWild, PBS Kids Alaska, PBS Kids Hawaii, PBS Kids Mountain, PBS Kids Pacific, Peace TV English, Peace TV Urdu and Zoo Moo.
- PBS Kids regional feeds deliberately have no EPG ID: their time-zone schedules may not align with the primary feed.
- **6 uncertain alternatives** moved to `Review`: History TV18, Setanta Sport, Sky Sports GT, Sport 1, Sport 2 and ducktv plus. In particular, ducktv plus is a distinct service, not a verified alternate feed for Duck TV.
- **2 redundant candidates** removed: Matribhumi TV duplicated an existing Backup URL; PITAARA MOVIES duplicated the existing Pitaara endpoint.
- The queue is now empty. No existing primary or Backup stream URL was removed or rewritten.

## New Channels: researched and classified

**30 candidates were classified and moved out of the manual queue.** Foreign services were assigned to `International`, rather than being incorrectly placed in the India-specific `Indian Music` or `Indian Entertainment` groups.

### Existing misclassifications corrected

These 19 foreign services were moved from Indian-specific groups to `International`: 4 Kurd, Avang TV, Generations TV, Magic TV, Mas23 TV, P2M TV, Panik TV, SpektraTV, Taraf TV, Urbano TV, Venus Media, 247 Box TV, Ace TV, Ava Family, NOST, Rouge TV, Activa TV, Finest TV and TMA.

This correction is based on their documented non-Indian country/language identities and music, film or entertainment formats. Indian-language diaspora channels such as PTC Punjabi Canada and Apna Punjab TV were not moved merely because their country code is Canada.

### Seven new classifications

| Channel | Evidence-based identity | Playlist group |
|---|---|---|
| HTV | US music channel; exact stream endpoint matches the HTV.us listing | International |
| Latin Zone TV | US, Spanish-language music channel | International |
| Persiana Kore | Persiana Media Group channel for Korean films/series for Persian-speaking viewers; French service/broadcast origin | International |
| Surena TV | Chilean general channel; the broadcaster's own site embeds this exact OpenCaster feed | International |
| Tjil TV | Namibian music channel; English/Afrikaans listing | International |
| TV Exitos | Dominican Republic, Spanish-language music channel; catalogue ID TVExitos.do | International |
| ZICO TV | Serbian music channel; broadcaster's own site identifies ZICO TV as a media/news company with music programming | International |

### Two YuppTV movie services

- **Bang Bang TV** — the exact Sofast/YuppTV stream is identified as the English Bang Bang TV service; YuppTV channel listings and ACT Fibernet's channel list classify it as Movies. Moved to `International` with `tvg-content="Movies"`.
- **Tensions TV** — the exact Sofast stream is listed as Tensions TV; ACT Fibernet's channel list classifies it as English-language Movies. Moved to `International` with `tvg-content="Movies"`.

### One candidate remains for manual classification

- **Rana Cable TV** remains in `New Channels`. I could not find reliable independent evidence for its broadcaster identity, country and programme genre. It has not been assigned guessed country, language, EPG or logo metadata.

### Policy exclusions

Four newly imported non-Bangladeshi news candidates were removed because the playlist policy excludes non-Bangladeshi news in every group: Malappuram Cable Vision, Nattuvartha, Kasargod Vision and Ishtar TV. Zodiak TV remains in `Review` because its permitted genre was not verified.

## Playlist integrity repair

- Applied the repository's canonical group order.
- Alphabetized channel rows naturally within each group.
- Re-numbered active primary rows sequentially from **1 to 1,117**. Backup, Review, New Channels and New Backups remain unnumbered.
- Preserved all retained stream URLs.
- Confirmed no duplicate stream URL strings.
- Kept the `New Channels` manual queue at one unresolved row and cleared `New Backups`.

## Final validation

| Check | Result |
|---|---:|
| Total entries | 1,825 |
| Active primary entries | 1,117 |
| Primary numbering | 1–1,117, contiguous |
| Backup | 560 |
| Review | 147 |
| New Channels | 1 |
| New Backups | 0 |
| Duplicate stream URLs | 0 |

No stream endpoint tests were run. No unsupported EPG IDs or logos were fabricated. The changes do not alter the International playlist.

## Research references

- [HTV US music listing and channel identity](https://tvchannel.world/channel/htv-us/)
- [Latin Zone TV — US, Music](https://m3u.cl/canal-iptv/904_Latin_Zone_TV)
- [Persiana Korea — official Persiana Media Group channel description](https://www.irani.live/en/live/persianakorea/)
- [Persiana Korea — Movies classification and France service listing](https://tvatlas.app/channel/PersianaKorea.fr)
- [Surena TV — broadcaster's site and exact embedded feed evidence](https://invisiblenetwork.ai/live/SurenaTV.cl)
- [Tjil TV — Namibia, Music, English/Afrikaans](https://www.worldradiotv.com/en/tv/na/tjil-tv-583dccaadb/)
- [TV Exitos — Dominican Republic, Music](https://tvatlas.app/channel/TVExitos.do)
- [ZICO TV — official broadcaster site](https://zico.tv/)
- [ZICO TV — Serbia, Music listing](https://invisiblenetwork.ai/live/ZICOTV.rs)
- [ACT Fibernet channel list — Tensions TV and Bang Bang TV classifications](https://www.actcorp.in/channel-list)
- [YuppTV — Bang Bang TV live channel](https://www.yupptv.com/amp/channels/bang-bang-tv/live)
- [YuppTV — Tensions TV channel page](https://www.yupptv.com/channels/horror-tv/live)
- [IPTV-org Chile stream catalogue — Surena TV identity](https://github.com/iptv-org/iptv/blob/master/streams/cl.m3u)
- [IPTV-org Dominican Republic stream catalogue — TV Exitos identity](https://github.com/iptv-org/iptv/blob/master/streams/do.m3u)
- [Kerala Government Media Handbook — Malappuram Cable Vision](https://prd.kerala.gov.in/sites/default/files/pdf/Media%20Hand%20Book%202025_1.pdf)
- [Kerala Government Media Handbook — Kasargod Vision](https://prd.kerala.gov.in/sites/default/files/pdf/media-handbook-2019-final.pdf)
