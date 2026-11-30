# Orphan Backup review — 2026-11-30

Definition used: a Backup entry none of whose `tvg-id`/`channel-id` values
matches a primary entry (same rule as `scripts/pre_publish_gate.py`).

The gate counts **11** orphans on this playlist. The earlier audit reported
10. The difference is not explained by the code I read, and it is recorded
here rather than resolved by guessing.

Decision for all 11: **keep in Backup**. No orphan met the promotion bar
(a confirmed missing primary channel, not a regional edition or alternate).

| Line | Backup ID | Name | Country | Decision | Reason |
|---|---|---|---|---|---|
| 2574 | amarbangla.bd | Amar Bangla | BD | Keep | Primary "Amar Bangla" exists as AamarBangla.in (Indian Bangla). Same name, different country identity; owner must decide. |
| 2684 | (none) | Bein Sports | — | Keep | No ID at all; identity cannot be verified. |
| 2718 | custom.bhichannelbackup | BHI Channel | IN | Keep | Alternate of primary BHI.Channel.in (same name); not a missing channel. |
| 3000 | ESPN2.ar | ESPN 2 | AR | Keep | Argentina edition of ESPN 2; primary ESPN2.us@HD is a different edition. |
| 3286 | MyTimeMovieNetworkEast.us | MyTime Movie Network Brazil | US | Keep | Name says Brazil, ID says US; primary MyTimeMovieNetwork.br exists. Conflicting identity. |
| 3346 | PeaceTVBangla.in | Peace TV Bangla | IN | Keep | Regional edition; primary PeaceTVBangla.ae is in Religious. |
| 3350 | PeaceTVEnglish.in | Peace TV English | IN | Keep | Regional edition; primary PeaceTVEnglish.ae is in Religious. |
| 3352 | PeaceTVUrdu.in | Peace TV Urdu | IN | Keep | Regional edition; primary PeaceTVUrdu.ae@SD is in Religious. |
| 3460 | RedBullTV.at@EUMENA | Red Bull TV | AT | Keep | Regional edition; primary custom.redbulltv is in Sports. |
| 3522 | SetantaSport.sports | Setanta Sports+ 2 | (none) | Keep | No country; name variant of primary Setanta Sports 2. Identity uncertain. |
| 3640 | TNTSportsPremium.cl@ArgentinaHD | TNT Sports Premium | CL | Keep | Regional edition; primary custom.tntsportspremium is in Sports. |

No stream URL was changed or removed.
