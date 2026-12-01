# BDIX-IPTV Test Suite

The repository's GitHub Actions Test Suite installs dependencies from `docs/requirements.txt`, validates workflow references, compiles Python sources, syntax-checks both Cloudflare Worker modules and runs the complete pytest suite.

## Run locally

From the repository root:

```bash
python -m pip install --disable-pip-version-check -r docs/requirements.txt pytest
python scripts/validate_workflow_references.py
python -m compileall -q scripts tests
node --input-type=module --check < xtream-main/worker.js
node --input-type=module --check < analytics/worker.js
python -m pytest -q tests
```

## Test ownership

Tests protect production contracts including playlist files and group order, metadata, stream URL identity, logo references, EPG mapping/publication, discovery scheduling, workflow path references, Xtream policy, analytics and Automation v2 boundaries.

## Structural-change rule

Any file or directory migration must update the affected tests and workflow references in the same change. A passing syntax check alone is not sufficient: run the complete suite and inspect the corresponding GitHub Actions results before merging.
