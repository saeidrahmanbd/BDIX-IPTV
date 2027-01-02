# EPG Timing Audit

Automatic corrections require four repeated title/duration matches, >=75% agreement, and corroboration from at least three distinct provider hosts. Separate country files or channel IDs on one host count as one vote; a host with conflicting times is excluded for that signature. Only plausible timezone displacements from 2 through 14 hours are applied; larger shifts are reported for manual review and left unchanged.

## Detected corrections


### Large source-offset proposals — manual review only

- **NH BollyRaga** (NHBollyRaga.in): source ID IN460001373 has a proposed +32.1667-hour displacement from 4/4 independent programme signatures. This exceeds the plausible ±14-hour timezone limit; timestamps were **not changed**.
- **Punjabi Shorts** (PunjabiShorts.in): source ID SWIFTTV_LIVECHANNEL_308 from https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/airtel.xml shifted by -5.5 hours after repeated cross-source agreement.

Detected source-ID corrections: **1**
