# Credential Route Quarantine and Audit Alignment — 2026-12-01

## Finding

The maintenance workflow already runs `quarantine_credential_streams.py`, which moves signed-token and Xtream-style credential routes from active/Backup groups to `Review` and clears their channel numbers. The subsequent protected-review restoration step was undoing those migrations because it only recognized a small hard-coded URL allowlist. The audit then blocked all 26 routes even when the quarantine step had moved them to Review.

## Correction

- Sensitive URLs classified by `stream_credential_policy.py` are now authorized to move from a primary group or Backup into Review.
- The authorization is based on the URL's credential/signature pattern and destination group; raw token or credential values are not copied into an allowlist.
- Backup-to-Review credential quarantine is now retained by the restoration step.
- The audit continues to list and redact all sensitive URLs, but blocks publication only when a signed/credential route remains outside Review.
- Static `token=scn` route selectors remain excluded from the sensitive classification.

## Expected maintenance result

The current safety artifact found 10 signed-token URLs and 16 Xtream-style credential paths. After quarantine, the audit should report **26 sensitive routes quarantined in Review** and **0 sensitive routes remaining outside Review**. The raw values remain redacted from reports.

## Security note

Review removes these routes from active/Xtream playback groups; it does not erase their prior public Git history. If any embedded account credentials are live and private, rotate them at the provider. No credential values are reproduced in this report.
