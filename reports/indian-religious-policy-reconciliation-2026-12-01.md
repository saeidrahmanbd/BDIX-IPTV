# Indian Religious Policy Reconciliation — 2026-12-01

## Policy alignment

The owner-approved policy in `docs/PLAYLIST-AUTOMATION-POLICY.md` excludes **all Indian Religious channels, including Islamic channels**, from `IPTV-Playlist.m3u`. The discovery implementation and its tests still contained an older exception that allowed Islamic religious channels. This change removes that exception so the discovery gate matches the current written policy.

Bangladesh religious channels remain eligible. Indian Kids and Sports retain their current allowed status for this playlist. The International playlist has its own separate policy.

## Existing primary rows quarantined

Four India-origin rows were moved from `Religious` to `Review`:

| Channel | Exact identity | Previous group | New group |
|---|---|---|---|
| Channel WIN | `ChannelWIN.in@SD` | Religious | Review |
| FGN Channel | `FGNChannel.in` | Religious | Review |
| iPlus TV | `iPlusTV.in` | Religious | Review |
| Salam Bangla | `SalamBangla.in` | Religious | Review |

Each move is explicitly allowlisted by exact channel name, source group and exact stream URL in the protected-review migration registry. The main-playlist protection gate allows only these exact policy quarantines; arbitrary primary-to-Review moves remain blocked.

## Preservation

- All four stream URL lines are preserved exactly; no playback endpoint was edited or tested.
- Channel IDs, country/language metadata, logos and display names are preserved.
- Channel numbers are removed because Review entries must be unnumbered.
- Total playlist row count is unchanged.
- No other primary channel, Backup entry, or Review entry is changed.

## Regression coverage

- Indian Islamic religious channels now fail the IPTV discovery policy with the same explicit reason as other Indian Religious channels.
- Bangladesh religious channels remain allowed.
- The four exact primary-to-Review migrations are allowed by the protection gate.
- An unrelated primary-to-Review move remains blocked.
