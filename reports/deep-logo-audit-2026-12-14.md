# Deep Logo Audit and Safe Duplicate Cleanup — 2026-12-14

## Audit evidence

- Deep Logo Reference and Perceptual Audit: [GitHub Actions run #49333975462](https://github.com/saeidrahmanbd/BDIX-IPTV/actions/runs/49333975462)
- Audit commit: `c240c978de192f1c1c5ae7fc8f383e8294451fa3`
- Artifact: `deep-logo-audit` (JSON and Markdown; SHA-256 `1f29b9277d58b6ecd064b38b3ca3faf36dacae3fc3b5246ddcd3eae04dab6d41`)

## Full scan

| Measure | Result |
|---|---:|
| Image assets scanned | 5,651 |
| Total asset bytes | 255,212,664 |
| `logos/unused/` assets | 736 |
| Exact duplicate groups | 790 |
| Exact duplicate extra copies | 1,479 |
| Exact duplicate extra bytes | 47,534,643 |
| Decode failures | 0 |
| Assets without scanned playlist/runtime references | 2,600 |
| Dynamic-reference source files flagged | 29 |
| Perceptual similarity pairs for manual review | 16,055 |
| Exact-copy review candidates in `logos/unused/` | 116 |

Perceptual matches were not used as deletion authority. Similar artwork can represent distinct regional or channel variants.

## Safe exact-copy removals

Removed 27 files from `logos/unused/` (775,492 bytes). Each had:
1. A byte-identical root-level retained copy with the same filename and SHA-256.
2. No playlist or scanned runtime reference to the `unused/` path.
3. Git history showing only the 2026-09-28 batch move into `logos/unused/`, with no later path-specific maintenance use.
4. A safe runtime resolution path: `logo_source_catalog.get_local_logo` prefers the existing root-level copy for the same filename, so deleting the redundant `unused/` copy does not remove the lookup target.

Removed paths:
- `logos/unused/filmrise-forensic-files-720p-56ce9d346d.png`
- `logos/unused/247-box-tv-35f4cc5ed3.png`
- `logos/unused/mtv-spankin-new-1080p-f62e001de6.png`
- `logos/unused/moviedome-720p-96c8b044c7.png`
- `logos/unused/kral-pop-tv-720p-bd49bfe47b.png`
- `logos/unused/mnx.png`
- `logos/unused/la-granja-tv-720p-19f40bd590.png`
- `logos/unused/axn-movies-720p-8e8860221a.png`
- `logos/unused/mtv-live-1080p-40e9c3993c.png`
- `logos/unused/golf-network.png`
- `logos/unused/fashiontv-paris-l-original-1080p-ccf00a0d8f.png`
- `logos/unused/fashiontv-secrets-1080p-e90e2c8d5b.png`
- `logos/unused/movies-480p-741fd393f0.png`
- `logos/unused/kawanua-tv-720p-c2ddafde8d.png`
- `logos/unused/persiana-kore.png`
- `logos/unused/red-carpet-tv-international.png`
- `logos/unused/adrenalina-pura-tv-720p-85f6a8f4d8.png`
- `logos/unused/hbo-hits-1080p-27da015c1f.png`
- `logos/unused/code-fashion-tv-1080p-eba84a3007.png`
- `logos/unused/artflix-movie-classics-720p-1888c5698d.png`
- `logos/unused/paramount-network-409048c42b.png`
- `logos/unused/discovery-channel-82927394a8.png`
- `logos/unused/nostv-bonaire-2-b330cf944d.png`
- `logos/unused/speed-sports-1.png`
- `logos/unused/alegria-tv-720p-d83a7253e3.png`
- `logos/unused/disney-jr-latin-america-1080p-d4a5b563e8.png`
- `logos/unused/albania-music.png` (follow-up path-history check after the first localization pass)

## Follow-up path-history check

After the first logo-localization pass regenerated the cleanup plan, six additional same-name root-copy candidates were checked against Git history. Five showed a later 2026-11-16 maintenance touch and remain preserved. `logos/unused/albania-music.png` had only the 2026-09-28 move into the recovery directory, no playlist/runtime references, and a byte-identical root copy; that redundant recovery copy was removed. The root-level copy remains.

## Candidates deliberately retained

- Five same-name candidates were held because Git history showed later maintenance activity: `best-action-tv-3ed202dc.png`, `sony-movies-latin-america-576p-bf6439568c.png`, `50-cent-action-720p-2a1be4355a.png`, `pitaara-720p-b8ea7f3162.png`, and `now-80s-1080p-90e990d562.png`.
- The other 85 candidates were held because the retained byte-identical file has a different filename. The repository's recursive logo resolver can promote a matching asset from `logos/unused/`; deleting those without a channel-specific resolver trace could break recovery.
- All non-identical perceptual pairs and the remaining recovery pool are retained.

## Placeholder regression fixed

Three different filenames contained the same 503-byte image (SHA-256 `9b5936f4006146e4e1e9025b474c02863c0b5614132ad40db4b925a10e8bfbb9`). It had been reintroduced by the logo-localization workflow under three channel-specific names and assigned to TVS Music Network, Armenia Premium, and CCTV-9.

This change:
- Removes only the four affected `tvg-logo` attributes across the two playlists; it does not remove channel entries or alter stream URLs.
- Archives the reintroduced provenance record and annotates the two already-archived records with the same placeholder-content hash.
- Blocks the known placeholder by content hash in shared logo validation, so a different filename or source URL cannot bypass the block.
- Adds regression coverage for content-hash blocking and archive/registry consistency.

The next successful logo-localization run will regenerate the derived authenticity and reference reports from the corrected playlists and registry.
