# Configuration

This directory contains repository policy and reference data used by playlist maintenance and automation.

Known configuration files include:

- `international-group-order.json` — owner-controlled International Playlist group ordering.
- `country_aliases.csv` — country-name reconciliation reference data.
- `discovery-retired-endpoints.json` — discovery endpoint retirement state.
- `automation-v2/approved-logo-repairs.json` — approved logo-repair input for the Automation v2 tooling.

## Change safety

- Keep the Master Playlist and International Playlist group-order policies separate.
- Do not reorder, normalize or regenerate policy files as a side effect of unrelated cleanup.
- Check all script, workflow and test consumers before changing a filename or schema.
- Review diffs carefully; configuration changes can alter automated playlist output even when no playlist file is edited directly.

See the [repository structure guide](../docs/REPOSITORY-STRUCTURE.md) and [automation notes](../automation/README.md).
