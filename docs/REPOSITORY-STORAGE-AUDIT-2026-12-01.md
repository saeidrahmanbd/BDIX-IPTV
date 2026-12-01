# Repository storage and Git-history audit — 1 December 2026

**Repository:** `saeidrahmanbd/BDIX-IPTV`  
**Branch audited:** `main`  
**Git tree:** `5ae19ef696073018519e7ed695e5054455b15e58`  
**Audit type:** Read-only inventory, blob deduplication and selected file-history review  
**No production files, playlists, logos, EPG data, workflows or Git history were modified by this audit.**

## Executive summary

The repository's reported size is **824,461 KB (approximately 805 MiB)**. The complete recursive Git tree contains 6,006 files and 38 directories.

The sum of the current file-path sizes is **294.79 MiB**. There are 4,551 distinct Git blobs whose combined uncompressed file sizes are **250.18 MiB**. The difference between the reported repository size and the current unique-blob inventory is approximately **555 MiB**, but this is only an indicative gap: GitHub's repository-size metric reflects a packed Git repository, including historical objects and metadata, while the tree inventory sums current uncompressed blobs. It is not an exact measurement of reclaimable historical storage.

A full mirror clone and local Git object analysis could not be completed in the audit environment because DNS resolution for github.com was unavailable. Therefore no claim is made about the exact largest historical blobs, packfile delta sizes, or the exact savings from history rewriting.

## 1. Current tracked-file inventory

| Area | Files | Current path-size total |
|---|---:|---:|
| `logos/` | 5,520 (5,519 PNGs and README) | 238.94 MiB |
| `epg/` | 3 | 39.06 MiB |
| `reports/` | 86 | 9.69 MiB |
| `assets/` | 19 | 1.35 MiB |
| `scripts/` | 99 | 1.32 MiB |
| `docs/` | 44 | 1.18 MiB |
| `tests/` | 126 | 0.90 MiB |
| `automation/` | 54 | 0.26 MiB |
| `.github/` | 36 | 0.17 MiB |

The current file-path total counts identical files at each path. Git stores identical blob content once per object ID in a given repository object database. Across the full tree, 6,006 file paths resolve to 4,551 unique blobs.

## 2. Logo inventory and reference findings

Both published playlist files were read and their `tvg-logo` attributes reconciled against the current Git tree.

- Logo image paths: **5,519**.
- Unique local logo paths referenced by either playlist: **2,754**.
- Missing referenced logo paths: **0**.
- Unreferenced logo paths across all logo subdirectories: **2,765**.
- Exact-byte duplicate groups: **778**.
- Paths participating in those duplicate groups: **2,232** (1,454 redundant paths relative to one copy per group).

The 5,519 PNG paths resolve to 4,065 distinct logo blobs, totalling approximately **194.33 MiB**. Of those unique blobs, 1,553 are not referenced by either current playlist; their combined uncompressed size is approximately **74.75 MiB**. This is an inventory signal only, not deletion authorization: restore tools, historical recovery, source registries and future playlist restoration may depend on unreferenced assets.

The `logos/unused/` directory contains 736 files totalling 33.49 MiB by path size. It contains 561 unique blobs with no copy outside that directory, totalling approximately **26.21 MiB**. These files are not referenced by either current playlist but must remain until recovery and provenance dependencies have been reviewed.

### Existing duplicate-cleanup plan

The committed `reports/duplicate-logo-cleanup-plan.json` currently records:

- 778 exact duplicate groups and 1,454 redundant paths.
- 36 low-risk *review candidates*.
- 148 held-for-review candidates.
- No deletion or quarantine performed.

The 36 candidates total approximately **1.69 MiB** by path size. Each candidate has a same-named, byte-identical root-level copy. Removing these duplicate paths would reduce clutter and the current tree's path-size sum, but would **not** remove the duplicated blob object from Git storage because the retained copy has the same blob content. The existing plan explicitly marks candidates as requiring review. No candidates were deleted.

The current technical logo audit reports zero format/extension mismatches, zero raster assets with a dimension above 1,024 px, and two raster assets over 153,600 bytes. The audit also records 778 exact-byte duplicate clusters. Technical quality findings do not establish authenticity or redistribution rights.

## 3. Large current files and update churn

| Current file | Current size | Observed file-changing commit history |
|---|---:|---|
| `epg/epg.xml` | 39.02 MiB | At least 100 commits from 9 Nov to 1 Dec (23 calendar days) |
| `reports/logo-authenticity-manifest.json` | 3.04 MiB | At least 100 commits from 30 Nov to 1 Dec |
| `reports/international-stream-health-history.json` | 1.72 MiB | 40 commits from 7 Nov to 1 Dec |
| `reports/logo-reference-audit.json` | 1.36 MiB | At least 100 commits from 26 Nov to 1 Dec |
| `reports/logo-source-registry.json` | 0.77 MiB | 87 commits from 12 Oct to 1 Dec |
| `reports/stream-health-history.json` | 0.63 MiB | At least 100 commits from 29 Nov to 1 Dec |
| `docs/automation-v2/baseline-tree-manifest.json` | 0.75 MiB | 3 commits on 13 Nov |

