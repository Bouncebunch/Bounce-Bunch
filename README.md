# Bounce Bunch race maker
Makes a vertical 1080x1920 race video from a small theme file.

1. Copy the newest file in `themes/` to `themes/YYYY-MM-DD-slug.json`. Remove `seed`; set `winner` (0-3) and a new random `start` number.
2. `pip install cairocffi numpy --break-system-packages`, then `python3 audio.py THEME && python3 render.py THEME` -> `out.mp4`.
3. `./host.sh SLUG` prints a public link to the video.
4. Add the post to `posted.json`.

Theme fields: `out` (always out.mp4), `winner`, `start`, `rings` 4-6, `gap` 1.8-2.4, `gravity` 0-900 (0 = floating), `spin` 0.6-1.6 (negative reverses),
`hook` (max 16 letters), `question` (max 24), `cta` (max 18), `intro_bg`, and four `racers`: `name` (max 9 letters), `color` (four clearly different colours), `hat` (santa, party, crown, leaf or null).
If no race is found, change `start` or go back to the default physics. Font: Archivo Black.

## Game types
- **Escape** (default): rings with gaps, first one out wins. `rings` 4-6; 4 is clearest and quickest.
- **Last one in** (`"mode":"last"`): one ring, four big characters, anyone who falls out is gone. Extra fields: `out_word` ("IS ASLEEP!"), `win_word`, `win_sub`.
Other fields: `sub` (line under the hook), hats `ears`, `bobble` and `wrap` (sweet wrapper), racer `accent` (a darker colour for very light racers).

## What works (researched 25 Dec 2026)
- The first 1-3 seconds decide it: huge faces and the question on frame one, action within about 1.3 seconds.
- Keep it to roughly 13-20 seconds, with an ending that loops into the start.
- Give people a side to pick and something to argue about: relatable rivals beat plain colours.
- Recurring rivals, standings and running jokes give people a reason to come back.
- YouTube penalises channels whose videos look like one template. Change the game type, theme, colours, joke and pace every time.
- `trends/YYYY-MM-DD.md` holds the plan for each day's three slots; follow it. `spare/` holds finished ideas to use when a slot has no plan.
- `"plural": true` makes captions read properly for teams ("SPURS TAKE THE LEAD").

## Current plan
Daily plan (owner, 25 Dec 18:00, cut to fit Zapier's upload limit): THREE videos: 1 race (11:43) and 2 "In this town" episodes (13:43, 17:43).
Plus 1 explainer video a day (18:23), made by a separate scheduled task: see `formats/explainer/README.md`.
Plus 1 video at about 8:00 of whichever type was most popular the day before (highest average views), made by its own scheduled task (starts 07:43) and logged with format "popular" and a "type" field.
