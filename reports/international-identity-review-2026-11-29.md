# International Playlist Identity and Logo Review — 2026-11-29

## Verified metadata and artwork sources

| Current playlist identity | Finding | Action |
|---|---|---|
| cine.box (cinebox.bg@SD) | The Bulgarian media-regulator record identifies the service as renamed to **Arena Life** effective 2025-11-01. Vivacom's current channel lineup also lists Arena Life. | The metadata backfill now changes the display/tvg-name to **Arena Life** while retaining cinebox.bg@SD for EPG continuity. The official Vivacom logo asset is configured for local download. |
| Tarab | The MBC Shahid channel page and MBC's channel-logo asset provide an exact broadcaster source. | An official MBC logo source is configured with a Shahid referer; the next logo-repair run will attempt to download and localize it. |

Sources:
- Bulgarian media-regulator record: https://sem.kakdevelopment.com/linear_reg_docs.php?cat=1&id=428
- Vivacom channel lineup: https://www.vivacom.bg/bg/residential/television/channels
- Arena Life official logo: https://www.vivacom.bg/upload/editor/Arena/arena-life-vivacom.png
- MBC Shahid Tarab page: https://shahid.mbc.net/en/livestream/tarab/livechannel-49922763510387
- MBC Tarab logo asset: https://assets.mbcmood.com/channels/1738059679TARAB_Logo.png

## Ambiguous identities held for manual review

| Playlist identity | Evidence | Decision |
|---|---|---|
| Persiana Vibe (PersianaVibe.fr@HD) | The playlist endpoint uses raphls.persiana.live, which is associated with the older Persiana Rap feed. Satellite listings report that Persiana Rap was replaced by Persiana Beats on 2026-11-26. That does not prove the current HLS endpoint has been repointed, and the current metadata says Persiana Vibe. | Keep the stream URL unchanged and move the row to Review. Do not guess between Persiana Vibe, Persiana Rap, and Persiana Beats; leave the logo blank until the broadcaster confirms the identity. |
| DanceTV Algorhythm (DanceTVAlgorhythm.ee@SD) | The current official DanceTV channel lineup does not list Algorhythm. The older direct artwork URL configured in the repository returns 404. | Move to Review; do not substitute a generic DanceTV logo or rename it to a different DanceTV service without confirmation. |
| Asia Flix TV, Bigscreen TV, Sine Plus | These use custom channel identities and an iTunerworldwide worker endpoint. No official broadcaster identity or exact official artwork was established. Their genre metadata is also insufficient to confirm Movies/Music eligibility. | Keep in Review under the non-Bangladesh/India/Pakistan Movies/Music-only rule; do not assign generated or guessed logos. |
| Chikitoonz (Peru) | The current primary group is Kids, which is outside the allowed genre set for countries other than Bangladesh, India and Pakistan. | Keep in Review; no logo work until eligibility is resolved. |
| Al Sunnah TV (Saudi Arabia) | The current primary group is Religious, which is outside the allowed genre set for countries other than Bangladesh, India and Pakistan. | Keep in Review; no logo work until eligibility is resolved. |

Sources:
- Persiana channel history: https://en.kingofsat.tv/channelhistory.php?ch=26234
- Persiana satellite listing: https://24sat.com/flash/persiana-beats-officially-launches-on-turkmenalem-at-52e/
- Current DanceTV lineup: https://www.dancetv.net/about.html
- Previous DanceTV Algorhythm artwork URL: https://www.dancetv.net/img/icons/channels/algorhythm.jpg

## Remaining logo backlog

The latest logo-repair report identified 9 active International rows and 15 Review rows without local logos (24 total). This review establishes two exact broadcaster artwork sources (Arena Life and Tarab) and identifies seven of the previously active rows for Review rather than speculative artwork assignment:

- **2 source-backed active rows:** Arena Life and Tarab; downloads are pending the next logo-repair run.
- **7 rows to remain in Review:** Persiana Vibe, DanceTV Algorhythm, Asia Flix TV, Bigscreen TV, Sine Plus, Chikitoonz and Al Sunnah TV.
- **15 existing Review rows:** Abdulmajeed Abdullah, Bangla Jago TV, Cedros TV, Cinema, DanceTV EDM Mainstage, DanceTV Minimal Tech, Gopal Bhar TV, ID Investigation Discovery, NewFlix, Nick Jr East, Persiana Latino, Trace Gospel Nigeria and East Africa, Trace Gospel Southern Africa, Travel Channel East, and TV 21 International.

No generated fallback or placeholder artwork is assigned. Unverified logos remain blank until an exact local asset or broadcaster source is confirmed.

## Safety and execution notes

- No stream URL is changed by these metadata and identity rules.
- The cine.box → Arena Life override retains the existing tvg-id to avoid breaking an existing EPG identity.
- Persiana Vibe and DanceTV Algorhythm are quarantined by exact tvg-id; the original stream rows are preserved in Review.
- The logo source catalog contains only the exact Vivacom and MBC assets above. The source URLs have not yet been confirmed as successfully downloaded into /logos; that remains pending the next logo-repair workflow run.
