# Discovery Check — 18 December 2026

- Report timestamp: 2026-12-18 06:55:03 Asia/Dhaka (UTC+06:00)
- Repository: `saeidrahmanbd/BDIX-IPTV`
- Scope: independent discovery obligations for `IPTV-Playlist.m3u` and `International-Playlist.m3u`.
- This is a report-only commit. It does not modify either playlist or any workflow.

## Executive result

- IPTV discovery: **FAILED before candidate discovery**. The required `discover` step was skipped because the policy test failed. No fresh IPTV candidates were evaluated, probed, or published today.
- International discovery: **COMPLETED**. One first-time Music identity was verified and published in `New Channels`; no backup was retained.
- Overall paired discovery: **PARTIAL / NOT SUCCESSFUL**, because IPTV did not complete.

## 1. Scheduled-run audit

GitHub Actions run history was queried through the repository Actions API for the Bangladesh-date window beginning 2026-12-17 18:00 UTC. The query returned 43 runs and **zero runs with `event=schedule`**.

Relevant native workflow schedules in the current YAML:
- `new-channel-discovery.yml`: `8 23 * * *` (05:08 Bangladesh time).
- `international-channel-discovery.yml`: `18 23 * * *` (05:18 Bangladesh time).

The absence of scheduled run records is confirmed for the queried window. This does not prove the cron YAML is incorrect and does not establish that schedule delivery is fixed.

## 2. Watchdog and recovery

