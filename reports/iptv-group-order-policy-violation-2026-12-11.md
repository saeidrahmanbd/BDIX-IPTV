# IPTV Group-Order Policy Violation and Correction — 11 December 2026

## Finding

A fresh inspection of the current main-branch `IPTV-Playlist.m3u` found that the physical group sequence had drifted from `config/iptv-group-order.json`: **Review appeared before New Channels**. The New Backups group had no entries and was therefore absent from the M3U's non-empty group sequence.

This contradicted the permanent owner-approved order:

`Bangladesh → Indian Bangla → Indian Movies → Indian Music → Indian Entertainment → Pakistani → Sports → International → Documentaries → Kids → Religious → Backup → New Channels → New Backups → Review`

## Correction in PR #588

The branch restores the configured order for all non-empty groups:

`Bangladesh → Indian Bangla → Indian Movies → Indian Music → Indian Entertainment → Pakistani → Sports → International → Documentaries → Kids → Religious → Backup → New Channels → Review`

New Backups remains an empty configured group and is not represented by a fabricated M3U row.

Five ineligible discovery candidates were assigned to Review. Four eligible candidates remain in New Channels. Existing rows within each group retain their relative order; no stream URL, channel number or row was deleted.

This is an explicit, reviewable correction in PR #588, not an automatic workflow reorganization. The independent group-order validator remains in place to block future drift.
