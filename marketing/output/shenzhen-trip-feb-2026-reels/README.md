# Shenzhen trip (Feb 2026) — 36 short ads (TikTok / Reels / Shorts)

36 vertical 1080x1920 videos (8–30 s) cut from the founders' Lunar New Year 2026 trip photos
and clips in `~/Downloads/shenzhen_trip_2026feb`. They're built to advertise Shenzhen Buddies.
Output goes to `~/Downloads/shenzhen-buddies-sns-videos/`: `NN-slug.mp4` plus `NN-slug.txt`
holding the post caption, a short X version, a fact-check list and a posting tip.

- `engine.py` renders the videos. HTML overlays become transparent PNGs via headless Chrome.
  ffmpeg handles Ken Burns, pans, polaroid cards, split grids, B&W-to-colour, grades,
  xfade transitions, RGB glitch hits on cuts, letterbox, grain and synthesized
  whoosh/hit/ding SFX. Segments are cached in `~/Library/Caches/szb-reels`.
- `videos.py` holds the 36 edits and their captions. They use 12 looks: editorial, bold
  TikTok boxes, neon, camcorder film, Didot luxury, handwritten stickers, terminal/tech,
  red-and-gold Lunar New Year, magazine cover, travel diary, clean/minimal and chalk/quiz.
- Rebuild one video with `python3 engine.py 07`, or all of them with `python3 engine.py`.

Accuracy rules:
- Every place and date on screen comes from the file's GPS and capture time. China time
  is the `mdls` time minus 5 h; QuickTime `creation_time` is true UTC.
- Hong Kong footage is labelled as Hong Kong, and no video implies we guide there.
- Offer copy matches the live site: free during the pilot, 2 or 3 hours, six experiences,
  "no card, no deposit".

Left out on purpose: the passport, the chat screenshot, receipts, the TV broadcast clips
(copyright), the luggage clip, capsule toys showing licensed characters, and the close-up
crowd clip.

No music is baked in. Add a trending sound in-app when posting.
