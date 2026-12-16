# Discovery Check — 16 December 2026

Generated: **2026-12-16T06:46:51+06:00** (Asia/Dhaka)

## Execution audit and limitations

- Repository: `saeidrahmanbd/BDIX-IPTV`
- Required playlists: `IPTV-Playlist.m3u` and `International-Playlist.m3u`.
- The GitHub connector's run-list request for the repository Actions collection was rejected with HTTP 400 (unsupported endpoint); a public web search for today's run records returned no results.
- The available GitHub connector exposes run/job reads when a run ID is known, but does not expose the repository-wide Actions run list or a workflow_dispatch action.
- Consequently, today's complete `event=schedule` history, active writer state, watchdog dispatch eligibility, and actual workflow run IDs could not be independently established in this execution.
- No manual individual writer was launched and no watchdog guard was bypassed.
- The watchdog workflow definition was inspected. It uses daily-date guards and checks the actual required writer/probe jobs before dispatching missing work. Its documented scheduled checkpoints are best-effort; a correct cron definition does not prove delivery.
- Native schedule delivery is **unverified**, not declared fixed or definitively missing.

## IPTV-Playlist.m3u

### Freshness and source scope
- The currently published playlist header still says `Last Updated: 15-12-2026`.
- The latest available `reports/iptv-channel-discovery.md` is timestamped **2026-12-15T05:27:28+06:00**, not 16 December.
- Source scope in that report: Bangladesh, India and Pakistan iptv-org country feeds.
- The report's eligibility contract says Bangladesh channels of all genres are eligible; Indian and Pakistani candidates must be dedicated Music, Movies or genuine Entertainment channels. Conflicting/unresolved country evidence is held out.

### Latest available candidate and probe results (15 December; not a 16 December run)
- New Channels: 0.
- New Backups initially staged: 2.
- T Sports (1080p), Bangladesh: HTTP 404; removed.
- FashionTV India (576p): HTTP 404; removed.
- Verified live alternative streams: 0.
- Final justified additions: **0**.
- Rejected/held candidates: 959.
- Final report validation: PASS.
- New malformed EXTINF/URL pairs: 0.
- New duplicate stream URL occurrences: 0.
- New backup identity/duplicate-primary issues: 0.
- The report states existing playlist entries, group assignments, channel numbers and relative order were preserved.

### 16 December status
- No fresh 16 December IPTV discovery report or playlist commit was found through the accessible repository files and commit search.
- Therefore no 16 December IPTV discover job, stream-probe job, final validation or production commit can be certified.
- This is not evidence that the source feed had zero eligible candidates; discovery execution is unverified.

Latest available report: https://github.com/saeidrahmanbd/BDIX-IPTV/blob/main/reports/iptv-channel-discovery.md

## International-Playlist.m3u

### Fresh discovery evidence
- Last scan: **2026-12-16T05:36:49+06:00** (Asia/Dhaka).
- Source: `https://iptv-org.github.io/iptv/index.category.m3u`.
- Source records parsed: 12,207.
- Existing playlist records before insertion: 4,129.
- Exact source URLs already in playlist: 2,314.
- Duplicate URLs within source feed: 0.
- New eligible source records after URL/policy filtering: 76.
- Initially staged New Channels: 25.
- Initially staged New Backups: 4.
- Policy: dedicated Movies and Music only, any verified country. News, Sports, Kids, Religious, Documentary/Wildlife, Fashion, general entertainment, TV-series, ambiguous genre and unknown-country candidates are excluded.

### Stream probing
- Newly discovered entries probed: 29.
- Verified live media responses: 3.
- Verified first-time identities retained in New Channels: 3.
- Verified alternate streams retained in New Backups: 0.
- Definitively dead candidates removed: 20.
- Inconclusive candidates excluded from automatic queues: 6.
- Duplicate newly discovered stream entries removed: 0.
- Three retained candidates have no authentic local logo; logo fields were left blank rather than using substitute artwork.

Retained candidates reported:
1. HEi Now (Paraguay; classified Music by discovery metadata).
2. Mas Network Television (Venezuela; classified Music by discovery metadata).
3. Memorias del Corazon (Colombia; classified Music by discovery metadata).

The report's source/category evidence is recorded, but separate broadcaster-level programming evidence was not included. The three identities should therefore be treated as metadata-classified candidates pending independent content confirmation, not as independently audited channel schedules.

### Final validation and publication
- Validation status: PASS.
- M3U entries parsed: 4,132.
- Malformed EXTINF/URL pairs: 0.
- Duplicate stream URLs: 0.
- Permanent International group order: PASS.
- Geography/content policy issues reported by validator: 0.
- Non-local discovery logo references: 0.
- New Channels entries in this run: 3.
- New Backups entries in this run: 0.
- Existing non-discovery entries removed by stream validation: 0.
- Playlist and fresh report were committed together.

Commit: https://github.com/saeidrahmanbd/BDIX-IPTV/commit/bd327bdcee764825f8d0aba59493688440e12b32

Fresh report: https://github.com/saeidrahmanbd/BDIX-IPTV/blob/main/reports/international-channel-discovery.md

## Rejections and held candidates

The International report records:
- Indian news: 290.
- Indian religious: 122.
- General news: 766.
- Pakistani news: 29.
- Pakistani religious: 16.
- TV series: 24.
- Not clearly dedicated to Movies or Music: 39.
- Unknown/ambiguous country: 11.
- General entertainment: 65.
- Fashion TV: 1.
- Other non-Movie/Music genre: 1,446.
- Source category not Movies/Music: 6,465.
- Test/VOD/non-TV: 304.
- Unsafe/tokenized URL: 208.

Counts are rejection-reason occurrences and may overlap.

Stream-specific exclusions included HTTP 404 candidates, six inconclusive candidates (including HTTP 401/429 and connection failures), and an HTTP-success response that was HTML rather than a media stream.

## Validation and blockers

| Requirement | IPTV (16 Dec) | International (16 Dec) |
|---|---|---|
| Today's discover job | Not verified | Report proves discovery ran |
| Today's stream probe | Not verified | PASS in report |
| Final validation | Not verified | PASS in report |
| Playlist commit | Not verified | `bd327bd` verified |
| Fresh dated report | Not available | Available |
| Permanent group-order result | Not verified today | PASS |
| New additions certified today | None certified | 3 metadata-classified identities |

### Exact blockers
1. The Actions run-list endpoint was rejected by the available GitHub connector; web search also returned no run records. Therefore schedule events and current writer state cannot be conclusively reported.
2. No workflow-dispatch action is available through the connected GitHub tools, so the existing watchdog could not be invoked in this run.
3. IPTV's latest accessible report and playlist header are still dated 15 December; a 16 December IPTV execution and publication are unverified.
4. International's workflow report passes its own Movies/Music and structural validators, but broadcaster-level genre confirmation for its three retained identities is not documented here.

## Preservation

No playlist files were modified by this audit. No existing entries were deleted, reclassified, regrouped, renumbered, or reordered. No channel was automatically promoted. This report-only commit does not claim a new discovery execution.
