# International Stream-Health Policy Correction — 11 December 2026

## Defect

The previous implementation contained a separate three-consecutive-inconclusive-day threshold that moved Primary/Backup rows to Review. That exceeded the owner's definitive-failure policy. Auth failures, rate limits, geo-blocks, access denials, network errors and other inconclusive results are not proof that a stream is dead.

## Correction

- Removed the inconclusive-to-Review threshold.
- Inconclusive results remain diagnostic and are recorded as `inconclusive-diagnostic-only`.
- They reset the definitive-failure streak to zero.
- They never move a Primary/Backup row to Review and never trigger removal.
- Only consecutive definitive failed days advance the three-day failure policy; a missed day or inconclusive result resets that streak.
- The independent three-day definitive-failure retirement rule and protected Review recovery logic remain unchanged.

## Regression coverage

The updated tests verify that three consecutive HTTP 403/inconclusive checks leave the stream in its original group, preserve the URL, do not mark it removed, and allow a later successful probe without a quarantine-recovery transition.

The next actual International Stream Health production run must regenerate `reports/international-stream-health.md` under this corrected rule. No existing playlist rows were changed by this policy patch.
