# IPTV Playlist Structure Audit — 2026-11-30

## Scope
Current `main` snapshot carried into the repair branch `repair/playlist-clean-structure-20261130`. This audit covers playlist structure and metadata presence. Stream playback is not re-tested here.

## Structural results
- Total entries: **1,922**
- Active primary entries: **1,217**
- Present groups, in required order: Bangladesh → Indian Bangla → Indian Movies → Indian Music → Indian Entertainment → Pakistani → International → Documentary & Wildlife → Kids → Religious → Sports → Backup → Review
- Review queue entries: **65** (including 15 Indian Kids/Religious entries moved out of active groups; hidden from Xtream)
- Primary groups alphabetically sorted: **PASS**
- Duplicate stream URLs: **0**
- Remote logo URLs: **0** (all logo references remain local repository assets)
- Stream URL set: **unchanged** during this repair; no stream URLs added, removed, or rewritten.

Empty queue groups (New Channels and New Backups) are not emitted because they contain no entries. No placeholder channels were added.

## Remaining metadata work
- Active entries missing `tvg-country`: **82**. These remain blank where exact-ID, explicit-alias, or unique catalogue identity evidence is insufficient or ambiguous; no country was inferred from language or feed territory.
- Active entries missing `tvg-logo`: **61**. They are listed in `docs/logo-unresolved-20261130.csv`; no placeholder or invented artwork was added.
- Backup and Review metadata are not included in the active-entry missing counts.

## Changes in this repair
- Applied 21 additional unique catalogue-name aliases where the exact display name and single-country catalogue identity agreed; category/group consistency was checked where catalogue categories were available. Ambiguous and category-mismatched candidates remain blank. Existing country values were not overwritten.
- Moved 14 Indian Kids/Religious primary channels and the matching Disney Channel backup to Review, preserving every stream URL while enforcing the Indian genre exclusions.
- Preserved all 1,922 stream URLs, including alternate Backup streams.
- Sorted entries alphabetically within primary groups while retaining group order and keeping Backup/Review queues intact.
- Added the exact-ID country reconciliation script and its unit tests.

## Validation still required
Run repository CI and playlist-specific tests on this branch before merging. This report does not claim CI success or stream playback validation.
