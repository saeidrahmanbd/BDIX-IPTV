# Owner-Authorized IPTV Playlist Repair — 2026-11-29

## Scope

Primary-priority repair of `IPTV-Playlist.m3u`. Stream health and URL reachability were not evaluated. No stream URL was deleted, replaced or rewritten.

## Verified result

| Check | Result |
|---|---:|
| EXTINF entries | 1,379 |
| Stream URL lines | 1,379 |
| Duplicate primary identities | 0 |
| Duplicate primary channel numbers | 0 |
| Backup entries without a matching primary identity | 0 |
| Missing `tvg-language` attributes | 0 |
| External absolute logo URLs | 0 |
| Relative local logo references | 1,374 |
| Active entries still missing an authentic logo | 5 |
| Raw resolution/geoblock suffixes in display names | 0 |
| Numbered Backup/Review/discovery entries | 0 |
| Same-name/different-ID primary collisions | 0 |

The exact stream URL inventory was preserved.

## Channel and identity repairs

- Promoted the verified Animal Planet orphan from Backup to Documentary & Wildlife, retaining its existing Indian identity and assigning the next unused primary channel number.
- Identified Sport1 and Sport2 Backup rows as alternate feeds for already-existing Czech/Slovak primary channels. They remain in Backup and now carry the correct edition identities, country/language metadata and existing local artwork. Reference: [Sport1 (Czech Republic)](https://iptv-org.github.io/channels/cz/Sport1) and [Sport2 (Czech Republic)](https://iptv-org.github.io/channels/cz/Sport2).
- Reconciled duplicate primary feed identities by retaining one primary entry per channel and moving duplicate alternative feeds to Backup. No feed was deleted.
- Split ESPN 2 Latin America from the US edition with a distinct custom identity and Spanish language metadata.
- Consolidated Trace Sport Stars under its broadcaster identity and retained alternate sources in Backup.
- Matched the two beIN SPORTS XTRA editions by language/edition rather than treating them as one channel.
- Filled unambiguous Backup identities where an exact primary counterpart exists, including Sports Grid.
- Disambiguated same-name SD/HD and country editions (ETV Cinema, ETV Music, ETV Comedy, Sony Max and Apna Punjab TV).

## Metadata and artwork

- Converted all repository-hosted absolute logo URLs to relative `logos/...` paths.
- Updated the metadata normalizer so future runs also convert existing repository-owned logo URLs to relative paths; this prevents the previous one-time logo repair from being reverted.
- Removed source-resolution and geo-block annotations from channel display names in the discovery queue without changing stream URLs.
- Added explicit `und` language metadata where the broadcast language could not be established.
- Five primary entries still lack verified artwork: three Eliminatorias CONCACAF event feeds, Sky Sport LaLiga and Sky Sports GT. No placeholders or unrelated logos were assigned.
- Thirty-one primary country values remain unresolved where the channel is multi-territory or the available evidence does not establish the broadcast edition. These fields were not guessed.

## Queue and safety policy

- Canonical group order: Bangladesh, Indian Bangla, Indian Movies, Indian Music, Indian Entertainment, Pakistani, International, Documentary & Wildlife, Kids, Religious, Sports, Review, New Channels, New Backups, Backup.
- Backup, Review and discovery queues are unnumbered.
- The protected-row restore logic now permits only owner-authorized exact Backup promotions and duplicate-feed moves to Backup when the same identity remains primary.
- The owner-protection gate permits the one-time canonical category-order migration and the exact approved row migrations; unrelated group changes, number changes and URL changes remain blocked.
- International-Playlist.m3u was not changed in this primary-priority repair.
