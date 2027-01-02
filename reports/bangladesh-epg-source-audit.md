# Bangladesh EPG Source Audit

Generated: **2027-01-02T01:21:23+00:00**

- Active Bangladesh playlist identities: **66**
- Identities with a retained source mapping: **5**
- Identities with usable current/future schedules: **4**
- Identities without a source mapping: **61**

This report distinguishes a feed's overall channel count from an exact/explicit match to a Bangladesh playlist identity. Source availability alone does not count as Bangladesh coverage.
Scope note: the Bangladesh denominator includes active rows whose group-title is Bangladesh OR whose tvg-id has a .bd country suffix, even when that row is currently placed in another group. The Bangladesh row in reports/epg-coverage.md is grouped strictly by group-title, so its denominator can differ; the two figures measure different scopes.

## Sources matched to Bangladesh playlist identities

| Source label | Matched Bangladesh IDs | IDs with usable current/future schedules | Source health | Error / note |
|---|---:|---:|---|---|
| iptv-org/epg (targeted build-time guide) | 2 | 2 | OK | - |
| Maasranga official weekly grid (undated) | 1 | 1 | OK | - |
| RTV official daily schedule (Bangladesh) | 1 | 1 | OK | - |

## Bangladesh-relevant source health

| Status | Source | Source channel IDs | Source IDs with current/future programmes | Eligible programme rows | Error / note |
|---|---|---:|---:|---:|---|
| NO_PROGRAMMES | FreeEPG Global-Lite XMLTV (Bangladesh exact-ID discovery) | 355 | 0 | 0 | - |
| OK | RTV official daily schedule (Bangladesh) | 1 | 1 | 11 | - |
| FAILED | https://migrate.btvlive.gov.bd/channel/BTV | 0 | 0 | 0 | BTV official programme guide contained no programme cards |
| FAILED | M3U4U XMLTV (private Actions secret) | 0 | 0 | 0 | HTTPError HTTP 404 |

## Unmapped Bangladesh identities

