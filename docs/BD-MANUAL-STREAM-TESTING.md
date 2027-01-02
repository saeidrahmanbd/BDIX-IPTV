# Testing candidate streams from Bangladesh

The GitHub runner is outside Bangladesh. `GEO_OR_NETWORK_UNCONFIRMED` means it could not confirm a link, not that the link is dead.

## Files (workflow artifact `bangladesh-research`)

| File | Use |
|---|---|
| `bd-manual-test.m3u` | Load into your player. Each name ends with a test ID such as `[B012]`. |
| `bd-test-log.csv` | One row per test ID. Fill it in as you go. |
| `bd-channel-matrix.md` | Per channel: current stream, candidates, hosts, EPG and next step. |

These are test files. Do not merge them into `IPTV-Playlist.m3u`.

## Order of testing

1. `TEST 1 runner-verified`
2. `TEST 2 unconfirmed - ID match`
3. `TEST 3 unconfirmed - Bangladesh context`
4. `TEST 5 temporary failure`
5. `TEST 4 unconfirmed - name only`

## Before you start

- Use a Bangladesh connection with VPN and proxy off. Note the ISP in the log. A BDIX-only link may work on one ISP and not another.
- Load the list in the player you normally use (VLC also works).
- Open the official live page from the matrix, where one is listed, to compare the picture.

## For each test ID

1. **Playback:** wait up to 20 seconds. Record `yes`, `no` or `error message` in `plays`, and the seconds to first picture in `start_seconds`.
2. **Identity:** check the on-screen logo and compare the programme with the official page. Record `yes`, `no` or `unsure` in `picture_matches`. A matching name alone is not enough.
3. **Live:** confirm it is not a loop or an old recording (on-screen clock, ticker, current programme).
4. **Stability:** watch 5 minutes and count freezes in `stable_5min`. For links you may promote, watch 30 minutes (`stable_30min`).
5. **EPG:** if `tvg_id` is filled, check the guide matches what is playing. Record mismatches in `notes`.
6. **Repeat:** test promising links again on a different day, ideally in the evening.

## What qualifies for promotion

A link can be proposed for Backup when `picture_matches` is `yes`, it played on two different days, and the 30-minute watch had no repeated freezing. Promotion is a separate reviewed change. Never add a link that needs a login, a token or a device address.
