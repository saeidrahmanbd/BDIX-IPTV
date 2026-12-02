# Contributing to BDIX-IPTV

Thanks for helping improve the project.

## Before changing playlists

- Preserve each playlist’s own `#PLAYLIST-STUDIO-CATEGORIES` registry. For `IPTV-Playlist.m3u`, the permanent group order and exact titles are: Bangladesh → Indian Bangla → Indian Movies → Indian Music → Indian Entertainment → Pakistani → Sports → International → Documentaries → Kids → Religious → Backup → New Channels → New Backups → Review. `New Channels` and `New Backups` remain in the registry even when empty.
- `International-Playlist.m3u` has a separate, independent permanent group order. Never copy the Master Playlist order into it or let either playlist inherit the other playlist’s category registry. Its automation must place new eligible primary channels directly into permanent country/category groups and represented-identity alternates into `Backup`; it must never create `New Channels` or `New Backups`.
- For `IPTV-Playlist.m3u`, automation may repair metadata and authentic local logos, improve EPG mappings and stage eligible discoveries in `New Channels` / `New Backups`. It must never delete/replace an existing stream or make unapproved group/number/order changes. Exact owner-approved Backup orphan promotions and duplicate-feed moves to Backup are allowed only through the explicit migration rules in `scripts/restore_protected_review.py`; discovery and Review rows are never promoted automatically.
- For `International-Playlist.m3u`, automation has full policy-based authority to add, filter, delete, move, migrate, deduplicate and reorganize channel rows, including backup reconciliation.
- Do not remove Backup or review-queue entries from the main IPTV playlist solely because an automated health check failed.
- Keep `New Channels` and `New Backups` populated only for the Master Playlist’s manual-review workflow. The International Playlist must not use these queues.
- Use local repository logos only in published playlists.
- Follow the regional discovery policy: Bangladesh and Pakistan retain their established country rules. In IPTV-Playlist.m3u, India excludes News, Kids, Education, Knowledge, Business/Finance and all Religious channels; Sports remain eligible. These six Indian exclusions are specific to IPTV-Playlist.m3u and must not be applied to International-Playlist.m3u. Preserve the International playlist’s separate country and genre rules.
- Avoid duplicate stream URLs.
- Keep channel identity, country, language, group, and display-name metadata consistent.
- Treat signed, tokenized, session-specific, and rendition-only URLs as review items rather than proof of independent redundancy.

## Automation changes

See [Playlist Automation Policy](PLAYLIST-AUTOMATION-POLICY.md) for the mandatory per-playlist permission boundary.

When modifying a workflow or script:

1. Verify every referenced script or file exists.
2. Keep main-branch playlist writers on the shared `iptv-playlist-main-writer-v5` concurrency group.
3. Run the relevant tests and pre-publish gate.
4. Update documentation when policy or category behavior changes.
5. Do not commit credentials, API keys, private tokens, or session URLs.

## Pull requests

Describe the affected playlist, workflow, or report and explain any intentional metadata or stream changes. For generated reports, update the generating script rather than hand-editing a value that will immediately be regenerated.
