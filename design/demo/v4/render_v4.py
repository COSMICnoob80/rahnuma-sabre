#!/usr/bin/env python3
"""Render the Rahnuma Sabre demo v4: the receipt, not the broker.

Caption-driven, no audio track, 1920x1080, 30 fps. Every frame is a crop of a
real app screen captured on 25 December 2026 (design/demo/v4/screens, 1290x2796,
phone viewport at 3x) with the app's own palette: #05090d ground, emerald accent
#3add9e, Inter for UI, DejaVu Sans Mono for telemetry.

    python3 design/demo/v4/render_v4.py
    python3 design/demo/v4/render_v4.py --stills design/demo/v4/stills
    python3 design/demo/v4/render_v4.py --contact design/demo/v4/stills/contact.png
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
SCREENS = HERE / "screens"
ASSETS = HERE / "assets"
OUT = HERE.parent / "rahnuma-demo-v4.mp4"

W, H, FPS = 1920, 1080, 30
BAR_Y = 938
CROP_RATIO = 630 / 1290  # crop height per unit width, 16:9-ish for the 1920x938 area

BG = (5, 9, 13)
BG2 = (14, 19, 25)
LINE = (33, 39, 46)
LINE_STRONG = (48, 57, 66)
INK = (231, 236, 240)
INK_MID = (200, 208, 216)
DIM = (131, 141, 152)
FAINT = (87, 94, 102)
ACCENT = (58, 221, 158)
ACCENT_BORDER = (0, 95, 58)
ACCENT_TINT = (0, 30, 16)
DANGER = (255, 105, 109)
WARN = (221, 176, 73)

FONT_UI = ASSETS / "InterVariable.ttf"
MONO = Path("/usr/share/fonts/TTF/DejaVuSansMono.ttf")
MONO_BOLD = Path("/usr/share/fonts/TTF/DejaVuSansMono-Bold.ttf")

_FONT_CACHE: dict[tuple, ImageFont.FreeTypeFont] = {}


def ui(size: int, weight: int = 450) -> ImageFont.FreeTypeFont:
    key = ("ui", size, weight)
    fnt = _FONT_CACHE.get(key)
    if fnt is None:
        fnt = ImageFont.truetype(str(FONT_UI), size)
        opsz = min(32, max(14, round(size * 0.62)))
        try:
            fnt.set_variation_by_axes([opsz, weight])
        except Exception:
            pass
        _FONT_CACHE[key] = fnt
    return fnt


def mono(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    key = ("mono", size, bold)
    fnt = _FONT_CACHE.get(key)
    if fnt is None:
        fnt = ImageFont.truetype(str(MONO_BOLD if bold else MONO), size)
        _FONT_CACHE[key] = fnt
    return fnt


def clamp(v: float, a: float = 0.0, b: float = 1.0) -> float:
    return max(a, min(b, v))


def smooth(u: float) -> float:
    u = clamp(u)
    return u * u * (3 - 2 * u)


def lerp(a: float, b: float, e: float) -> float:
    return a + (b - a) * e


def mix(c1: tuple[int, int, int], c2: tuple[int, int, int], e: float) -> tuple[int, int, int]:
    return tuple(int(round(lerp(c1[i], c2[i], e))) for i in range(3))


def crop_box(spec: tuple[int, int, int]) -> tuple[int, int, int, int]:
    x, y, w = spec
    h = int(round(w * CROP_RATIO))
    return (x, y, x + w, y + h)


# ── scenes ──────────────────────────────────────────────────────────────────
# start/end are (x, y, width) in the 1290x2796 screen; the camera eases from
# start to end by 62% of the scene and holds the end framing.
SCENES: list[dict] = [
    dict(
        screen="03-dashboard.png",
        start=(0, 480, 1290),
        end=(0, 1010, 1290),
        dur=11.0,
        caption="Every broker shows today's price. Rahnuma keeps what you paid, on your phone.",
    ),
    dict(
        screen="01-portfolio.png",
        start=(0, 300, 1290),
        end=(0, 1450, 1290),
        dur=11.0,
        caption="Rs 86,000 cost basis, held on your phone. The ledger is the source, not the broker's screen.",
    ),
    dict(
        screen="02-xray.png",
        start=(0, 1150, 1290),
        end=(60, 1250, 1170),
        dur=12.0,
        caption="The X-ray reads your own composition: largest holding 41.9%, top five 100%, HHI 0.290.",
    ),
    dict(
        screen="04-costs.png",
        start=(0, 330, 1290),
        end=(20, 1800, 1250),
        dur=12.0,
        caption="PKR 0 for Rahnuma. The Pro seat is PKR 8.9 million a year. Brokerage is 0.15% to 2.5% per side.",
    ),
    dict(
        screen="06-rulebook.png",
        start=(0, 430, 1290),
        end=(0, 1230, 1290),
        dur=12.0,
        caption="Every rule carries its source and the day it was checked. Check for updates watches the pages.",
    ),
    dict(
        screen="07-rulebook-brokers.png",
        start=(0, 430, 1290),
        end=(0, 1760, 1290),
        dur=11.0,
        caption="Twelve broker schedules, each with a source. No ranking. No recommendation.",
    ),
    dict(
        screen="11-rulebook-cgt.png",
        start=(0, 180, 1290),
        end=(0, 1850, 1290),
        dur=11.0,
        caption="CGT 15% on PSX after 1 July 2024, PMEX 5%, mutual funds 15%, and the Section 4C super tax.",
    ),
    dict(
        screen="05-briefing.png",
        start=(0, 600, 1290),
        end=(0, 1515, 1290),
        dur=11.0,
        caption="The briefing restates your plan and your streak. It does not forecast the market.",
    ),
    dict(
        screen="09-command-pmex.png",
        start=(0, 1080, 1290),
        end=(0, 1748, 1290),
        dur=11.0,
        caption="When the live PMEX feed is blocked, the board says snapshot and shows its date. Search still works.",
    ),
    dict(
        screen="10-advisory.png",
        start=(0, 1100, 1290),
        end=(80, 1180, 1130),
        dur=9.0,
        caption="The advisory is optional. No key, no send. Your ledger stays on your phone.",
    ),
    dict(screen=None, dur=8.0, caption="The receipt, not the broker."),
]

TOTAL = sum(s["dur"] for s in SCENES)
_STARTS = []
_acc = 0.0
for _s in SCENES:
    _STARTS.append(_acc)
    _acc += _s["dur"]


def wrap(draw: ImageDraw.ImageDraw, text: str, font, maxw: float) -> list[str]:
    words = text.split()
    lines: list[str] = []
    cur = ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= maxw or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_header(img: Image.Image) -> None:
    d = ImageDraw.Draw(img)
    d.rectangle([0, 0, W, 64], fill=BG)
    d.line([(0, 64), (W, 64)], fill=LINE)
    d.ellipse([70, 25, 84, 39], fill=ACCENT)
    f = ui(24, 700)
    title = "RAHNUMA SABRE"
    d.text((96, 18), title, font=f, fill=INK)
    tw = d.textlength(title, font=f)
    px = 96 + tw + 18
    pf = ui(13, 650)
    pill = "ON-DEVICE"
    pw = d.textlength(pill, font=pf) + 22
    d.rounded_rectangle([px, 20, px + pw, 44], radius=12, fill=ACCENT_TINT, outline=ACCENT_BORDER, width=1)
    d.text((px + 11, 25), pill, font=pf, fill=ACCENT)
    rf = mono(15)
    rt = "ledger \u00b7 rulebook \u00b7 no advice \u00b7 captured 2026-12-25"
    rw = d.textlength(rt, font=rf)
    d.text((W - 72 - rw, 23), rt, font=rf, fill=DIM)


def draw_caption(img: Image.Image, idx: int, scene: dict, p: float, progress: float) -> None:
    d = ImageDraw.Draw(img)
    d.rectangle([0, BAR_Y, W, H], fill=BG)
    d.line([(0, BAR_Y), (W, BAR_Y)], fill=LINE)
    fade = clamp((p - 0.04) / 0.10)
    col = mix(BG, INK, fade)
    f = ui(30, 450)
    lines = wrap(d, scene["caption"], f, 1620)
    y = 958
    for line in lines[:2]:
        d.text((72, y), line, font=f, fill=col)
        y += 40
    ix = f"{idx + 1:02d} / {len(SCENES):02d}"
    mf = mono(16)
    iw = d.textlength(ix, font=mf)
    d.text((W - 72 - iw, 966), ix, font=mf, fill=FAINT)
    # progress track + fill
    d.rectangle([0, H - 6, W, H], fill=(12, 17, 22))
    d.rectangle([0, H - 6, int(W * clamp(progress)), H], fill=ACCENT)


def render_scene(idx: int, p: float, progress: float) -> Image.Image:
    scene = SCENES[idx]
    if scene["screen"] is None:
        img = render_close(p)
        draw_header(img)
        d = ImageDraw.Draw(img)
        d.rectangle([0, H - 6, W, H], fill=(12, 17, 22))
        d.rectangle([0, H - 6, int(W * clamp(progress)), H], fill=ACCENT)
        return img
    src = Image.open(SCREENS / scene["screen"]).convert("RGB")
    e = smooth(clamp(p / 0.62))
    st, en = scene["start"], scene["end"]
    x0, y0, w0 = (lerp(st[i], en[i], e) for i in range(3))
    box = crop_box((int(round(x0)), int(round(y0)), int(round(w0))))
    crop = src.crop(box).resize((W, BAR_Y), Image.LANCZOS)
    img = Image.new("RGB", (W, H), BG)
    img.paste(crop, (0, 0))
    draw_header(img)
    draw_caption(img, idx, scene, p, progress)
    return img


def render_close(p: float) -> Image.Image:
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    a_title = clamp((p - 0.02) / 0.16)
    tcol = mix(BG, INK, a_title)
    d.ellipse([96, 214, 124, 242], fill=mix(BG, ACCENT, a_title))
    d.text((104, 236), "RAHNUMA SABRE", font=ui(108, 760), fill=tcol)
    d.text((108, 372), "The receipt, not the broker.", font=ui(52, 500), fill=mix(BG, INK_MID, clamp((p - 0.08) / 0.16)))
    d.line([(108, 462), (1812, 462)], fill=mix(BG, LINE_STRONG, clamp((p - 0.10) / 0.15)), width=2)
    lines = [
        ("On-device ledger \u00b7 4 holdings \u00b7 Rs 86,000 cost basis", INK_MID),
        ("27 sourced rules, each with a URL and a checked date", INK_MID),
        ("294 tests \u00b7 TypeScript strict \u00b7 MIT \u00b7 PKR 0", INK_MID),
        ("github.com/COSMICnoob80/rahnuma-sabre", ACCENT),
    ]
    y = 520
    for i, (text, col) in enumerate(lines):
        a = clamp((p - 0.16 - i * 0.07) / 0.14)
        d.text((108, y), text, font=ui(32, 450), fill=mix(BG, col, a))
        y += 62
    a_foot = clamp((p - 0.42) / 0.16)
    d.text((108, 890), "Information only. Never a buy or sell call.", font=ui(26, 500), fill=mix(BG, INK_MID, a_foot))
    d.text((108, 946), "Built from real screens captured 25 December 2026.", font=mono(18), fill=mix(BG, DIM, a_foot))
    return img


def scene_at(t: float) -> tuple[int, float]:
    t = clamp(t, 0, TOTAL - 1e-6)
    idx = 0
    for i, start in enumerate(_STARTS):
        if t >= start:
            idx = i
    return idx, t - _STARTS[idx]


_FINAL_CACHE: dict[int, Image.Image] = {}


def final_frame(idx: int) -> Image.Image:
    if idx not in _FINAL_CACHE:
        _FINAL_CACHE[idx] = render_scene(idx, 1.0, (_STARTS[idx] + SCENES[idx]["dur"]) / TOTAL)
    return _FINAL_CACHE[idx]


def render_frame(t: float) -> Image.Image:
    idx, p = scene_at(t)
    img = render_scene(idx, clamp(p / SCENES[idx]["dur"]), t / TOTAL)
    # 0.4 s crossfade from the previous scene's held frame
    if idx > 0 and p < 0.4:
        alpha = smooth(p / 0.4)
        img = Image.blend(final_frame(idx - 1), img, alpha)
    return img


def write_video(out: Path) -> None:
    out.parent.mkdir(parents=True, exist_ok=True)
    n = int(round(TOTAL * FPS))
    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
        "-i", "-",
        "-c:v", "libx264", "-preset", "medium", "-crf", "18", "-pix_fmt", "yuv420p",
        "-movflags", "+faststart", str(out),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    assert proc.stdin is not None
    for i in range(n):
        img = render_frame(i / FPS)
        proc.stdin.write(img.tobytes())
        if i % 300 == 0:
            print(f"frame {i}/{n}  t={i / FPS:6.1f}s", flush=True)
    proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        raise SystemExit(f"ffmpeg exited {rc}")
    print(f"wrote {out}  ({TOTAL:.1f}s, {n} frames)")


def write_stills(outdir: Path) -> None:
    outdir.mkdir(parents=True, exist_ok=True)
    thumbs: list[Image.Image] = []
    for i, scene in enumerate(SCENES):
        img = render_scene(i, 0.72, (_STARTS[i] + 0.72 * scene["dur"]) / TOTAL)
        img.save(outdir / f"{i + 1:02d}.png")
        thumbs.append(img.resize((480, 270), Image.LANCZOS))
    cols = 3
    rows = (len(thumbs) + cols - 1) // cols
    sheet = Image.new("RGB", (480 * cols, 270 * rows), BG2)
    for i, im in enumerate(thumbs):
        sheet.paste(im, ((i % cols) * 480, (i // cols) * 270))
    sheet.save(outdir / "contact.png")
    print(f"stills -> {outdir}  ({len(SCENES)} scenes)")


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills", type=Path, default=None)
    ap.add_argument("--out", type=Path, default=OUT)
    args = ap.parse_args()
    for p, what in ((FONT_UI, "InterVariable.ttf"), (MONO, "DejaVuSansMono.ttf")):
        if not p.exists():
            raise SystemExit(f"missing font {what}: {p}")
    if args.stills:
        write_stills(args.stills)
    else:
        write_video(args.out)


if __name__ == "__main__":
    main()