The history counts above are from GitHub's per-path commit API. Where the API returned 100 results, the count is a lower bound, not a complete history count.

### EPG

The published XMLTV file is approximately 39 MiB and is an essential public endpoint. The current freshness report records 70,709 valid programmes and a passing publication status. The EPG refresh workflow has one daily scheduled trigger, plus manual dispatch and defined input-path push triggers. The observed file history shows substantially more than one file-changing commit per day over the sampled period, so manual refreshes and input-triggered refreshes are also contributing to history churn.

One recent EPG commit changed approximately 198,490 lines in the XMLTV file. This indicates substantial text churn, although Git delta compression means line counts cannot be converted directly into packfile storage.

### Generated report churn

The logo authenticity manifest generator writes a new `generated_at_utc` timestamp on every invocation. The maintenance workflow runs it during the regular report-generation path and its blocked-maintenance diagnostics path; the logo-localization workflow also runs it. Consequently, the manifest can change even when the substantive provenance records have not changed.

The maintenance workflow's blocked-maintenance recovery also regenerates dashboard, health and history reports. This is operationally useful, but repeated diagnostic runs can create many report commits. Any change to this behavior must preserve fresh diagnostics and must never hide a blocking audit or gate result.

## 4. Recommended optimization sequence

### Phase A — reduce avoidable report churn (recommended first)

1. Make generated manifests content-stable: preserve the prior generation timestamp when every substantive field and source fingerprint is unchanged; update it only when the actual manifest content changes.
2. Audit report generators for timestamp-only rewrites and append-only history updates.
3. Keep the latest operational dashboard and critical audit status in Git, but consider moving bulky historical snapshots to GitHub Actions artifacts or another explicitly public archive with a documented retention policy.
4. Retain safety-gate failures, provenance findings, and source fingerprints. Do not suppress or downgrade a BLOCK/REVIEW result to reduce storage.

### Phase B — logo inventory and asset policy

1. Keep all referenced logos and all current playlist metadata unchanged.
2. Review the 36 exact-copy candidates individually. Removing an exact duplicate path is a repository housekeeping change, not a meaningful Git object-storage reduction.
3. Review the 1,553 unique unreferenced logo blobs against restore scripts, source registries, recovery manifests, historical playlist versions and provenance records before considering quarantine.
4. Preserve `logos/unused/` as a recovery pool until its consumers and retention policy are explicitly settled.
5. Do not convert logo formats or alter public logo URLs without a player-compatibility and reference-migration plan.

### Phase C — EPG retention strategy

1. Preserve the public `epg/epg.xml` endpoint and its current validated publication process.
2. Evaluate whether a separately published compressed XMLTV artifact can be offered as an optional endpoint without breaking existing clients.
3. Do not remove the existing XML file or move it to a different host as part of routine cleanup.
4. Consider publishing only when the validated guide materially changes, while preserving the required freshness checks and manual recovery path.

### Phase D — historical Git storage (separate, disruptive project)

1. Obtain a complete mirror clone and run `git count-objects -vH`, `git verify-pack -v`, and a historical largest-blob report.
2. Identify large obsolete blobs that are present only in old commits, including repeated versions of generated reports, XMLTV files and replaced image assets.
3. Produce a precise before/after history-rewrite estimate using a local mirror and a separate test clone.
4. If the estimate justifies it, prepare a separate history-rewrite proposal with a verified backup and a complete collaborator/fork migration plan.

**Do not force-push a rewritten history without explicit owner approval.** Rewriting changes commit IDs across the repository, invalidates existing commit links, affects forks and existing clones, and may require coordinated workflow, release and deployment updates. It is not a routine cleanup step.

## 5. Explicit preservation constraints

Any cleanup must preserve:

- Both playlist files and their distinct permanent group orders.
- All existing channel rows, stream URLs, channel numbers, metadata and playlist policies.
- All currently referenced logo paths and the local-logo requirement.
- The published XMLTV path and validated EPG schedule.
- GitHub Actions workflow locations, schedules, concurrency groups and writer protections.
- GitHub Pages' `docs/` publishing path.
- The Xtream and analytics Worker deployment paths.
- Reports that serve as safety gates, provenance evidence or recovery inputs.

## 6. Audit limitations and conclusion

This audit provides a complete current-tree inventory and selected per-path commit-history evidence. It does not provide a byte-exact breakdown of Git pack storage because a full mirror clone could not be obtained in the audit environment.

The largest immediate opportunity is not bulk deletion of duplicate logo paths. It is reducing avoidable generated-report churn, then performing a full local historical-object analysis. Logo cleanup can improve repository organization and reduce current checkout size, but only the removal of unique blobs from all reachable history (or a separate history rewrite) can reclaim their historical object storage.

**No destructive cleanup, logo deletion, EPG replacement, workflow change, force-push or Git-history rewrite was performed.**
