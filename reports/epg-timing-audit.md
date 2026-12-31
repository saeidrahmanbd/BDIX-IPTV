# EPG Timing Audit

Automatic corrections require four repeated title/duration matches, >=75% agreement, and corroboration from at least three distinct provider hosts. Separate country files or channel IDs on one host count as one vote; a host with conflicting times is excluded for that signature. Only plausible timezone displacements from 2 through 14 hours are applied; larger shifts are reported for manual review and left unchanged.

## Detected corrections


### Large source-offset proposals — manual review only

- **DD Girnar** (DDGirnar.in@SD): source ID 714 has a proposed -24-hour displacement from 8/9 independent programme signatures. This exceeds the plausible ±14-hour timezone limit; timestamps were **not changed**.

### Large source-offset proposals — manual review only

- **DD Saptagiri** (DDSaptagiri.in@SD): source ID 706 has a proposed -24-hour displacement from 4/4 independent programme signatures. This exceeds the plausible ±14-hour timezone limit; timestamps were **not changed**.

### Large source-offset proposals — manual review only

- **DD Tamil** (DDTamil.in@SD): source ID DDTAMIL.in has a proposed +24-hour displacement from 14/15 independent programme signatures. This exceeds the plausible ±14-hour timezone limit; timestamps were **not changed**.
- No source offsets met the strict automatic-correction threshold.

Detected source-ID corrections: **0**
