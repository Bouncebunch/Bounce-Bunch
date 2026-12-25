# Bounce Bunch race maker
Makes a vertical 1080x1920 race video from a small theme file.

1. Copy the newest file in `themes/` to `themes/YYYY-MM-DD-slug.json`. Remove `seed`; set `winner` (0-3) and a new random `start` number.
2. `pip install cairocffi numpy --break-system-packages`, then `python3 audio.py THEME && python3 render.py THEME` -> `out.mp4`.
3. `./host.sh SLUG` prints a public link to the video.
4. Add the post to `posted.json`.

Theme fields: `out` (always out.mp4), `winner`, `start`, `rings` 4-6, `gap` 1.8-2.4, `gravity` 0-900 (0 = floating), `spin` 0.6-1.6 (negative reverses),
`hook` (max 16 letters), `question` (max 24), `cta` (max 18), `intro_bg`, and four `racers`: `name` (max 9 letters), `color` (four clearly different colours), `hat` (santa, party, crown, leaf or null).
If no race is found, change `start` or go back to the default physics. Font: Archivo Black.
