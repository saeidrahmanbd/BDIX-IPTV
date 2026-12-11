# International Discovery Queue Reconciliation — 11 December 2026

## Findings

The 11 December International discovery publication was blocked by a pre-existing New Channels identity collision: **A1 (576p)** used the same stable `tvg-id` / `channel-id` as A1 rows already in Review. It was not a first-time channel identity.

The failed discovery report also identified New Backups candidates that had no represented identity in a non-queue group. The validator was correct to block those orphan backups. The discovery writer had a classification flaw: it indexed old New Channels/New Backups queue entries as if they were represented playlist identities. A candidate matching an old queue row could therefore be misrouted to New Backups, even though the independent publication validator excluded those queues from its represented-identity index.

## Corrections

1. Moved **A1 (576p)** from New Channels to Review, preserving its exact stream URL and other channel metadata. Added an explicit hold reason: `duplicate-identity-awaiting-stream-verification`. Its logo now uses the existing local asset `logos/a1-576p.png`.
2. Added `represented_and_queue_indexes()` to separate permanent/Backup/Review identities from already-staged discovery queue identities.
3. International discovery now:
   - Routes verified alternate streams to New Backups only when the identity is represented outside the two discovery queues.
   - Rejects candidates that duplicate an existing New Channels/New Backups queue identity instead of treating that queue row as authority for another backup.
   - Continues to allow a same-run alternate to match a newly staged New Channels identity.
4. Added a regression test covering Review/Backup identities versus old queue-only identities.

## Safety

- No International stream URL was deleted or replaced.
- No existing row was automatically promoted.
- The validator's orphan-backup gate was not weakened.
- The existing permanent International category order remains unchanged.
- El Sol Network TV and KpopTV Play remain in Review; this correction does not fabricate a verified alternate or promote them.

## Verification still required

The updated discovery and validator regression suite must pass in GitHub Actions before this change is merged. A fresh International discovery run must then confirm that old queue-only identities are rejected as duplicates and that only verified alternate streams enter New Backups.
