# Rahnuma Sabre demo v7

45 seconds, 1920x1080, 30 fps, silent. Same length as v6, no caption bar.

## Changes from v6

- Intro now opens on the Rahnuma Sabre logo, the wordmark, and the codename
  expansion from `CLAUDE.md`: **SABRE = Strategic Advisory for Budget, Returns
  & Equity**.
- The `PKR 0` beat is gone. It was the app price and read like a portfolio
  number; the rulebook scene now leads with "Every rule, sourced." and the 27
  dated entries.
- The advisory beat is now **The council debates.** Three voices from
  `COUNCIL_DEBATE_PERSONAS` (Warren Buffett, Charlie Munger, Michael Burry)
  answer one question in their own review cards, then Rahnuma synthesises.
  Each card is labelled "AI PERSONA · NOT THE PERSON" and the synthesis ends
  "No buy. No sell. No hold." The wider nine-voice roster sits below.
- Outro carries the logo, wordmark, SABRE expansion, tagline, repo, build 17,
  and the sample-data note.

## Beats

1. Intro (0-4.5 s): logo + SABRE expansion, then the hook.
2. Ledger (4.5-10.5 s): sample PKR 2,500,000 portfolio, five holdings,
   FIRE progress.
3. Fusion strip (10.5-16.5 s): ten marks, two columns, sparklines and deltas.
4. Compare graph (16.5-25 s): KSE-100, S&P 500, GOLD, BRENT and US REAL ESTATE,
   indexed to 100, with the KSE-100 dip and rebound.
5. Rulebook (25-30 s): 27 entries, sourced and dated.
6. Council debate (30-38 s): three reviews, convergence, synthesis, nine-voice
   roster, no-directive guard note.
7. PMEX snapshot (38-41.5 s): "SNAPSHOT 2026-11-04 · LIVE FEED BLOCKED" and
   search.
8. Close (41.5-45 s): logo, wordmark, SABRE expansion, repo, build 17.

## Data

- Portfolio, market marks and council lines are hypothetical sample text,
  labelled in-frame.
- Rules are the real sourced entries: PSX Annexure-III 23 Sep 2026, Nafa App
  Store listing 10 Dec 2026 plus the TBT podcast, NCCPL 5 Aug 2025.
- Council personas match the app: `COUNCIL_DEBATE_PERSONAS` is Buffett, Munger,
  Burry, then a Rahnuma synthesis. The app's guard runs on every response.
- Font: Inter (OFL), `assets/InterVariable.ttf`.

## Render

```bash
python3 design/demo/v7/render_v7.py --out design/demo/rahnuma-demo-v7.mp4
python3 design/demo/v7/render_v7.py --stills 1.0 33.0 36.0 43.5
```

The renderer draws every frame with Pillow and pipes raw RGB to ffmpeg
(libx264, crf 18, yuv420p, faststart). Scene changes are a moving emerald
wipe that ends in the node from the app icon.
