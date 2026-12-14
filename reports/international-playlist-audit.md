# International Playlist Audit — 2026-12-14

**Audited playlist:** `International-Playlist.m3u`  
**Playlist blob:** `314d66467df63dc85b1e7f12a86ed77749c87298`  
**Scope:** non-destructive structural, identity, metadata, logo-reference and master-parity audit.

## Summary

| Measure | Result |
|---|---:|
| Total entries | **4117** |
| Active primary entries | **2396** |
| Protected / discovery-queue entries | **1721** |
| Groups in use | **62** |
| Malformed EXTINF / missing URL pairs | **0** |
| Duplicate stream URLs | **0** |
| Duplicate primary identities | **0** |
| Primary rows missing `tvg-id` or `channel-id` | **0** |
| Primary `tvg-id` / `channel-id` mismatches | **0** |
| Primary channel numbers | **0** |
| Broken or external logo references | **0** |
| Exact master-primary streams missing from International | **0 / 983** |
| International EPG header references | **0** |

## Master playlist parity repair

The International playlist now represents all **983** primary stream URLs from `IPTV-Playlist.m3u`.

- **21** missing master entries were added without changing or removing any pre-existing International stream URL.
- **18** were placed in their corresponding permanent groups.
- The Punjabi TV alternate was placed in **Backup**, matching its existing primary identity.
- Zee Bangla and Peace TV Urdu rows with same-name/different-ID conflicts were retained in **Review** rather than incorrectly merged into another identity.
- All added rows have no channel numbers, consistent with the International playlist convention.
- Existing International row URLs and existing group assignments were preserved.

## Identity and metadata repairs

- Added stable `custom.*` IDs and matching `channel-id` values to **22** primary rows that had no identity.
- Completed the missing `channel-id` mirror where a trusted `tvg-id` already existed.
- Added the verified local `Bangla Jago TV` logo reference (`logos/bangla-jago.png`).
- Filled explicit country metadata for **Discovery Kids Brazil (BR)** and **Nickelodeon Germany (DE)**.
- Removed the International playlist's `url-tvg` and `x-tvg-url` header attributes. XMLTV remains attached only to the master IPTV playlist.

The new `custom.*` IDs are stable internal identities; they do not imply an EPG mapping. EPG aliases must be mapped separately from verified programme-guide sources.

## Remaining verified metadata gaps

These were not guessed or filled with generic artwork:

- **7** non-Adult primary rows still lack a verified local logo: Asia Flix TV, Bigscreen TV, Sine Plus, Barbie and Friends, Discovery Kids Brazil, Sky Sports GT, Four in a Bed.
- **22** non-Adult primary rows still lack verified country metadata: Discovery, BabyFirst Spanish, Barbie and Friends, Boomerang, LooLoo Kids TV, Mattel Jr, TiJi, TVC Arabic Kids, Al-Ataba Al-Alawiya Quran TV, Chrono, DIRECTV Sports, DSports 1, Eliminatorias CONCACAF, ESPN 3, ESPN 4, ESPN 5, ESPN 6, ESPN 7, Pickle TV, Sky Sports GT, Tennis TV Classics, TUDN.
- Adult group: **392** entries; 369 lack logo references and 373 lack country metadata. No generic or unrelated artwork/country values were assigned.

## Group distribution

| Group | Entries |
|---|---:|
| Argentina | 15 |
| Australia | 7 |
| Austria | 8 |
| Bangladesh | 47 |
| Brazil | 14 |
| Bulgaria | 21 |
| Canada | 37 |
| Chile | 12 |
| China | 7 |
| Colombia | 13 |
| Costa Rica | 10 |
| Czech Republic | 26 |
| Documentary & Wildlife | 125 |
| Dominican Republic | 13 |
| Estonia | 8 |
| France | 28 |
| Germany | 75 |
| Greece | 8 |
| Hungary | 15 |
| Indian Bangla | 37 |
| Indian Entertainment | 248 |
| Indian Movies | 69 |
| Indian Music | 60 |
| Indonesia | 6 |
| International | 88 |
| Iran | 21 |
| Iraq | 7 |
| Italy | 23 |
| Kids | 138 |
| Lebanon | 6 |
| Mexico | 16 |
| Netherlands | 11 |
| North Macedonia | 7 |
| Pakistani | 29 |
| Panama | 5 |
| Peru | 8 |
| Poland | 27 |
| Portugal | 8 |
| Qatar | 8 |
| Religious | 26 |
| Romania | 42 |
| Russia | 54 |
| Saudi Arabia | 11 |
| Singapore | 7 |
| Slovakia | 5 |
| Spain | 16 |
| Sports | 171 |
| Sweden | 49 |
| Türkiye | 13 |
| Ukraine | 16 |
| United Arab Emirates | 7 |
| United Kingdom | 40 |
| United States | 214 |
| Uzbekistan | 5 |
| Venezuela | 5 |
| Vietnam | 11 |
| Review | 1134 |
| Backup | 523 |
| Adult | 392 |
| Fashion TV | 1 |
| New Channels | 52 |
| New Backups | 12 |

## Preservation

- No pre-existing International stream URL was edited or deleted.
- No existing IPTV master row, URL, channel number, or group assignment was changed.
- Backup, Review, New Channels and New Backups remain protected.
- No automatic promotion, orphan deletion, or stream-health-based removal was performed.
- This audit does not claim that live playback was retested.
