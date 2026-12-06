#!/usr/bin/env python3
"""Compose 1920x1080 OSH-style demo frames from portrait app screenshots.

Layout per frame (matches the OSH hackathon benchmark):
  - black canvas 1920x1080
  - top-left: RAHNUMA SABRE + green [LIVE] pill (or [DEMO] where feeds are offline)
  - top-right: mono metadata (mode · device · captured timestamp)
  - left: phone screenshot (portrait) at ~1000px tall, subtle border
  - right column: SECTION HEADER (big), subhead (gray), 2-4 bullet lines (white/green)
  - bottom: full-width caption bar, centered white text
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont

W, H = 1920, 1080
BG = (8, 9, 10)
GREEN = (16, 185, 129)
WHITE = (235, 238, 240)
GRAY = (140, 148, 156)
DIM = (90, 97, 105)
BAR = (0, 0, 0)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
F_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")
F_REG = os.path.join(FONT_DIR, "DejaVuSans.ttf")
F_MONO = os.path.join(FONT_DIR, "DejaVuSansMono.ttf")

def font(path, size):
    return ImageFont.truetype(path, size)

def wrap(draw, text, f, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=f) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = w
    if cur: lines.append(cur)
    return lines

def compose(shot_path, out_path, section, subhead, bullets, caption, meta="mode demo · on-device · no server", live=True):
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # header
    d.text((60, 42), "RAHNUMA SABRE", font=font(F_BOLD, 30), fill=WHITE)
    pill_x = 60 + d.textlength("RAHNUMA SABRE", font=font(F_BOLD, 30)) + 18
    pill = "DEMO" if not live else "LIVE"
    pf = font(F_BOLD, 18)
    pw = d.textlength(pill, font=pf) + 28
    d.rounded_rectangle([pill_x, 46, pill_x + pw, 80], radius=17, outline=GREEN, width=2)
    d.text((pill_x + 14, 52), pill, font=pf, fill=GREEN)
    mf = font(F_MONO, 17)
    m1 = meta
    m2 = "captured 2026-12-05 · build v17"
    d.text((W - 60 - d.textlength(m1, font=mf), 42), m1, font=mf, fill=DIM)
    d.text((W - 60 - d.textlength(m2, font=mf), 66), m2, font=mf, fill=DIM)
    d.line([(60, 104), (W - 60, 104)], fill=(30, 33, 36), width=1)

    # phone
    shot = Image.open(shot_path).convert("RGB")
    ph = 880
    pw2 = int(shot.width * ph / shot.height)
    shot = shot.resize((pw2, ph), Image.LANCZOS)
    px, py = 70, 150
    d.rounded_rectangle([px - 10, py - 10, px + pw2 + 10, py + ph + 10], radius=26, outline=(44, 48, 52), width=2)
    img.paste(shot, (px, py))

    # right column
    cx = px + pw2 + 70
    cw = W - 60 - cx
    y = 170
    d.text((cx, y), section.upper(), font=font(F_BOLD, 44), fill=WHITE)
    y += 62
    for line in wrap(d, subhead, font(F_REG, 26), cw):
        d.text((cx, y), line, font=font(F_REG, 26), fill=GRAY); y += 36
    y += 34
    bf = font(F_REG, 27)
    for b in bullets:
        d.text((cx, y), "—", font=bf, fill=GREEN)
        for i, line in enumerate(wrap(d, b, bf, cw - 40)):
            d.text((cx + 40, y), line, font=bf, fill=WHITE)
            y += 36
        y += 10

    # caption bar
    d.rectangle([0, H - 96, W, H], fill=BAR)
    d.line([(0, H - 96), (W, H - 96)], fill=(30, 33, 36), width=1)
    cf = font(F_REG, 30)
    for line in wrap(d, caption, cf, W - 200):
        tw = d.textlength(line, font=cf)
        d.text(((W - tw) / 2, H - 78), line, font=cf, fill=WHITE)

    img.save(out_path, "PNG")
    print("wrote", out_path)

if __name__ == "__main__":
    import json
    spec = json.load(open(sys.argv[1]))
    for beat in spec["beats"]:
        compose(beat["shot"], beat["out"], beat["section"], beat["subhead"], beat["bullets"], beat["caption"], beat.get("meta", spec["meta"]), beat.get("live", False))
