# Bangladesh EPG Source Audit

Generated: **2026-11-30T18:35:12+00:00**

- Active Bangladesh playlist identities: **90**
- Identities with a retained source mapping: **6**
- Identities with usable current/future schedules: **4**
- Identities without a source mapping: **84**

This report distinguishes a feed's overall channel count from an exact/explicit match to a Bangladesh playlist identity. Source availability alone does not count as Bangladesh coverage.
Scope note: the Bangladesh denominator includes active rows whose group-title is Bangladesh OR whose tvg-id has a .bd country suffix, even when that row is currently placed in another group. The Bangladesh row in reports/epg-coverage.md is grouped strictly by group-title, so its denominator can differ; the two figures measure different scopes.

## Sources matched to Bangladesh playlist identities

| Source label | Matched Bangladesh IDs | IDs with usable current/future schedules | Source health | Error / note |
|---|---:|---:|---|---|
| https://raw.githubusercontent.com/jasonramg/iptv-epg/main/epg/jiotv.xml | 1 | 1 | OK | - |
| iptv-org/epg (targeted build-time guide) | 2 | 2 | OK | - |
| Maasranga official weekly grid (undated) | 1 | 1 | OK | - |

## Bangladesh-relevant source health

| Status | Source | Source channel IDs | Source IDs with current/future programmes | Eligible programme rows | Error / note |
|---|---|---:|---:|---:|---|
| FAILED | RTV official daily schedule (Bangladesh) | 0 | 0 | 0 | Could not obtain a current official RTV schedule over verified HTTPS (rtvbd.tv/schedule.php: URLError: [SSL: CERTIFICATE_VERIFY_FAILED] certificate verify failed: self-signed certificate in certificate chain (_ssl.c:1011 |
| FAILED | https://migrate.btvlive.gov.bd/channel/BTV | 0 | 0 | 0 | BTV official guide produced fewer than 8 explicit current/future programme slots; the page markup or schedule may have changed. |
| FAILED | M3U4U XMLTV (private Actions secret) | 0 | 0 | 0 | details suppressed for private source |

## Unmapped Bangladesh identities

| Channel | Playlist tvg-id | Mapping status |
|---|---|---|
| Amar Bangla | amarbangla.bd | NO_GUIDE_HIT |
| Ananda TV | AnandaTV.bd | NO_GUIDE_HIT |
| Asian TV | AsianTV.bd | NO_GUIDE_HIT |
| ATN Bangla | ATNBangla.bd | NO_GUIDE_HIT |
| ATN Music | ATNMusic.bd@SD | NO_GUIDE_HIT |
| ATN News | ATNNews.bd | NO_GUIDE_HIT |
| ATV USA | ATVUSA.us@SD | NO_GUIDE_HIT |
| Bangla TV | BanglaTV.bd | NO_GUIDE_HIT |
| Bangla TV | bangla_tv_hd | NO_GUIDE_HIT |
| Bangla Vision | BanglaVision.bd | NO_GUIDE_HIT |
| Banglar Kontho 24 | BanglarKontho24.bd@SD | NO_GUIDE_HIT |
| Bijoy TV | BijoyTV.bd | NO_GUIDE_HIT |
| Biswa Bangla 24 | BiswaBangla24.us@SD | NO_GUIDE_HIT |
| Boishakhi TV | BoishakhiTV.bd | NO_GUIDE_HIT |
| BTV Chattogram | BTVChattogram.bd | NO_GUIDE_HIT |
| Channel 1 | Channel1.bd | NO_GUIDE_HIT |
| Channel 16 | Channel16.bd | NO_GUIDE_HIT |
| Channel 24 | Channel24.bd | NO_GUIDE_HIT |
| Channel 52 | Channel52.bd | NO_GUIDE_HIT |
| Channel 9 | Channel9.bd | NO_GUIDE_HIT |
| Channel Europe | ChannelEurope.uk | NO_GUIDE_HIT |
| Channel I | ChannelI.bd | NO_GUIDE_HIT |
| Channel S | ChannelS.bd | NO_GUIDE_HIT |
| Channel S | ChannelS.bd@SD | NO_GUIDE_HIT |
| Channel S UK | ChannelS.uk@679aa9 | NO_GUIDE_HIT |
| Community TV | CommunityTV.us@SD | NO_GUIDE_HIT |
| DBC News | DBCNews.bd | NO_GUIDE_HIT |
| Deepto TV | DeeptoTV.bd | NO_GUIDE_HIT |
| Desh Bangla TV | DeshBanglaTV.bd@SD | NO_GUIDE_HIT |
| Desh TV | DeshTV.bd | NO_GUIDE_HIT |
| Deshe Bideshe | DesheBideshe.ca | NO_GUIDE_HIT |
| Deshi TV | DeshiTV.ca@SD | NO_GUIDE_HIT |
| Deshi TV Bangla | custom.deshitvbangla | NO_GUIDE_HIT |
| Doyel TV | DoyelTV.ca@SD | NO_GUIDE_HIT |
| DTV USA | DTVUSA.us@SD | NO_GUIDE_HIT |
| Duronto TV | DurontoTV.bd | NO_GUIDE_HIT |
| Duronto TV | DurontoTV.bd@SD | NO_GUIDE_HIT |
| Ekattor TV | EkattorTV.bd | NO_GUIDE_HIT |
| Ekhon TV | EkhonTV.bd | NO_GUIDE_HIT |
| Ekushey TV | EkusheyTV.bd | NO_GUIDE_HIT |
| Enter TV | EnterTV.bd | NO_GUIDE_HIT |
| G Series Drama | GSeriesDrama.bd | NO_GUIDE_HIT |
| G TV | GaziTV.bd | NO_GUIDE_HIT |
| GAZI TV | GaziTV.bd@SD | NO_GUIDE_HIT |
| Global TV | GlobalTV.bd | NO_GUIDE_HIT |
| Independent TV | IndependentTV.bd | NO_GUIDE_HIT |
| Islamic TV | IslamicTV.bd | NO_GUIDE_HIT |
| JA TV | JATV.bd | NO_GUIDE_HIT |
| Jago News 24 | JagoNews24.bd | NO_GUIDE_HIT |
| Jalsha Bangla BD | JalshaBanglaBD.bd | NO_GUIDE_HIT |
| Jamuna TV | JamunaTV.bd | NO_GUIDE_HIT |
| Madani Channel Bangla | MadaniChannelBangla.bd@SD | NO_GUIDE_HIT |
| Matribhumi TV | MatribhumiTV.bd | NO_GUIDE_HIT |
| ME TV | METV.bd | NO_GUIDE_HIT |
| Medina Live | MedinaLive.bd | NO_GUIDE_HIT |
| Mohona TV | MohonaTV.bd | NO_GUIDE_HIT |
| Movie Bangla | MovieBangla.bd | NO_GUIDE_HIT |
| MUSIC BANGLA | MUSICBANGLA | NO_GUIDE_HIT |
| Music Bangla | MusicBangla.bd@SD | NO_GUIDE_HIT |
| My TV | MyTV.bd | NO_GUIDE_HIT |
| Nagorik TV | NagorikTV.bd | NO_GUIDE_HIT |
| NEWS 21 BANGLA | custom.bdix.news21-bangla | NO_GUIDE_HIT |
| News 21 Bangla TV | News21BanglaTV.bd@SD | NO_GUIDE_HIT |
| News 24 | News24.bd | NO_GUIDE_HIT |
| Nexus TV | NexusTV.bd | NO_GUIDE_HIT |
| Nexus TV | NexusTV.bd@SD | NO_GUIDE_HIT |
| NK TV Bangla | NK TV Bangla | NO_GUIDE_HIT |
| NRB | custom.bdix.nrb-hd | NO_GUIDE_HIT |
| NRB TV | NRBTV.ca | NO_GUIDE_HIT |
| NTV | NTV-IN | NO_GUIDE_HIT |
| NTV | NTV.bd | NO_GUIDE_HIT |
| Probashi TV | ProbashiTV.bd | NO_GUIDE_HIT |
| Rajdhani TV | RajdhaniTV.bd | NO_GUIDE_HIT |
| Rajdhani TV | RajdhaniTV.bd@SD | NO_GUIDE_HIT |
| SA TV | SATV.bd | NO_GUIDE_HIT |
| Shikor TV Canada | custom.shikortvcanada | NO_GUIDE_HIT |
| Somoy TV | SomoyNewsTV.bd | NO_GUIDE_HIT |
| SRK | SRK.bd | NO_GUIDE_HIT |
| SRK TV | SRKTV.bd | NO_GUIDE_HIT |
| T Sports | TSports.bd | NO_GUIDE_HIT |
| TBN 24 USA | bd.tbn.24.usa.bd | NO_GUIDE_HIT |
| Thikana TV | ThikanaTV.us | NO_GUIDE_HIT |
| Time Television | TimeTelevision.us | NO_GUIDE_HIT |
| Vision 24 | vision.24.bd | NO_GUIDE_HIT |

## Matching and source notes

- Domestic Bangladesh channels use exact playlist IDs or explicit aliases only; no fuzzy match to Indian/foreign channels is accepted.
- The official RTV schedule adapter is monitored here; TLS or parsing failures contribute zero coverage until the source can be fetched securely.
- M3U4U is included only when the optional M3U4U_XMLTV_URL GitHub Actions secret is configured. Its URL and request details are suppressed in reports.
- EPG.PW is not fetched into the public build because its current published terms prohibit copying, retransmission, and derivative works. This is a source-specific upstream restriction, not a repository source-register gate.

