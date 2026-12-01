# Maintenance and utility scripts

This directory contains Python utilities called by GitHub Actions, tests and documented maintenance procedures.

## How to find the correct entry point

- Start with the owning workflow in [`.github/workflows/`](../.github/workflows/).
- Check the workflow's `run:` commands and referenced paths before invoking a script manually.
- Check related tests in [`tests/`](../tests/) for expected inputs, outputs and safety contracts.
- Check configuration under [`config/`](../config/) before changing policy-driven behavior.
- Check [`reports/`](../reports/) for the latest generated output and its source fingerprint.

## Change safety

- Do not rename or move a script without updating every workflow, import, test, documentation link and scheduled automation reference.
- Treat playlist writers as production-critical. Preserve existing rows and stream URLs wherever the owning workflow contract requires it.
- Use `scripts/validate_workflow_references.py` to validate workflow script references.
- Never place credentials or private provider URLs in source files, reports or command-line examples.
- Do not assume a script is obsolete because it is not called by the most obvious daily workflow; manual-dispatch and recovery workflows may own it.

The complete test commands are documented in [`tests/README.md`](../tests/README.md).
