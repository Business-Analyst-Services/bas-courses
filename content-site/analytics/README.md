# Analytics data for the content site

The Analytics view on content.business-analyst.services shows only items from the content calendar.
build.py joins these files to the calendar by calendar id (for example `linkedin|2026-12-29|extra`) and drops anything that doesn't match a calendar item that has gone out.

- `metrics.json`: `{"read_at": ISO time, "posts": {"<calendar id>": [{platform, label, format, views, reactions, comments, shares, link}]}}`. One entry per upload: a YouTube Short and full version are two entries on one calendar id. Use null for a number that couldn't be read, never 0. LinkedIn views are impressions.
- `channels.json`: `[{platform, account, followers, status ("Collected" | "Not collected"), collected (ISO time), note}]`.
- `comments.json`: comments on calendar posts where the commenter spoke last: `[{id, calendar_id, platform, from, preview, received (ISO time), link}]`. Comments are already public on the platforms; no direct messages.
- `history.json`: `[{date, platform, followers}]`, one row per channel per day.
