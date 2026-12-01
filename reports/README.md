# BDIX-IPTV Reports

This directory contains generated diagnostics, audit snapshots, inventories, manifests and maintenance history. Check each report's generation timestamp and source fingerprint before relying on its findings. Scheduled workflows may replace generated files.

## Primary operational reports

| Report | Purpose |
|---|---|
| [Update Report](Update%20Report.md) | Current project summary and source freshness |
| [Maintenance Report](maintenance-report.md) | Maintenance outcome and quality-gate summary |
| [IPTV Playlist Audit](iptv-playlist-audit.md) | Channel identity, metadata, duplicate and logo checks |
| [Pre-Publish Safety Gate](pre-publish-gate.md) | Latest publication-gate result |
| [Stream Health](stream-health.md) | Endpoint reachability diagnostics; not a guarantee of playback in every region or app |
| [Stream Risk Review](stream-risk-review.md) | Review of fragile or sensitive stream patterns |
| [IPTV Fragile Stream Review](iptv-fragile-streams.md) | Redacted review of fragile stream entries |
| [EPG Coverage](epg-coverage.md) | XMLTV mapping and programme coverage |
| [Channel Discovery](iptv-channel-discovery.md) | New-channel discovery results |
| [Metadata Normalization](metadata-normalization.md) | Read-only metadata snapshot |
| [Logo Repair Results](playlist-logo-repair-results.md) | Current logo repair status |
| [Logo Asset Quality Audit](logo-asset-quality-audit.md) | Image integrity and technical quality |
| [Logo Provenance Review](logo-provenance-review.md) | Logo source/provenance review |

## Historical and machine-readable records

JSON files in this directory are machine-readable reports and workflow inputs/outputs. Do not edit them manually unless the owning workflow or maintenance instructions explicitly require it. In particular, retain historical records and do not truncate history to make the directory appear smaller.

## Report handling rules

- Treat a report as current only when its timestamp and source fingerprint match the current input.
- Distinguish warnings, pending evidence and inconclusive network errors from confirmed failures.
- A stream-health probe from a GitHub-hosted runner does not prove playback from Bangladesh or from a particular IPTV application.
- Do not use a generated report as permission to remove or promote a channel. Follow the playlist policy and owner-approved review process.
- Do not delete report history as a storage optimization. Historical Git objects remain unless repository history is deliberately rewritten.