| Channel | Playlist tvg-id | Mapping status |
|---|---|---|
| Ananda TV | AnandaTV.bd | NO_GUIDE_HIT |
| Asian TV | AsianTV.bd | NO_GUIDE_HIT |
| ATN Bangla | ATNBangla.bd | NO_GUIDE_HIT |
| Ayna TV | AynaTV.bd@SD | NO_GUIDE_HIT |
| Bangla TV | BanglaTV.bd | NO_GUIDE_HIT |
| Banglar Kontho 24 | BanglarKontho24.bd@SD | NO_GUIDE_HIT |
| Bijoy TV | BijoyTV.bd | NO_GUIDE_HIT |
| Boishakhi TV | BoishakhiTV.bd | NO_GUIDE_HIT |
| BTV Chattogram | BTVChattogram.bd | NO_GUIDE_HIT |
| Channel 1 | Channel1.bd | NO_GUIDE_HIT |
| Channel 52 | Channel52.bd | NO_GUIDE_HIT |
| Channel 9 | Channel9.bd | NO_GUIDE_HIT |
| Channel Europe | ChannelEurope.uk | NO_GUIDE_HIT |
| Channel I | ChannelI.bd | NO_GUIDE_HIT |
| Channel S | ChannelS.bd@SD | NO_GUIDE_HIT |
| Channel S UK | ChannelS.uk@679aa9 | NO_GUIDE_HIT |
| Community TV | CommunityTV.us@SD | NO_GUIDE_HIT |
| DBC News | DBCNews.bd | NO_GUIDE_HIT |
| Deepto TV | DeeptoTV.bd | NO_GUIDE_HIT |
| Desh Bangla TV | DeshBanglaTV.bd@SD | NO_GUIDE_HIT |
| Desh TV | DeshTV.bd | NO_GUIDE_HIT |
| Deshe Bideshe | DesheBideshe.ca | NO_GUIDE_HIT |
| Deshi TV | DeshiTV.ca@SD | NO_GUIDE_HIT |
| Doyel TV | DoyelTV.ca@SD | NO_GUIDE_HIT |
| DTV USA | DTVUSA.us@SD | NO_GUIDE_HIT |
| Ekattor TV | EkattorTV.bd | NO_GUIDE_HIT |
| Ekhon TV | EkhonTV.bd | NO_GUIDE_HIT |
| Ekushey TV | EkusheyTV.bd | NO_GUIDE_HIT |
| G Series Drama | GSeriesDrama.bd | NO_GUIDE_HIT |
| G TV | GaziTV.bd | NO_GUIDE_HIT |
| Global TV | GlobalTV.bd | NO_GUIDE_HIT |
| Independent TV | IndependentTV.bd | NO_GUIDE_HIT |
| iON TV UK | IONTV.uk@SD | NO_GUIDE_HIT |
| Islamic TV | IslamicTV.bd | NO_GUIDE_HIT |
| Jago News 24 | JagoNews24.bd | NO_GUIDE_HIT |
| Jalsha Bangla BD | JalshaBanglaBD.bd | NO_GUIDE_HIT |
| Jamuna TV | JamunaTV.bd | NO_GUIDE_HIT |
| Jonmo Bhumi TV | JonmoBhumiTV.bd@SD | NO_GUIDE_HIT |
| Madani Channel Bangla | MadaniChannelBangla.bd@SD | NO_GUIDE_HIT |
| Medina Live | MedinaLive.bd | NO_GUIDE_HIT |
| Mohona TV | MohonaTV.bd | NO_GUIDE_HIT |
| Movie Bangla | MovieBangla.bd | NO_GUIDE_HIT |
| Music Bangla | MusicBangla.bd@SD | NO_GUIDE_HIT |
| My TV | MyTV.bd | NO_GUIDE_HIT |
| Nagorik HD | NagorikTV.bd | NO_GUIDE_HIT |
| News 21 Bangla | News21BanglaTV.bd@SD | NO_GUIDE_HIT |
| News 24 | News24.bd | NO_GUIDE_HIT |
| Nexus TV | NexusTV.bd | NO_GUIDE_HIT |
| NRB TV | NRBTV.ca | NO_GUIDE_HIT |
| Probashi TV | ProbashiTV.bd | NO_GUIDE_HIT |
| Rajdhani TV | RajdhaniTV.bd | NO_GUIDE_HIT |
| SA TV | SATV.bd | NO_GUIDE_HIT |
| Sangsad TV | SangsadTV.bd | NO_GUIDE_HIT |
| Shikor TV Canada | custom.shikortvcanada | NO_GUIDE_HIT |
| Somoy TV | SomoyNewsTV.bd | NO_GUIDE_HIT |
| SRK | SRK.bd | NO_GUIDE_HIT |
| T Sports | TSports.bd | NO_GUIDE_HIT |
| TBN 24 USA | bd.tbn.24.usa.bd | NO_GUIDE_HIT |
| Thikana TV | ThikanaTV.us | NO_GUIDE_HIT |
| Time Television | timetelevision.bd | NO_GUIDE_HIT |
| Vision 24 | vision.24.bd | NO_GUIDE_HIT |

## Matching and source notes

- Domestic Bangladesh channels use exact playlist IDs or explicit aliases only; no fuzzy match to Indian/foreign channels is accepted.
- The official RTV schedule adapter is monitored here; TLS or parsing failures contribute zero coverage until the source can be fetched securely.
- M3U4U is included only when the optional M3U4U_XMLTV_URL GitHub Actions secret is configured. Its URL and request details are suppressed in reports.
- EPG.PW is not fetched into the public build because its current published terms prohibit copying, retransmission, and derivative works. This is a source-specific upstream restriction, not a repository source-register gate.



## Additional official schedule lead (rights review only)

Reviewed: **2027-01-02**

| Broadcaster | Exact playlist identity | Official page | Schedule evidence | Redistribution status | Public XMLTV action |
|---|---|---|---|---|---|
| Deepto TV | `DeeptoTV.bd` | https://deepto.tv/ | Official site displays a weekly programme grid with titles and explicit time ranges. | **REVIEW_REQUIRED** — no explicit right to reproduce, transform or redistribute the schedule in a public XMLTV guide was established. | Do not add an active source adapter or mapping until written permission or a suitable licence is verified. |

The Deepto TV identity is present in the active Main playlist, and this is an exact broadcaster/channel match rather than a fuzzy match. The schedule is useful for source research, but public visibility is not a redistribution licence. This review entry therefore does **not** increase the mapped-channel or programme-coverage counts.

## Next rights-safe actions

- Request written permission from the broadcaster to reproduce programme titles, start/stop times and schedule updates in the public XMLTV guide.
- Once permission is recorded, implement a source adapter that parses explicit dated programme times, applies the broadcaster's timezone, and rejects stale/undated slots.
- Keep the existing NO_GUIDE_HIT status until both the rights gate and the live data validation pass.