- Watchdog run: [#50195974928](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/50195974928) — `workflow_dispatch`, completed successfully.
- Actual watchdog job: `recover_missing_discovery` — success.
- The watchdog detected no qualifying successful current-date IPTV discovery run and dispatched its guarded recovery. It also recognized a successful International discovery run and did not dispatch a duplicate International writer.
- IPTV recovery run: [#50195999643](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/50195999643) — `workflow_dispatch`, completed with failure.
- No individual writer was manually launched outside the watchdog.

The connected GitHub action set available to this run has no workflow-dispatch operation. A second watchdog dispatch could therefore not be initiated from this run. No duplicate writer or direct playlist edit was attempted.

## 3. IPTV-Playlist.m3u

Production run: [#50195999643](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/50195999643)

Bangladesh-local run time: approximately 06:50 AM.

Actual job sequence:
- `daily_guard`: PASS.
- `discover`: **FAIL**.
- Finalization/report step: executed with PASS for structural checks, but this is not a successful discovery validation because candidate discovery never ran.
- Owner-curated-row verification: skipped.
- Permanent group-order pre-publication check: skipped.
- Commit discovery queue additions: skipped.
- Report artifact upload: success.

Exact blocker: the step **Test channel discovery policy** failed in `tests/test_channel_discovery_policy.py`:

`test_exceptional_international_news_channels_are_restored_and_allowed`

Subtest: `channel_id='custom.bbcworld'`

Assertion: expected one primary entry; actual zero.

The workflow stopped at this test. Consequently:
- Candidate discovery script: not executed.
- New Channels evaluated: none.
- New Backups evaluated: none.
- Stream probing: not executed.
- No justified-additions conclusion can be made for today's IPTV source scope.
- No IPTV playlist commit was made by this failed run.

Policy note: the failing test's exceptional International news allowance conflicts with the current discovery instructions, which limit IPTV new candidates to Bangladesh, India and Pakistan and do not permit an International-news exception. The test expectation requires deliberate policy reconciliation; it was not bypassed.

The finalizer's PASS covered structural checks only (zero malformed new EXTINF/URL pairs, zero duplicate new URLs, zero prohibited new queue rows, and zero new logo/path defects); it must not be represented as successful discovery.

## 4. International-Playlist.m3u

Production run: [#50184546807](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/50184546807)

Bangladesh-local run time: 18 December 2026, approximately 05:35–05:38 AM.

Actual job sequence:
- `policy_tests`: PASS.
- `daily_guard`: PASS.
- `discover`: PASS.
- Stream probe: PASS.
- International queue/preservation validation: PASS.
- Protected-stream verification: PASS.
- Final validation: PASS.
- Commit: PASS.
- Report artifact upload: PASS.

Source scope: `https://iptv-org.github.io/iptv/index.category.m3u`.

Discovery and probe results:
- Source records parsed: 12,215.
- Existing playlist records before discovery: 4,148.
- Exact source URLs already present: 2,329.
- Duplicate source URLs: 0.
- New eligible source records after URL/policy filtering: 71.
- New Channels staged: 25.
- New Backups staged: 4.
- Newly discovered entries probed: 29.
- Verified live media responses: 1.
- Definitively dead new candidates removed: 22.
- Inconclusive candidates excluded from automatic queues: 6.
- Verified first-time identities retained: 1.
- Verified alternative streams retained: 0.

### Published identity

- **Mohammed Abdo** — Saudi Arabia (`SA`) — Music.
- Group: `New Channels`.
- Stream: `https://d2ow8h651gs7dx.cloudfront.net/out/v1/371fb663da604e659a2fb99bf89d92d4/index.m3u8`.
- Authentic local logo: unavailable; logo left blank rather than inventing or substituting artwork.

### Other candidates

The 24 other probed entries were excluded: 22 returned dead/non-media responses and six were inconclusive (the counts overlap the 29 probes with the single retained candidate: 22 dead + 6 inconclusive + 1 retained).

The discovery report's staged list included AMC Latin America, Az Cinema, Ebony TV by Lionsgate, Film & Arts, FilmUA Live, HomePlus, ICC plus, Mix Hollywood, Mosfilm Gold Collection, Patriot, Saban TV, Starz Encore Spanish, TVS Film Noir Network, Andina RTV, ATN Music, AXS TV, BRIDGE Hits, D Music, GMTV, Italianissimo, La Voz del Tropico, Mi Musica Hits, Mohammed Abdo, Nande Portetepe TV, and Online TV Nusantara. All but Mohammed Abdo were excluded from the automatic queue after probing.

The four staged backup candidates were HBO Latin America, Kinopokaz, Rodnoe Kino, and 8XM. None was retained as a verified alternative.

### Final validation

- Playlist entries parsed: 4,149.
- Malformed EXTINF/URL pairs: 0.
- Duplicate stream URLs: 0.
- International permanent group order: PASS.
- Geography/content policy issues reported by validator: 0.
- New Channels: 1.
- New Backups: 0.
- Existing non-discovery entries removed by stream validation: 0.
- New candidate missing authentic local logo: 1 (logo field blank).

Commit: [013d374abfd341f30adcafa1809bf38b097e080a](https://github.com/saeidrahmanbd/BDIX-IPTV/commit/013d374abfd341f30adcafa1809bf38b097e080a)

Changed playlist: `International-Playlist.m3u` (three added lines for the new identity plus the Bangladesh-local last-updated date; no existing channel entries were removed).

Fresh International production report: [reports/international-channel-discovery.md](https://github.com/saeidrahmanbd/BDIX-IPTV/blob/main/reports/international-channel-discovery.md).

## 5. Validation and publication summary

| Requirement | IPTV | International |
|---|---|---|
| Daily guard | PASS | PASS |
| Actual discover job | **FAIL before script** | PASS |
| Stream probe | Not run | PASS |
| Final structural/policy validation | Structural-only PASS; discovery incomplete | PASS |
| Permanent group-order gate | Skipped | PASS |
| Playlist commit | None | `013d374` |
| Fresh production report | Artifact only; not published | Published |

No existing playlist entries were intentionally cleaned up, regrouped, or broadly rewritten in this run.

## 6. Blockers and next actions

1. Reconcile the BBC World exceptional-news test with the current strict IPTV discovery eligibility rules. Do not weaken the user policy to make the legacy test pass.
2. Allow the existing watchdog's retry limits/shared writer lock to govern any further IPTV recovery. The available connector cannot dispatch another watchdog run from this session.
3. After the policy-test correction is deliberately reviewed and merged, verify a fresh IPTV run's actual `discover`, probe, final validation, group-order gate, and commit.
4. Investigate the missing native `event=schedule` runs separately. Do not claim cron delivery is fixed.

No push notification delivery is asserted.
