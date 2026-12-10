# IPTV-Playlist.m3u owner curation — 2026-12-10

## Baseline
- Source: `IPTV-Playlist.m3u`, main branch blob `2e6dfb63279d7d34cccb6bc4be42ef11e3c779dd`.
- Entries: 1,636 across the 15 configured category groups.
- Pending manual queues: 10 New Channels and 7 New Backups.
- Orphan Backup identities: 20.
- Existing group-block order already matched the canonical registry.

## Curation
- Promoted all 10 New Channels to their reviewed primary groups.
- Of the 7 New Backups, promoted the unpaired Balle Balle identity to Indian Music and moved the six represented alternate feeds to Backup.
- Promoted one feed for each of 20 orphan Bangladesh identities; retained every additional alternate feed in Backup.
- Removed resolution/status/country suffixes from candidate display names and normalized tvg-name, channel-id, tvg-country, tvg-language and tvg-chno.
- Assigned primary channel numbers 1024–1054.
- Preserved the original 1,636 stream URL occurrences without deleting or replacing any endpoint.
- Preserved the canonical group-block order; New Channels and New Backups are now empty.

## Verification
- All 1,636 original URLs are present exactly once.
- No duplicate stream URLs or channel numbers.
- Every group is contiguous and appears in canonical order.
- Every promoted primary has tvg-id, tvg-name, tvg-logo, tvg-chno, channel-id, tvg-country, tvg-language and group-title.
- All six represented New Backups rows are unnumbered in Backup; Balle Balle is numbered as a primary.
- The religious entries promoted or checked (Channel WIN, FGN Channel and Amozhgary TV) have positive Islamic programming evidence. Salam Bangla was moved from `Religious` to `Review` pending positive Islamic-programming verification; no unverified religious channel remains in the primary religious block.
- This was a metadata/group curation, not a live stream health test. No stream endpoint was probed or rewritten.

