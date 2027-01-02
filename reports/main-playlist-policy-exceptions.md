# Main playlist: owner-controlled legacy exceptions

Last reviewed: 2027-01-02

This report records current-state exceptions that must remain visible to CI and reviewers without authorizing automatic playlist migration.

## India category policy exception: ZB Cartoon

- Playlist: `IPTV-Playlist.m3u`
- Channel identity: `ZBCartoon.in`
- Display name: `ZB Cartoon`
- Current group: `Kids`
- Country: `IN`
- Status: existing owner-curated primary row
- Policy status: India Kids is not eligible for new discovery under the current Main playlist policy.
- Handling: preserve the current primary row, channel number, group, relative order, local logo and stream URL. Discovery must continue to reject new Indian Kids candidates. Any decision to move or remove this existing row requires explicit owner approval.

This is a grandfathered data exception, not a relaxation of the India discovery allowlist.

## Legacy Backup metadata and identity debt

The following existing Backup rows are owner-controlled and are not automatically deleted, promoted, renumbered or regrouped merely because their metadata or identity relationship is unresolved:

- BTV Chattogram alternate(s): verify exact stream identity and display metadata before reconciliation.
- Punjabi Music alternate: verify exact channel identity and primary relationship.
- Punjabi TV alternates: each URL is a separate candidate and must be assessed independently.
- Sananda TV alternates: preserve each distinct endpoint and identity. In particular, do not merge Sananda New TV, Sananda TV and the legacy custom Sananda endpoints by name alone.
- Legacy numbered Backup rows remain unchanged until an owner-approved migration is recorded.

## Guard contract

- Existing stream URLs, groups, assigned channel numbers and relative order remain immutable.
- Only blank primary channel numbers may be filled sequentially after the current maximum in existing row order.
- Backup, Review, New Channels and New Backups remain outside the primary numbering sequence.
- Automated stream health is diagnostic for Main playlist rows and does not authorize deletion or URL replacement.
- Discovery policy changes affect only new candidates and mutable discovery queues. They do not silently rewrite existing owner-curated channels.
