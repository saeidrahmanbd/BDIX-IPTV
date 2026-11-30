# ARY Digital official EPG adapter — 2026-11-30

## Channel identity

- Playlist group: Pakistani
- Exact playlist `tvg-id`: `ary.digital.pk`
- Channel label: ARY Digital
- Existing country metadata: PK
- Official source: https://arydigital.tv/schedule/
- Source type: weekly HTML schedule, not XMLTV

## Source verification

The official ARY Digital page publishes a seven-day schedule with named weekday sections and explicit start/end times. The current page exposes 28 named programme slots across the week. An independent Pakistani TV guide explicitly labels ARY Digital schedule times as Pakistan Time (PKT), corroborating the Asia/Karachi timezone used by the adapter: https://www.pakdrama.pk/channel/ary-digital

The adapter accepts only schedule cards where:
1. A weekday heading and show count are present.
2. Start and end times are explicit.
3. The card footer repeats the same start/end pair (cross-check against the displayed card times).
4. The programme title is non-empty and not a generic placeholder.
5. The slot duration is positive and no longer than six hours.

It expands those weekly slots across the next eight local dates, converts Asia/Karachi to UTC, and publishes titles only. It does not invent programmes for unscheduled gaps or copy programme descriptions.

## Pipeline integration

- Added `ARY_DIGITAL_SOURCE` and exact source channel ID `ary.digital.pk` to the official schedule adapters.
- Added the source to the generator and EPG coverage audit as a special HTML schedule source (not fetched as XMLTV).
- Exact name and country compatibility are required; no fuzzy mapping or foreign ARY Digital edition is used.
- Added parser tests for repeated time-pair verification, programme expansion, and PKT-to-UTC conversion.
- Registered the source as `REVIEW_REQUIRED` because public display does not by itself establish explicit redistribution permission. The existing source-rights register is advisory; the guide generator still applies schedule-quality checks.

## Expected coverage impact

The current repository EPG report lists ARY Digital as an unmapped Pakistani identity. If the live page parses successfully in GitHub Actions, it should become one additional mapped channel with current/future schedule slots. The EPG refresh workflow will regenerate the mapping, coverage reports, and published XMLTV after this change is merged.

## Integrity

No playlist stream URL, channel ID, channel number, group, or country value is changed. Only the exact existing ARY Digital playlist identity receives schedule data.
