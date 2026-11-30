# IPTV Playlist Audit

Generated: **2026-11-30**
Source playlist Git blob SHA: `47adb62fc49bd089c510f9d451976b375d597df4`

Non-destructive audit of the live `IPTV-Playlist.m3u` on `main`. This report supersedes earlier snapshots whose counts predate the November 30 repairs. Stream playback was not retested.

## Summary

| Check | Result |
|---|---:|
| Playlist entries | 1,922 |
| Primary entries | 1,229 |
| Backup alternatives | 640 |
| Review entries | 53 |
| Unique channel IDs | 1,272 |
| IDs with multiple streams | 331 |
| Duplicate stream URLs | 0 |
| Duplicate primary IDs | 0 |
| Duplicate primary channel numbers | 0 |
| Orphan Backup identities | 0 |
| Malformed EXTINF entries | 0 |
| Primary entries missing channel IDs | 0 |
| Primary entries missing channel numbers | 0 |
| Primary entries missing language | 0 |
| Primary entries missing country | 82 |
| Primary entries missing local logo | 61 |
| Invalid `tvg-country="UK"` values | 0 |

## Primary Metadata Completeness

| Group | Primary entries | Missing country | Missing local logo |
|---|---:|---:|---:|
| Bangladesh | 73 | 0 | 0 |
| Indian Bangla | 37 | 0 | 1 |
| Indian Movies | 75 | 0 | 3 |
| Indian Music | 70 | 0 | 2 |
| Indian Entertainment | 179 | 0 | 1 |
| Pakistani | 34 | 0 | 1 |
| International | 312 | 40 | 23 |
| Documentary & Wildlife | 59 | 2 | 1 |
| Kids | 38 | 0 | 1 |
| Religious | 55 | 2 | 7 |
| Sports | 297 | 38 | 21 |
| **Total** | **1,229** | **82** | **61** |

## Policy and structure

- Group order is canonical and contiguous: Bangladesh → Indian Bangla → Indian Movies → Indian Music → Indian Entertainment → Pakistani → International → Documentary & Wildlife → Kids → Religious → Sports → Backup → Review.
- New Channels and New Backups are empty and therefore not emitted.
- Review remains excluded from Xtream view.
- Indian Kids and Sports are allowed in the curated playlist; Indian Religious remains in Review.
- Backup entries are retained as alternate sources; every Backup identity now has a corresponding primary identity.
- All repairs preserved the exact stream URL set.

## Remaining work

- The 82 country fields and 61 local logo references listed above remain unresolved where reliable exact identity/artwork evidence was not available. No country or logo was guessed.
- Continue targeted source research for those entries; do not treat missing metadata as a reason to delete a working stream.
- Playback and time-expiry validation are separate from this metadata/structure audit.
