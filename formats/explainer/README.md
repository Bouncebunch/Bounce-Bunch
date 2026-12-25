# Explainer videos
About one minute, vertical 4K (2160x3840), 30 fps: one "how does that work?" question answered with animated drawings, a British narrator and captions.
`examples/2026-12-25-free-kicks` is the video the owner asked for more of.

## Build
1. Copy the example folder to `episodes/YYYY-MM-DD-slug` and work there.
2. `pip install --break-system-packages cairocffi kokoro-onnx soundfile`, and download `kokoro-v1.0.onnx` and `voices-v1.0.bin` from
   https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/ into that folder (never commit them; delete before `git add`).
3. `tts.py`: the script, one line per sentence (voice bm_george, speed about 1.165). Aim for 55-60 s. It writes `tl.json` (timings).
4. `lib.py`: ball, text, captions, arrows, camera, pitch, players. Keep the helpers, add new drawings for the topic, update KEY (yellow caption words).
5. `scenes.py`: one function per scene, timed from T (sentence starts) and E (ends). `python3 scenes.py` draws test frames to `sheet0.jpg` and `sheet1.jpg`: change the times in `ts`, look, fix.
6. `audio.py` (sounds and music made in code), then `python3 render.py` (about 5 minutes) -> `out.mp4`. Delete old `part*.mp4` first.

## Shape
Hook with a surprise in the first 2 seconds, the idea in 2-3 simple steps, a real example, why it matters, a question to end on.
Captions near y=1500 and titles near y=300 (of 1920), so the Shorts buttons don't cover them.
Each video needs new scenes and colours, not the old ones with new words.

## Upload limit (found 25 Dec 2026)
Zapier's free plan allows 5 YouTube uploads in any 24 hours, private ones included. After that the call returns "throttled" and nothing is posted.
The free kicks video hit this at 17:42 on 25 Dec, so it was NOT posted then. Title and description to use:
- The Free Kick That Broke Physics? ⚽ #shorts
- How did Roberto Carlos bend it that much? The science behind the most famous free kick ever.
- tags: football, free kick, roberto carlos, magnus effect, science
