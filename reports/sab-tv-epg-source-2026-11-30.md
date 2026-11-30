# SAB TV Pakistan official EPG adapter — 2026-11-30

- Exact playlist identity: `SABTV.pk@SD` (SAB TV, group Pakistani, country PK).
- Official schedule page: https://sabtv.pk/schedule/
- The page publishes a seven-day prime-time grid with columns at 7:00, 7:30, 8:00, 9:00 and 9:30 PM.
- The adapter maps the exact weekday rows and emits only slots with a subsequent populated start time, capped at three hours. The 9:30 PM final column is not given an end time and is deliberately omitted.
- The repeated `Amma Gee (Repeat) 12:00–01:00` blocks are not associated with day labels in the page text, so they are deliberately omitted.
- Times are interpreted as Pakistan local time (Asia/Karachi), consistent with the broadcaster's Pakistan location. The source remains `REVIEW_REQUIRED` because explicit redistribution terms are not documented.
- No playlist row, stream URL, channel ID, channel number, group, or country metadata changed.
