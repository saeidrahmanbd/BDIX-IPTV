# Repository structure and navigation

This guide explains where to find the maintained components of BDIX-IPTV. It is an index, not a migration plan: production paths are intentionally kept stable because GitHub Actions, GitHub Pages, Cloudflare deployments, tests and scheduled jobs reference them directly.

## Root-level production files

| Path | Purpose |
|---|---|
| `IPTV-Playlist.m3u` | Master Playlist. Preserve its owner-defined group order and playlist policy. |
| `International-Playlist.m3u` | International playlist containing movie and music channels from any country. Its permanent group order is independent of the Master Playlist. |
| `README.md` | Public project overview and primary navigation. |
| `LICENSE` | Project license. |
| `THIRD-PARTY-NOTICES.md` | Third-party rights and notices. |
| `.gitignore` | Local-only files and generated artifacts excluded from Git. |

## Main directories

| Directory | Responsibility | Notes |
|---|---|---|
| `.github/workflows/` | GitHub Actions workflows, scheduled maintenance, discovery, EPG publication, tests and deployment | Keep workflow files in this exact directory; GitHub Actions discovers workflows here. |
| `analytics/` | Optional Cloudflare analytics Worker and its D1 schema/configuration | Separate deployment from the Xtream gateway. |
| `assets/` | Repository and website visual assets, examples and supporting static resources | Check README, website and workflow references before changing paths. |
| `automation/` | Automation framework components, including core contracts, engines and reliability-worker code | Candidate/migration components are not interchangeable with production workflows. |
| `config/` | Playlist, source, policy and workflow configuration | Treat owner-approved group-order and playlist-policy configuration as production-critical. |
| `docs/` | GitHub Pages website, user guides, project policies and technical documentation | GitHub Pages is published from this directory; preserve its root entry point and relative links. |
| `epg/` | Published XMLTV guide and EPG-related source/mapping data | Preserve the published `epg/epg.xml` path used by players and deployment jobs. |
| `logos/` | Locally maintained channel artwork | Do not bulk-delete, rename or deduplicate without playlist-reference and provenance checks. |
| `maintenance/archive/` | Archived maintenance authorization and historical material | Archived records are not active authorization. |
| `reports/` | Generated audit reports, health results, manifests, dashboards and historical records | Generated outputs may be overwritten by scheduled workflows; do not hand-edit generated snapshots. |
| `scripts/` | Python command-line utilities used by workflows and maintenance | Workflow references and tests must be updated together if a script path ever changes. |
| `tests/` | Regression, policy, workflow-contract and integration tests | Keep test fixtures and path assumptions aligned with production contracts. |
| `xtream-main/` | Main Cloudflare Xtream-compatible gateway Worker | Deployed by the Xtream deployment workflow. |
| `xtream/` | Xtream gateway documentation and supporting guidance | Documentation currently describes the main worker and optional relay examples. |

## Playlist and automation invariants

1. The Master and International playlists remain separate production files with separate permanent group orders.
2. `IPTV-Playlist.m3u` is limited to Bangladeshi channels and Indian/Pakistani movie, music and entertainment channels.
3. `International-Playlist.m3u` is limited to movie and music channels from any country; do not assume it is a superset of the Master Playlist.
3. Existing playlist rows, stream URLs, group assignments, channel numbers and metadata must not be changed as a side effect of a directory cleanup.
4. Do not rename or move workflow, script, configuration, EPG, website, logo or Worker paths without first auditing every workflow, test, import, deployment manifest, documentation link and external consumer.
5. Never move GitHub Actions workflow files outside `.github/workflows/`.
6. Keep generated reports distinguishable from hand-maintained documentation and source configuration.
7. Historical Git storage is not reduced by moving files or deleting current copies. History compaction is a separate, disruptive operation and is not part of routine cleanup.

## Verification before any future path migration

The repository's Test Suite workflow defines the baseline checks:

```bash
python scripts/validate_workflow_references.py
python -m compileall -q scripts tests
node --input-type=module --check < xtream-main/worker.js
node --input-type=module --check < analytics/worker.js
python -m pytest -q tests
```

Also verify the two playlist group orders, published XMLTV endpoint, GitHub Pages deployment, Xtream deployment path, analytics deployment path and all scheduled production workflows.

## Related references

- [Documentation index](README.md)
- [Repository cleanup audit — 24 November 2026](REPOSITORY-CLEANUP-AUDIT-2026-11-24.md)
- [Playlist strategy](PLAYLIST-STRATEGY.md)
- [Reports index](../reports/README.md)
- [Automation components](../automation/README.md)
- [Script maintenance notes](../scripts/README.md)
- [Test suite guide](../tests/README.md)
