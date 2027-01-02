# Repository quality standards

This document defines the minimum engineering and publication standards for BDIX-IPTV. The machine-readable playlist policy remains authoritative: `automation/policy/policy.json`. Playlist group registries in `config/` are separate owner-approved contracts and must not be silently rewritten.

## 1. Change boundaries

- Treat `main` as protected production state. Make changes on a topic branch and submit a pull request.
- Do not combine discovery-source expansion, playlist curation, EPG changes, logo migrations and workflow refactors in one unreviewable change.
- Keep the Master and International playlists independent. Never copy one playlist's group registry, country policy, queue model or failure policy into the other.
- Preserve existing Master playlist stream URLs, channel identities, group assignments, channel numbers and relative order unless the owner explicitly approves a specific migration.
- Do not automatically delete Master playlist rows because a probe failed. Health results are diagnostic evidence, not permission to remove owner-curated content.
- Treat Review and discovery queues as quarantine/manual-review states, not published primary groups. Keep Review, New Channels and New Backups out of Xtream-facing outputs.
- Preserve distinct channel identities even when names are similar. URL similarity, display-name similarity or shared branding alone is not proof of duplication.

## 2. Playlist eligibility and integrity

For Master playlist discovery, follow `automation/policy/policy.json`:

| Country | Discovery eligibility |
|---|---|
| Bangladesh | All channel genres |
| India | Music, movies and entertainment |
| Pakistan | Music, movies and entertainment |

The International playlist has a separate policy. Do not apply Master discovery rules to it or infer that a channel is eligible merely because its country is represented.

Every playlist change must retain:
- Valid M3U structure and exactly paired `#EXTINF` / stream URL records.
- Stable channel identity and correct country, language and group metadata.
- Unique stream URLs where the entries are genuinely duplicates; retain distinct legitimate channel identities.
- Repository-local, valid logo references for published entries.
- Correct group order and queue visibility.
- No credentials, private tokens, session identifiers or other secrets in committed stream URLs.

A stream health check must distinguish playable media, definitive endpoint failure, transient/network failure, geo-blocking, authentication failure and inconclusive results. Never treat an inconclusive probe as proof that a stream is permanently dead.

## 3. Workflow and automation safety

- Every writer must use the shared serialized playlist-writer concurrency contract documented in `docs/CONTRIBUTING.md`.
- A successful guard, wrapper or workflow conclusion is not proof that a writer ran. Downstream workflows must verify the expected writer job and publication step.
- Set explicit job timeouts and least-privilege permissions. Use read-only permissions for audits and validation-only workflows.
- Keep generated candidates and reports separate from published playlist state until all validation gates pass.
- EPG publication must use candidate generation, validation and atomic last-known-good replacement. A failed refresh must not destroy the last valid guide.
- Make workflow triggers path-specific where safe, avoid unnecessary duplicate runs and ensure callbacks are idempotent.
- Keep Automation V2 paused until its production migration and rollback path are explicitly approved.

## 4. EPG and logo quality

EPG changes must:
- Use exact channel identities; never map by approximate display-name similarity alone.
- Verify source ownership, timezone, freshness and redistribution permission.
- Reject malformed, stale, incomplete or implausibly long schedules.
- Deduplicate overlapping programme records and preserve the last-known-good XMLTV on failure.
- Report mapping coverage separately from actual current/future programme coverage.

Logo changes must:
- Use authentic channel artwork from traceable sources.
- Store published logos locally in the repository.
- Validate file format, dimensions, decode integrity and references from both playlists.
- Avoid replacing a valid logo with a guessed, generic or unrelated image.
- Keep source/attribution evidence where the existing logo registry expects it.

## 5. Test and review requirements

Before requesting merge, run the full test suite and the relevant focused checks:

1. Workflow reference validation and Python compilation.
2. Actionlint for changed workflows and their related workflow contracts.
3. Playlist structural, metadata, group-order, identity and eligibility tests.
4. Stream URL identity and owner-protection tests for playlist writers.
5. EPG parser, mapping, freshness and publication-gate tests for EPG changes.
6. Logo decode, authenticity and reference checks for logo changes.
7. Worker syntax and application tests for JavaScript/Worker changes.

A PR must state which checks actually ran and identify skipped checks. Do not describe a skipped writer, skipped deploy, guard-only run or pending job as a successful production publication.

## 6. Repository hygiene

- Prefer reproducible generated reports; change their generator rather than hand-editing generated output.
- Do not commit transient caches, runner files, credentials, temporary downloads or redundant generated snapshots.
- Compress raster assets appropriately without degrading logo legibility or changing visual identity.
- Keep dependency versions explicit and review dependency updates through CI.
- Add tests for every discovered regression and preserve a fixture for every fixed parser or metadata edge case.
- Update user-facing documentation whenever playlist behavior, supported outputs or automation responsibilities change.

## 7. Release acceptance

A change is ready for merge only when:
- Required CI checks pass on the exact PR head.
- No policy, identity, stream-preservation or group-order regression is detected.
- All affected downstream workflows have completed or are explicitly identified as pending/not applicable.
- Any generated publication has been verified from its actual writer and published artifact.
- The PR description records material risks, limitations and rollback approach.

When evidence is incomplete, keep the change unmerged and report the limitation clearly.
