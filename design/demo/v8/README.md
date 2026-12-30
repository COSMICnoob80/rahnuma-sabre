# Rahnuma Sabre demo v8

45 seconds, 1920x1080, 30 fps, silent. Same 45.0 s length and layout as v7.

## Changes from v7

- The three council cards now carry circular portraits: Warren Buffett,
  Charlie Munger and Michael Burry. They are duotoned to match the film and
  ringed in each voice's accent colour.
- The close repeats the three portraits at bottom right with their names and
  lenses, clear of the rising curve.
- Subheads and card supporting copy are larger: scene subtitles 22 → 24,
  council card lenses 13 → 15, card footers 13 → 14, synthesis labels 14 → 15,
  rule card sources 17 → 18, PMEX subtitle 22 → 24, close roles 15 → 16.
- Portrait credit is in the council frame: "Portraits: Wikimedia Commons ·
  Vanderbilt Medicine". Full credits: `assets/portraits/CREDITS.md`.

## Still true

- No caption box. Every word is in the frame.
- No PKR 0 beat.
- The council is still the three `COUNCIL_DEBATE_PERSONAS` (Buffett, Munger,
  Burry), then Rahnuma synthesis, ending "No buy. No sell. No hold."
- The nine-voice roster remains a single line; it is not nine debaters.
- Everything else is v7: logo + SABRE expansion, ledger, fusion strip, compare
  graph, rulebook, PMEX snapshot, close.

## Data and credits

- Portfolio, market marks and council lines are hypothetical sample text,
  labelled in-frame.
- Rules are the real sourced entries: PSX Annexure-III 23 Sep 2026, Nafa App
  Store listing 10 Dec 2026 plus the TBT podcast, NCCPL 5 Aug 2025.
- Photos: `assets/portraits/CREDITS.md`.
- Font: Inter (OFL), `assets/InterVariable.ttf`.

## Render

```bash
python3 design/demo/v8/render_v8.py --out design/demo/rahnuma-demo-v8.mp4
python3 design/demo/v8/render_v8.py --stills 1.0 36.0 43.5
```
