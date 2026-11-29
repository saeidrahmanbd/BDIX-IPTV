# Regional Feed Metadata and Artwork Review

Date: 2026-11-29

## Scope and safety

This pass preserves every stream URL, playlist entry, channel number, channel ID, group and existing logo assignment. Metadata is filled only where the feed or broadcaster identity has reliable evidence. Ambiguous regional feeds are deliberately left without a guessed country. Missing language values are represented explicitly as `tvg-language="und"`.

## Changes made

### IPTV-Playlist.m3u

- Added `GE` / `kat` to **2TV Sport** (channel 716). The stream endpoint is the Georgian Public Broadcaster's GPB-2TV service.
- Added `MX` / `spa` to **Sky Sport LaLiga** (channel 792). The located artwork page identifies the exact service as Sky Sports LaLiga México.
- Added `SA` / `ara` to **Quran** (channel 714), whose stream path identifies the Saudi Quran service.
- Added `FR` / `eng` to **Trace Sport Stars** (channel 806), consistent with the existing Trace Sport Stars broadcaster-origin metadata already present in this playlist.
- Added explicit `und` values to the seven EXTINF records that previously lacked a language attribute.

No stream URLs were changed. Entry count remains 1,378.

### International-Playlist.m3u

- Inherited 37 language values from IPTV-Playlist.m3u using exact matching `tvg-id` values and a unique non-undetermined source value.
- Added explicit `und` to the remaining 183 entries that had no language attribute. This distinguishes unknown language from missing metadata without inventing a language.
- No stream URLs were changed. Entry count remains 3,328.

## Regional feeds that remain ambiguous

These are not assigned speculative country codes:

| Feed | Why unresolved | Safe treatment |
|---|---|---|
| Cine Canal | Available feed does not identify a reliable country edition | Keep country unset |
| Vevo Retro | Feed variant/territory not established by the current source URL | Keep country unset |
| XITE 90s Throwback | Samsung/Rakuten feed identifier does not independently establish the edition | Keep country unset |
| Quran Radio TV SMC | SMC service ownership/territory is not verified | Keep country unset |
| DAZN 3 | DAZN operates DAZN 3 in multiple markets, including Spain and Italy | Do not infer country from channel name |
| DIRECTV Sports | Pan-regional Latin American branding; no exact country feed identified | Keep country unset |
| Eliminatorias CONCACAF (3 entries) | Event/competition feeds, not a verified country-specific channel identity | Keep country unset; no fabricated IDs |
| ESPN 2/3/4/5/6/7 and ESPN Premium | Latin American artwork/stream context does not uniquely identify a country; ESPN2.us@HD also conflicts with the Latin America artwork label | Preserve IDs; country unset |
| Eurosport 1/2 | The generic streams do not identify a specific national edition | Keep country unset |
| Setanta Sports / 1 / 2 | Eurasia distribution spans multiple countries; the generic feeds are not country-specific | Keep country unset |
| Sky Sports GT | GT suggests Guatemala, but the exact edition is not independently verified from a trusted broadcaster source | Keep country unset |
| TNT Sports / TNT Sports Premium | Brand is used in more than one market; current feed does not identify the edition | Keep country unset |
| TUDN (2 entries) | TUDN has distinct US and Mexico editions; the two generic feeds are not identified | Keep country unset |

## Outstanding logo artwork

### IPTV-Playlist.m3u

Seven active references still have no logo path:

- Eliminatorias CONCACAF — three entries
- Sky Sport LaLiga — one entry
- Sky Sports GT — one entry
- Sport 1 — one Backup entry
- Sport 2 — one Backup entry

**Authentic Sky Sport LaLiga artwork located:** [TV Channel Lists — Sky Sports LaLiga México SVG](https://www.tvchannellists.com/wiki/File:Sky_Sports_LaLiga.svg). The page identifies the artwork as Sky Sports LaLiga México and lists the original 2,343 × 1,000 SVG. The source file is not yet copied into the repository's local logos directory, so the playlist logo field remains empty rather than pointing to a remote asset.

The pre-existing `logos/nvisionbd-official-sky-sports-laliga.png` was visually checked and is only a generic Sky Sports logo, not the LaLiga channel artwork. It was rejected and was not assigned.

No sufficiently exact authentic artwork was established for the three CONCACAF event feeds, Sky Sports GT, or the generic Backup Sport 1/2 feeds. Generic sports marks and unrelated regional channel logos were rejected.

### International-Playlist.m3u

388 entries still have no `tvg-logo` attribute: 358 are in Adult, 21 are in Review, and 9 are in other active groups/queues. No generated placeholder or lookalike artwork was added. These require exact broadcaster/brand matching before assignment.

## Validation snapshot

| Playlist | Entries | Missing country | Missing language attribute | Explicit undetermined language | Missing logo |
|---|---:|---:|---:|---:|---:|
| IPTV-Playlist.m3u | 1,378 | 48 | 0 | 62 | 7 |
| International-Playlist.m3u | 3,328 | 368 | 0 | 1,194 | 388 |

The remaining missing country values are intentionally unresolved, not silently defaulted. The International country gaps are concentrated in Adult, Review, Kids and Religious entries where group names do not establish the broadcaster's country.

## Research references

- [Sky Sports LaLiga México artwork source](https://www.tvchannellists.com/wiki/File:Sky_Sports_LaLiga.svg)
- [DAZN official service information](https://www.dazn.com/es-DE/help/articles/16422027760029-imprint) — confirms DAZN 3 services in more than one market.
- [ESPN International Fact Sheet](https://brazil.espnpressroom.com/espn-international-fact-sheet/) — documents Latin America/Caribbean regional ESPN feeds.
- [Mavise broadcaster registry — Setanta Sports](https://mavise.obs.coe.int/advanced-search?provider=17965) — documents multi-country Eurasia targeting.
- [GPB 2TV Sport stream identity reference](https://github.com/aria-tv/aria/blob/main/stable/Georgia%20%F0%9F%87%AC%F0%9F%87%AA.m3u) — maps the same GPB-2TV endpoint to the Georgian public broadcaster's sports service.
