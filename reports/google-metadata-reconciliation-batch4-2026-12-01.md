# Google Metadata Reconciliation — Batch 4

Date: 2026-12-01  
Playlist: `IPTV-Playlist.m3u`

## Exact feed language corrections

| Channel | Exact feed ID | Language | Evidence |
|---|---|---|---|
| Best Action TV | `BestActionTV.intl` | eng | YuppTV distribution listing and ACT Fibernet's YuppTV channel lineup identify Best Action TV as an English-language movie channel: https://dmca.yupptv.com/DMCA/BossIPTV/YuppTV_USA_Complaint%2822-May-2025%29.pdf#page=53 and https://www.actcorp.in/channel-list |
| Red Apple 21 | `RedApple21.us@SD` | eng | Fairfax County Public Schools identifies Red Apple 21 as its elementary-instruction channel and links the official live service: https://www.fcps.edu/cable-tv and https://www.fcps.edu/tv |

The overrides are exact-ID scoped. Best Action TV's country remains unknown; no country was inferred from YuppTV distribution. Red Apple 21 retains its existing US country metadata. English is recorded as the channel's primary audio language, not as a claim that every individual programme is English-only.

## Validation and preservation

- Regression tests verify both new exact language overrides.
- The fixture also verifies the already merged WeatherSpy and Metaleitor corrections.
- All original stream URL lines are asserted unchanged.
- No channel rows, group assignments, logos, channel numbers or stream URLs are changed by this PR.
