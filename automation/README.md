# BDIX-IPTV Automation

This directory contains reusable automation framework components. It is distinct from the production GitHub Actions workflow definitions in [`.github/workflows/`](../.github/workflows/).

## Important boundaries

- Production playlist maintenance and publication remain governed by the established GitHub Actions workflows and owner-approved playlist policies.
- Automation v2 candidate, state-store, rollback and audit components are framework/migration infrastructure. They must not be treated as authorization to replace or bypass production workflows.
- Reliability-worker components reconcile expected schedule obligations with actual workflow runs. The documented Cloudflare `MODE=shadow` setting is read-only and must remain shadow unless the owner explicitly approves a separately reviewed change.
- Candidate and state outputs must not write to production playlist paths unless a future, explicitly approved migration changes that contract.

## Before changing this directory

1. Read the module-level documentation and contracts in the affected subdirectory.
2. Search workflow, test, configuration and documentation references to the changed module.
3. Preserve the separate permanent group-order policies for `IPTV-Playlist.m3u` and `International-Playlist.m3u`.
4. Run the complete repository Test Suite and relevant reliability-worker contract tests.
5. Do not change production schedules, dispatch permissions, publication behavior or Cloudflare mode as part of a structural cleanup.

See the [repository structure guide](../docs/REPOSITORY-STRUCTURE.md) and [test guide](../tests/README.md).
