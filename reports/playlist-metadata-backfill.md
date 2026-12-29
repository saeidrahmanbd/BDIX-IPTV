# Cross-Playlist Metadata Backfill

Generated: **2026-12-29T00:17:16+00:00**

## Source playlist fingerprints

- IPTV-Playlist.m3u SHA-256: **1c640cbe4dfde0cb8b52695e6e2cb0f4265100d9098dc03ac0d23fe5f8bdd132**
- International-Playlist.m3u SHA-256: **5e03246b81f451ffbc864b878377d0c98e884fb26282dd92b660c7e756d18b93**

Only missing country/language fields, exact `und` language corrections, and blank channel-id fields were filled in both playlists. Country may also come from dedicated country-group labels; generic genre groups are never used as country evidence. Sources: exact playlist tvg-id/channel-id, unique exact channel names, and iptv-org channel/feed metadata. Unresolved broadcast languages are marked und (ISO 639-2 undetermined), never guessed. iptv-org catalogue status: loaded.
The script does not modify tvg-id, tvg-name, tvg-logo, tvg-chno, group-title, stream URLs, or Backup/Review/Adult/Not Playing entries. Existing channel-id values are preserved.

## Playlist results

| Playlist | Entries changed | Country fields filled | Language fields filled/corrected | Language corrections | Channel IDs filled | Country-group fills | Language marked undetermined | Active entries still missing either field | Stream URL inventory | SHA-256 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|---|
| IPTV-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 31 | unchanged (afc7673be970...) | 1c640cbe4dfde0cb8b52695e6e2cb0f4265100d9098dc03ac0d23fe5f8bdd132 |
| International-Playlist.m3u | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 342 | unchanged (5ec8f48e1db9...) | 5e03246b81f451ffbc864b878377d0c98e884fb26282dd92b660c7e756d18b93 |

## Policy

- Channel numbers and group placement are playlist-specific and are intentionally not synchronized.
- Country is inferred only from dedicated country groups; generic genre groups are never treated as country evidence.
- Complete metadata does not guarantee EPG schedule coverage.

