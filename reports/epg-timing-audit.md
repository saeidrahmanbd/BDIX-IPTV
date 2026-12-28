# EPG Timing Audit

Automatic corrections require four repeated title/duration matches, >=75% agreement, and corroboration from at least three distinct provider hosts. Separate country files or channel IDs on one host count as one vote; a host with conflicting times is excluded for that signature. Only plausible timezone displacements from 2 through 14 hours are applied; larger shifts are reported for manual review and left unchanged.

## Detected corrections


### Large source-offset proposals — manual review only

- **ETV Telugu** (ETVTelugu.in@HD): source ID ETV.TELUGU.in has a proposed +24-hour displacement from 8/10 independent programme signatures. This exceeds the plausible ±14-hour timezone limit; timestamps were **not changed**.

### Large source-offset proposals — manual review only

- **Gravitas Movies** (GravitasMovies.us): source ID GravitasMovies.us has a proposed -43.3333-hour displacement from 5/5 independent programme signatures. This exceeds the plausible ±14-hour timezone limit; timestamps were **not changed**.
- **Punjabi Shorts** (PunjabiShorts.in): source ID jtv3471 from https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/jiotv.xml shifted by +5.5 hours after repeated cross-source agreement.

Detected source-ID corrections: **1**
