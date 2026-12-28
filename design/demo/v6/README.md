# Rahnuma Sabre demo v6

45 seconds, 1920x1080, 30 fps, silent. No caption bar, no slide deck: every
word is part of the frame, and the UI itself carries the numbers.

## Beats

1. Hook (0-4 s): "Every broker shows today's price. Rahnuma shows what it cost you."
2. Ledger (4-10.5 s): sample PKR 2,500,000 portfolio, five holdings, FIRE progress.
3. Fusion strip (10.5-17 s): ten marks, two columns, sparklines and daily deltas.
4. Compare graph (17-26.5 s): KSE-100, S&P 500, GOLD, BRENT and US REAL ESTATE,
   indexed to 100, with the KSE-100 dip and rebound.
5. PKR 0 and the rulebook (26.5-32.5 s): 27 entries, sourced and dated.
6. Advisory (32.5-38 s): question, streamed answer, privacy line.
7. PMEX snapshot (38-41.5 s): "SNAPSHOT 2026-11-04 · LIVE FEED BLOCKED" and search.
8. Close (41.5-45 s): wordmark, repo, build 17, sample-data note.

## Data

- Portfolio and market marks are hypothetical sample values, labelled in-frame.
- Rules are the real sourced entries: PSX Annexure-III 23 Sep 2026, Nafa App
  Store listing 10 Dec 2026 plus the TBT podcast, NCCPL 5 Aug 2025.
- PMEX rows are the bundled 2026-11-04 snapshot; the badge states the live feed
  was blocked.
- Font: Inter (OFL), `assets/InterVariable.ttf`.

## Render

```bash
python3 design/demo/v6/render_v6.py --out design/demo/rahnuma-demo-v6.mp4
python3 design/demo/v6/render_v6.py --stills 6.0 16.0 25.0
```

The renderer draws every frame with Pillow and pipes raw RGB to ffmpeg
(libx264, crf 18, yuv420p, faststart). Scene changes are a moving emerald
wipe that ends in the node from the app icon; there are no crossfades and no
bottom caption box.
