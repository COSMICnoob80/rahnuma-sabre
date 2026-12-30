"""Rahnuma Sabre demo v8 — 45-second motion-graphics product film.

No bottom caption bar. Every word is part of the frame. Hypothetical sample
portfolio and sample market marks; real product copy and real sourced rules.
V8: portraits for the three council voices, larger subheads, portraits in the
close, same 45.0 s length and layout.
Built for 1920x1080, 30 fps, silent (soundtrack optional).
"""

from __future__ import annotations

import argparse
import math
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageChops, ImageDraw, ImageFont, ImageOps

W, H, FPS = 1920, 1080, 30
HERE = Path(__file__).resolve().parent
ASSETS = HERE / "assets"
OUT = HERE.parent / "rahnuma-demo-v8.mp4"
ROOT = HERE.parents[2]
LOGO_SRC = ROOT / "assets" / "icon.png"

FONT_UI = ASSETS / "InterVariable.ttf"
MONO = "/usr/share/fonts/TTF/DejaVuSansMono.ttf"
MONO_BOLD = "/usr/share/fonts/TTF/DejaVuSansMono-Bold.ttf"

BG = (5, 9, 13)
SURFACE1 = (15, 21, 28)
SURFACE2 = (24, 32, 41)
SURFACE3 = (33, 43, 54)
LINE = (33, 42, 52)
INK = (231, 236, 240)
DIM = (142, 154, 166)
FAINT = (96, 108, 120)
ACCENT = (58, 221, 158)
BLUE = (103, 170, 237)
AMBER = (221, 176, 73)
RED = (255, 105, 109)
PURPLE = (167, 139, 250)

_FONTS: dict = {}


def ui(size: int, weight: int = 450):
    key = ("ui", size, weight)
    f = _FONTS.get(key)
    if f is None:
        f = ImageFont.truetype(str(FONT_UI), size)
        opsz = min(32, max(14, round(size * 0.62)))
        try:
            f.set_variation_by_axes([opsz, weight])
        except Exception:
            pass
        _FONTS[key] = f
    return f


def mono(size: int, bold: bool = False):
    key = ("mono", size, bold)
    f = _FONTS.get(key)
    if f is None:
        f = ImageFont.truetype(MONO_BOLD if bold else MONO, size)
        _FONTS[key] = f
    return f


def clamp(x, a=0.0, b=1.0):
    return max(a, min(b, x))


def lerp(a, b, t):
    return a + (b - a) * t


def mix(c1, c2, t):
    t = clamp(t)
    return tuple(int(round(lerp(c1[i], c2[i], t))) for i in range(3))


def ease_out_expo(t):
    t = clamp(t)
    return 1.0 if t >= 1 else 1 - 2 ** (-10 * t)


def ease_out_cubic(t):
    t = clamp(t)
    return 1 - (1 - t) ** 3


def ease_in_cubic(t):
    t = clamp(t)
    return t ** 3


def ease_in_out_cubic(t):
    t = clamp(t)
    return 4 * t * t * t if t < 0.5 else 1 - ((-2 * t + 2) ** 3) / 2


def ease_out_back(t, s=1.70158):
    t = clamp(t)
    return 1 + (s + 1) * (t - 1) ** 3 + s * (t - 1) ** 2


def seg(p, a, b):
    if b <= a:
        return 1.0 if p >= b else 0.0
    return clamp((p - a) / (b - a))


def fmt_int(n):
    return f"{int(round(n)):,}"


def fmt_2(n):
    return f"{n:,.2f}"


def text(img, *args, **kw):
    """Draw text with either text(img, x, y, s, ...) or text(img, (x, y), s, ...)."""
    if isinstance(args[0], (tuple, list)):
        xy = args[0]
        s = args[1]
        rest = args[2:]
        return _text(img, xy[0], xy[1], s, *rest, **kw)
    return _text(img, *args, **kw)


def _text(img, x, y, s, size=30, weight=450, color=INK, anchor="la", m=False,
          bold=False, alpha=1.0):
    if not s or alpha <= 0.004:
        return
    xy = (x, y)
    f = mono(size, bold) if m else ui(size, weight)
    if alpha >= 0.996:
        ImageDraw.Draw(img).text(xy, s, font=f, fill=color, anchor=anchor)
        return
    tw = int(f.getlength(s)) + 12
    asc, desc = f.getmetrics()
    th = asc + desc + 12
    layer = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    ImageDraw.Draw(layer).text((6, 6), s, font=f, fill=color + (int(255 * clamp(alpha)),),
                               anchor="la")
    if anchor[0] == "m":
        px = xy[0] - tw / 2
    elif anchor[0] == "r":
        px = xy[0] - tw
    else:
        px = xy[0]
    if anchor[1] == "m":
        py = xy[1] - th / 2
    elif anchor[1] == "b":
        py = xy[1] - th
    else:
        py = xy[1]
    img.paste(layer, (int(px - 6), int(py - 6)), layer)


def text_w(s, size, weight=450, m=False, bold=False):
    f = mono(size, bold) if m else ui(size, weight)
    return f.getlength(s)


def reveal_text(img, x, y, s, size, weight, color, prog, anchor="la", m=False,
                bold=False, rise=44, alpha=1.0):
    prog = clamp(prog)
    if prog <= 0.001 or alpha <= 0.004:
        return
    f = mono(size, bold) if m else ui(size, weight)
    tw = int(f.getlength(s)) + 16
    asc, desc = f.getmetrics()
    th = asc + desc + 16
    layer = Image.new("RGBA", (tw, th), (0, 0, 0, 0))
    ImageDraw.Draw(layer).text((8, 8), s, font=f, fill=color + (255,), anchor="la")
    mask = Image.new("L", (tw, th), 0)
    top = th * (1 - prog)
    ImageDraw.Draw(mask).rectangle([0, int(top), tw, th], fill=255)
    a = ImageChops.multiply(layer.getchannel("A"), mask)
    if alpha < 0.999:
        a = a.point(lambda v: int(v * alpha))
    layer.putalpha(a)
    if anchor[0] == "m":
        px = x - tw / 2
    elif anchor[0] == "r":
        px = x - tw
    else:
        px = x
    py = y + (1 - prog) * rise
    img.paste(layer, (int(px - 8), int(py - 8)), layer)


def paste_layer(base, layer, x, y, alpha=1.0, scale=1.0, anchor="lt"):
    if alpha <= 0.004:
        return
    if abs(scale - 1.0) > 0.002:
        layer = layer.resize(
            (max(1, int(layer.width * scale)), max(1, int(layer.height * scale))),
            Image.LANCZOS,
        )
    if alpha < 0.996:
        a = layer.getchannel("A").point(lambda v: int(v * clamp(alpha)))
        layer = layer.copy()
        layer.putalpha(a)
    px, py = x, y
    if anchor == "mm":
        px -= layer.width / 2
        py -= layer.height / 2
    base.paste(layer, (int(px), int(py)), layer)


def panel_layer(w, h, radius=24, fill=SURFACE1, border=LINE, accent=None,
                accent_w=4, accent_top=True):
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle([(0, 0), (w - 1, h - 1)], radius=radius,
                        fill=fill + (255,), outline=border + (255,), width=2)
    if accent is not None and accent_top:
        d.line([(radius, 2), (w - radius - 1, 2)], fill=accent + (255,),
               width=accent_w)
    return layer, d


def chip(img, x, y, label, color, bg, border=None, size=16, m=True, bold=True,
         alpha=1.0, anchor="la", padx=13, pady=8, radius=None):
    f = mono(size, bold) if m else ui(size, 600)
    tw = f.getlength(label)
    w = int(tw) + 2 * padx
    h = size + 2 * pady + 2
    layer = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    r = h // 2 if radius is None else radius
    d.rounded_rectangle([(0, 0), (w - 1, h - 1)], radius=r, fill=bg + (255,),
                        outline=(border or bg) + (255,), width=1)
    d.text((padx, h / 2), label, font=f, fill=color + (255,), anchor="lm")
    px = x - w if anchor[0] == "r" else (x - w / 2 if anchor[0] == "m" else x)
    paste_layer(img, layer, px, y, alpha=alpha)
    return w, h


# ---------------------------------------------------------------- background

def make_bg():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    for y in range(H):
        t = y / H
        c = (int(8 - 5 * t), int(13 - 8 * t), int(19 - 11 * t))
        d.line([(0, y), (W, y)], fill=c)
    for x in range(0, W, 64):
        d.line([(x, 0), (x, H)], fill=(10, 15, 21))
    for y in range(0, H, 64):
        d.line([(0, y), (W, y)], fill=(10, 15, 21))
    return img


def make_vignette():
    n = 128
    small = Image.new("L", (n, n), 0)
    px = small.load()
    for y in range(n):
        for x in range(n):
            dx = (x - n / 2) / (n / 2)
            dy = (y - n / 2) / (n / 2)
            r = math.sqrt(dx * dx + dy * dy)
            px[x, y] = int(120 * clamp((r - 0.55) / 0.75) ** 1.7)
    mask = small.resize((W, H), Image.BICUBIC)
    ov = Image.new("RGB", (W, H), (0, 0, 0))
    return ov, mask


_GLOW: dict = {}


def radial_glow(radius, color, strength):
    key = (radius, color, round(strength, 3))
    g = _GLOW.get(key)
    if g is None:
        n = 256
        g = Image.new("RGBA", (n, n), (0, 0, 0, 0))
        px = g.load()
        for y in range(n):
            for x in range(n):
                dx = (x - n / 2) / (n / 2)
                dy = (y - n / 2) / (n / 2)
                r = math.sqrt(dx * dx + dy * dy)
                if r < 1:
                    px[x, y] = color + (int(255 * strength * (1 - r) ** 2.2),)
        g = g.resize((radius * 2, radius * 2), Image.BICUBIC)
        _GLOW[key] = g
    return g


BG_IMG = make_bg()
VIG_OV, VIG_MASK = make_vignette()


def canvas(t, glows=()):
    img = BG_IMG.copy()
    for gx, gy, rad, col, strength in glows:
        g = radial_glow(rad, col, strength)
        img.paste(g, (int(gx - rad), int(gy - rad)), g)
    d = ImageDraw.Draw(img)
    for i in range(46):
        speed = 6 + (i % 7) * 3
        x = (i * 173.3 + t * speed) % (W + 120) - 60
        y = (i * 97.7 + math.sin(t * 0.33 + i * 1.7) * 28 + t * 1.5) % H
        r = 1 + (i % 3)
        col = mix(BG, ACCENT if i % 5 == 0 else (170, 190, 210), 0.13 + 0.05 * (i % 3))
        d.ellipse([x - r, y - r, x + r, y + r], fill=col)
    return img


def finish(img):
    img.paste(VIG_OV, (0, 0), VIG_MASK)
    return img


def wrap_text(s, size, weight, width, m=False, bold=False):
    f = mono(size, bold) if m else ui(size, weight)
    words = s.split()
    lines, cur = [], ""
    for w in words:
        test = (cur + " " + w).strip()
        if f.getlength(test) <= width:
            cur = test
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


_LOGO_CACHE: dict = {}


def logo_tile(size):
    key = size
    lay = _LOGO_CACHE.get(key)
    if lay is None:
        icon = Image.open(LOGO_SRC).convert("RGB").resize((size, size), Image.LANCZOS)
        # lift the dark green trajectory in the app icon so it reads on video
        px = icon.load()
        for yy in range(size):
            for xx in range(size):
                rr, gg, bb = px[xx, yy]
                if gg > rr + 10 and gg > bb + 5 and gg > 18:
                    px[xx, yy] = (rr, min(255, int(gg * 1.9) + 36), min(255, int(bb * 1.4) + 6))
        r = int(size * 0.22)
        mask = Image.new("L", (size, size), 0)
        ImageDraw.Draw(mask).rounded_rectangle([(0, 0), (size - 1, size - 1)], radius=r, fill=255)
        lay = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        lay.paste(icon, (0, 0), mask)
        d = ImageDraw.Draw(lay)
        d.rounded_rectangle([(1, 1), (size - 2, size - 2)], radius=r,
                            outline=(52, 66, 78, 255), width=max(2, size // 80))
        _LOGO_CACHE[key] = lay
    return lay


_PORTRAITS = {
    "buffett": (ASSETS / "portraits" / "buffett.jpg", (0.5, 0.30)),
    "munger": (ASSETS / "portraits" / "munger.jpg", (0.5, 0.28)),
    "burry": (ASSETS / "portraits" / "burry.png", (0.5, 0.27)),
}
_PORTRAIT_CACHE: dict = {}


def portrait(name, size=72):
    key = (name, size)
    img = _PORTRAIT_CACHE.get(key)
    if img is None:
        path, centering = _PORTRAITS[name]
        src = Image.open(path).convert("RGB")
        src = ImageOps.fit(src, (size, size), method=Image.LANCZOS, centering=centering)
        gray = ImageOps.grayscale(src)
        duo = ImageOps.colorize(gray, black=(10, 14, 18), white=(224, 230, 236))
        mask = Image.new("L", (size, size), 0)
        ImageDraw.Draw(mask).ellipse([(0, 0), (size - 1, size - 1)], fill=255)
        img = Image.new("RGBA", (size, size), (0, 0, 0, 0))
        img.paste(duo, (0, 0), mask)
        _PORTRAIT_CACHE[key] = img
    return img


# ---------------------------------------------------------------------- data

HOLDINGS = [
    ("MEBL", 30.0, 750000, ACCENT),
    ("OGDC", 22.0, 550000, PURPLE),
    ("LUCK", 18.0, 450000, AMBER),
    ("SYS", 15.0, 375000, BLUE),
    ("ENGRO", 15.0, 375000, RED),
]

PORTFOLIO_VALUE = 2500000

MARKS = [
    ("KSE-100", 166739.28, -0.29, True),
    ("S&P 500", 6420.15, 0.18, True),
    ("NASDAQ", 21340.80, -0.21, True),
    ("Gold XAU", 4152.40, 0.44, True),
    ("Silver", 52.18, -0.12, True),
    ("Copper", 5.21, 0.37, True),
    ("Brent", 74.20, 0.21, True),
    ("USD/PKR", 276.64, -0.03, True),
    ("Gold PKR/Tola", 386136.00, 0.41, True),
    ("KMI-30", 245106.00, -0.18, True),
]

SERIES = [
    ("KSE-100", ACCENT, [100, 103.4, 106.8, 97.2, 101.5, 105.2, 102.8, 109.4,
                         112.8, 110.1, 114.6, 116.9, 118.4]),
    ("S&P 500", BLUE, [100, 101.2, 100.4, 102.1, 103.0, 102.4, 104.2, 105.1,
                       106.3, 107.0, 108.1, 109.0, 112.6]),
    ("GOLD", AMBER, [100, 101.8, 103.2, 102.4, 104.9, 106.2, 107.8, 109.1,
                     110.4, 112.0, 114.3, 116.8, 122.8]),
    ("BRENT", RED, [100, 98.4, 99.2, 97.1, 96.2, 97.8, 96.4, 95.1, 96.6, 95.2,
                    96.1, 95.8, 94.6]),
    ("US REAL ESTATE", PURPLE, [100, 100.6, 101.2, 100.8, 102.1, 103.4, 104.2,
                                105.0, 104.6, 105.8, 106.4, 106.0, 106.2]),
]


def smooth_curve(vals, steps=16):
    pts = [vals[0]] + list(vals) + [vals[-1]]
    n = len(vals)
    out = []
    for i in range(1, len(pts) - 2):
        p0, p1, p2, p3 = pts[i - 1], pts[i], pts[i + 1], pts[i + 2]
        for s in range(steps):
            t = s / steps
            v = 0.5 * (2 * p1 + (-p0 + p2) * t + (2 * p0 - 5 * p1 + 4 * p2 - p3) * t * t
                       + (-p0 + 3 * p1 - 3 * p2 + p3) * t * t * t)
            out.append(((i - 1 + t) / (n - 1), v))
    out.append((1.0, vals[-1]))
    return out


CURVES = [(name, color, smooth_curve(vals)) for name, color, vals in SERIES]

RULES = [
    ("PSX BROKERAGE", "0.15% – 2.5% per side",
     "PSX Regulations Annexure-III · 23 Sep 2026"),
    ("NAFA VIA CHASE", "0.15% per side · Rs 1,000 minimum",
     "App Store listing · 10 Dec 2026 + TBT x Nafa podcast"),
    ("CGT & SUPER TAX", "15% PSX · 5% PMEX · mutual funds 15%",
     "NCCPL notice · 5 Aug 2025"),
]

PMEX_ROWS = [
    ("TOLAGOLD-WED", "420,324.50", "-2.68%", True),
    ("MTOLAGOLD-WED", "421,000.00", "+0.12%", True),
    ("SL1000Z-DE26", "52.26", "—", False),
    ("BRENT10-JA27", "100.41", "—", False),
]


def spark_points(seed, up):
    out = []
    for i in range(9):
        base = 0.5 + (0.045 * i if up else -0.04 * i)
        base += 0.13 * math.sin(seed * 1.31 + i * 1.7) + 0.06 * math.sin(seed * 0.71 + i * 2.9)
        out.append(clamp(base, 0.08, 0.92))
    return out


# -------------------------------------------------------------------- scenes

def scene_intro(p, t):
    img = canvas(t, [(1400, 300, 760, ACCENT, 0.16), (360, 860, 640, BLUE, 0.10)])

    # ---- brand lockup (0-2 s)
    out = 1 - seg(p, 0.36, 0.44)
    if out > 0:
        lp = seg(p, 0.02, 0.22)
        tile = logo_tile(192)
        paste_layer(img, tile, W / 2, 330, alpha=ease_out_expo(lp) * out,
                    scale=0.90 + 0.10 * ease_out_back(lp), anchor="mm")
        reveal_text(img, W / 2, 462, "RAHNUMA SABRE", 104, 800, INK,
                    seg(p, 0.08, 0.28), anchor="ma", rise=42, alpha=out)
        text(img, (W / 2, 594), "SABRE = Strategic Advisory for Budget, Returns & Equity",
             30, 550, (190, 201, 212), anchor="ma", alpha=seg(p, 0.16, 0.34) * out)
        lw = ease_out_expo(seg(p, 0.14, 0.32)) * out
        if lw > 0.002:
            d = ImageDraw.Draw(img)
            d.line([(W / 2 - 280 * lw, 662), (W / 2 + 280 * lw, 662)],
                   fill=mix(BG, ACCENT, 0.8), width=3)

    # ---- hook (2-4.5 s)
    if p >= 0.42:
        d = ImageDraw.Draw(img)
        # line motif
        lp = ease_out_expo(seg(p, 0.46, 0.82))
        lx0, lx1, ly = 120, 120 + 1680 * lp, 690
        if lp > 0.002:
            d.line([(lx0, ly), (lx1, ly)], fill=mix(BG, ACCENT, 0.30), width=18)
            d.line([(lx0, ly), (lx1, ly)], fill=mix(BG, ACCENT, 0.60), width=6)
            d.line([(lx0, ly), (lx1, ly)], fill=ACCENT, width=2)
            r = 9 + 3 * math.sin(t * 3.2)
            d.ellipse([lx1 - 22, ly - 22, lx1 + 22, ly + 22], fill=mix(BG, ACCENT, 0.25))
            d.ellipse([lx1 - r, ly - r, lx1 + r, ly + r], fill=ACCENT)
        if p < 0.60:
            a = seg(p, 0.44, 0.50) * (1 - seg(p, 0.57, 0.60))
            reveal_text(img, 120, 330, "Every broker shows", 104, 680, INK,
                        seg(p, 0.44, 0.56), rise=54, alpha=a)
            reveal_text(img, 120, 462, "today's price.", 104, 680, DIM,
                        seg(p, 0.47, 0.58), rise=54, alpha=a)
        if p >= 0.60:
            a = seg(p, 0.60, 0.64)
            reveal_text(img, 120, 330, "Rahnuma shows", 104, 680, INK,
                        seg(p, 0.60, 0.72), rise=54, alpha=a)
            reveal_text(img, 120, 462, "what it cost you.", 104, 680, INK,
                        seg(p, 0.64, 0.76), rise=54, alpha=a)
            uw = ease_out_expo(seg(p, 0.74, 0.86))
            ux0 = 120 + text_w("what it ", 104, 680)
            ux1 = ux0 + text_w("cost you.", 104, 680)
            uy = 592
            d.line([(ux0, uy), (ux0 + (ux1 - ux0) * uw, uy)], fill=ACCENT, width=6)
            text(img, 120, 730, "The receipt, not the broker.", 24, 550, DIM,
                 alpha=seg(p, 0.78, 0.90))
    return img

def scene_ledger(p, t):
    img = canvas(t, [(1480, 480, 760, ACCENT, 0.14), (260, 300, 620, BLUE, 0.08)])
    # headline left
    reveal_text(img, 120, 290, "What you own.", 74, 700, INK, seg(p, 0.02, 0.22), rise=40)
    a = seg(p, 0.10, 0.30)
    reveal_text(img, 120, 384, "What it earned.", 74, 700, INK, seg(p, 0.10, 0.30), rise=40)
    text(img, 124, 500, "A ledger that lives on your phone.", 24, 500, DIM, alpha=seg(p, 0.22, 0.38))
    text(img, 124, 538, "No account. No server. No cloud.", 23, 500, FAINT, alpha=seg(p, 0.26, 0.42))

    # card
    w, h = 920, 820
    cx, cy = 880, 150
    enter = ease_out_expo(seg(p, 0.08, 0.30))
    off = (1 - enter) * 170
    alpha = seg(p, 0.08, 0.24)
    card, d = panel_layer(w, h, radius=28, fill=SURFACE1, border=LINE, accent=ACCENT, accent_w=4)
    text(card, (30, 26), "SAMPLE PORTFOLIO", 14, 600, ACCENT, m=True)
    chip(card, w - 28, 20, "ON-DEVICE", ACCENT, (16, 44, 36), border=(28, 86, 66),
         size=13, anchor="ra")
    text(card, (30, 70), "Total value", 18, 450, DIM)
    val = PORTFOLIO_VALUE * ease_out_cubic(seg(p, 0.12, 0.30))
    text(card, (30, 94), "PKR " + fmt_int(val), 58, 760, INK, m=True)
    chip(card, w - 30, 96, "+16.8% YTD", ACCENT, (16, 44, 36), border=(28, 86, 66),
         size=17, anchor="ra")
    d.line([(30, 186), (w - 30, 186)], fill=LINE, width=2)
    for i, (sym, pct, amount, col) in enumerate(HOLDINGS):
        rp = seg(p, 0.30 + 0.050 * i, 0.43 + 0.050 * i)
        if rp <= 0:
            continue
        y = 208 + i * 100
        dy = (1 - ease_out_expo(rp)) * 26
        text(card, (30, y + dy), sym, 28, 650, INK, alpha=rp)
        text(card, (30 + text_w(sym, 28, 650) + 14, y + 6 + dy), f"{pct:.1f}%", 20, 500, DIM,
             alpha=rp)
        text(card, (w - 30, y + 2 + dy), fmt_int(amount), 24, 600, INK, anchor="ra", m=True,
             alpha=rp)
        # bar
        bx0, bx1 = 30, w - 30
        by = y + 46 + dy
        d.rounded_rectangle([(bx0, by), (bx1, by + 8)], radius=4, fill=(24, 32, 41))
        bw = (bx1 - bx0) * (pct / 100.0) * ease_out_cubic(rp)
        d.rounded_rectangle([(bx0, by), (bx0 + max(8, bw), by + 8)], radius=4, fill=col)
    # FIRE progress strip
    fp = seg(p, 0.50, 0.64)
    if fp > 0:
        text(card, (30, 690), "FIRE PROGRESS", 13, 600, DIM, m=True, alpha=fp)
        text(card, (w - 30, 686), "64% · target PKR 3.9M", 17, 550, INK, anchor="ra",
             alpha=fp)
        d.rounded_rectangle([(30, 720), (w - 30, 728)], radius=4, fill=(24, 32, 41))
        d.rounded_rectangle([(30, 720), (30 + (w - 60) * 0.64 * ease_out_cubic(fp), 728)],
                            radius=4, fill=ACCENT)
    text(card, (30, h - 32), "sample data · 5 holdings", 15, 400, FAINT, m=True)
    paste_layer(img, card, cx + off, cy, alpha=alpha)
    return img


def sparkline(layer, x, y, w, h, values, color, prog=1.0):
    n = len(values)
    pts = [(x + i / (n - 1) * w, y + h - values[i] * h) for i in range(n)]
    upto = prog * (n - 1)
    draw_pts = []
    for i in range(n):
        if i <= upto:
            draw_pts.append(pts[i])
        else:
            if i > 0 and len(draw_pts) == i:
                f = upto - (i - 1)
                draw_pts.append((lerp(pts[i - 1][0], pts[i][0], f),
                                 lerp(pts[i - 1][1], pts[i][1], f)))
            break
    if len(draw_pts) >= 2:
        d = ImageDraw.Draw(layer)
        d.line(draw_pts, fill=color, width=3, joint="curve")
        ex, ey = draw_pts[-1]
        d.ellipse([ex - 3, ey - 3, ex + 3, ey + 3], fill=color)


def scene_fusion(p, t):
    img = canvas(t, [(320, 260, 760, BLUE, 0.12), (1600, 800, 760, ACCENT, 0.10)])
    reveal_text(img, 120, 58, "The fusion strip.", 68, 700, INK, seg(p, 0.02, 0.22), rise=36)
    text(img, 124, 146, "Indexes, metals, energy and FX — one screen.", 24, 500, DIM,
         alpha=seg(p, 0.16, 0.34))
    chip(img, W - 120, 78, "SAMPLE MARKS", FAINT, SURFACE1, border=LINE, size=13, anchor="ra")

    cw, ch = 816, 116
    for i, (label, value, delta, _) in enumerate(MARKS):
        col = 0 if i < 5 else 1
        row = i % 5
        x = 120 + col * (cw + 48)
        y = 210 + row * (ch + 16)
        rp = seg(p, 0.10 + 0.05 * i, 0.26 + 0.05 * i)
        if rp <= 0:
            continue
        dy = (1 - ease_out_expo(rp)) * 64
        alpha = rp
        hot = i == 0
        layer, d = panel_layer(cw, ch, radius=18,
                               fill=SURFACE2 if hot else SURFACE1,
                               border=(86, 102, 116) if hot else LINE,
                               accent=None, accent_w=0)
        text(layer, (26, 14), label, 22, 600, INK)
        v = value * lerp(0.86, 1.0, ease_out_cubic(rp))
        if value > 1000:
            text(layer, (26, 44), fmt_2(v), 26, 700, INK, m=True)
        else:
            text(layer, (26, 44), f"{v:.2f}", 26, 700, INK, m=True)
        up = delta >= 0
        dstr = ("+" if up else "") + f"{delta:.2f}%"
        chip(layer, cw - 22, 14, dstr, ACCENT if up else RED,
             (16, 44, 36) if up else (48, 22, 25),
             border=(28, 86, 66) if up else (88, 40, 44), size=16, anchor="ra")
        sparkline(layer, cw - 250, 48, 220, 50, spark_points(i + 1, up),
                  ACCENT if up else RED, ease_out_cubic(seg(rp, 0.25, 1.0)))
        paste_layer(img, layer, x, y + dy, alpha=alpha)
    return img


def scene_compare(p, t):
    img = canvas(t, [(1300, 480, 820, ACCENT, 0.13), (320, 820, 640, BLUE, 0.08)])
    reveal_text(img, 120, 56, "Local vs global.", 68, 700, INK, seg(p, 0.02, 0.20), rise=36)
    text(img, 124, 144, "12-month performance, indexed to 100.", 24, 500, DIM,
         alpha=seg(p, 0.14, 0.30))
    chip(img, W - 120, 76, "SAMPLE SERIES", FAINT, SURFACE1, border=LINE, size=13, anchor="ra")

    # chart geometry
    x0, y0, cw, ch = 520, 220, 1280, 650
    ymin, ymax = 90.0, 128.0

    def cy_for(v):
        return y0 + (ymax - v) / (ymax - ymin) * ch

    d = ImageDraw.Draw(img)
    for gy in (100, 110, 120):
        yy = cy_for(gy)
        d.line([(x0, yy), (x0 + cw, yy)], fill=(20, 27, 35), width=1)
        text(img, (x0 - 16, yy - 14), str(gy), 14, 450, FAINT, anchor="ra", m=True)
    months = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    for i, mn in enumerate(months):
        xx = x0 + i / 12 * cw
        text(img, (xx, y0 + ch + 18), mn, 13, 450, FAINT, anchor="ma", m=True)

    q = seg(p, 0.08, 0.72)
    if q > 0.001:
        ss = 2
        layer = Image.new("RGBA", (cw * ss, ch * ss), (0, 0, 0, 0))
        ld = ImageDraw.Draw(layer)
        for name, color, pts in CURVES:
            upto = q * (len(pts) - 1)
            last = min(int(math.floor(upto)), len(pts) - 2)
            frac = upto - last
            segpts = []
            for k in range(last + 1):
                u, v = pts[k]
                segpts.append((u * cw * ss, (ymax - v) / (ymax - ymin) * ch * ss))
            u0, v0 = pts[last]
            u1, v1 = pts[last + 1]
            segpts.append(((u0 + (u1 - u0) * frac) * cw * ss,
                           (ymax - (v0 + (v1 - v0) * frac)) / (ymax - ymin) * ch * ss))
            if len(segpts) >= 2:
                if name == "KSE-100":
                    ld.line(segpts, fill=color + (38,), width=8 * ss, joint="curve")
                ld.line(segpts, fill=color + (255,), width=4 * ss, joint="curve")
                ex, ey = segpts[-1]
                ld.ellipse([ex - 10 * ss / 2, ey - 10 * ss / 2, ex + 10 * ss / 2, ey + 10 * ss / 2],
                           fill=color + (255,))
                ld.ellipse([ex - 20 * ss / 2, ey - 20 * ss / 2, ex + 20 * ss / 2, ey + 20 * ss / 2],
                           outline=color + (90,), width=2 * ss)
        small = layer.resize((cw, ch), Image.LANCZOS)
        img.paste(small, (x0, y0), small)
        if 0 < q < 1:
            sx = int(x0 + q * cw)
            d.line([(sx, y0), (sx, y0 + ch)], fill=mix(BG, ACCENT, 0.30), width=1)

    # legend
    for i, (name, color, vals) in enumerate(SERIES):
        lp = seg(p, 0.06 + 0.035 * i, 0.16 + 0.035 * i)
        y = 250 + i * 66
        if lp <= 0:
            continue
        if name == "KSE-100" and p > 0.74:
            hi = seg(p, 0.74, 0.86)
            hx0 = 108
            d.rounded_rectangle([(hx0, y - 12), (hx0 + 392, y + 48)], radius=12,
                                fill=mix(BG, ACCENT, 0.10 * hi),
                                outline=mix(BG, ACCENT, 0.45 * hi), width=1)
        d.ellipse([124, y + 8, 138, y + 22], fill=color)
        text(img, (152, y), name, 24, 600, INK, alpha=lp)
        pct = (vals[-1] / 100 - 1) * 100
        shown = pct
        sign = "+" if pct >= 0 else "-"
        s = f"{sign}{abs(shown):.1f}%"
        text(img, (492, y - 2), s, 24, 700, color, anchor="ra", m=True, alpha=lp)

    # big callout bottom left
    cp = seg(p, 0.76, 0.90)
    if cp > 0:
        reveal_text(img, 120, 690, "KSE-100", 18, 600, DIM, cp, m=True, rise=16)
        reveal_text(img, 120, 720, "+18.4%", 80, 780, ACCENT, cp, rise=30)
        text(img, 124, 818, "12-month sample return", 18, 500, FAINT, alpha=cp)
    return img


def scene_rules(p, t):
    img = canvas(t, [(1500, 400, 760, AMBER, 0.10), (300, 700, 640, ACCENT, 0.12)])
    reveal_text(img, 120, 150, "Every rule,", 68, 700, INK, seg(p, 0.02, 0.22), rise=40)
    reveal_text(img, 120, 234, "sourced.", 68, 700, ACCENT, seg(p, 0.10, 0.30), rise=40)
    text(img, 124, 338, "A source and a date on every row.", 24, 500, DIM,
         alpha=seg(p, 0.24, 0.40))

    # 27 counter
    cp = seg(p, 0.34, 0.60)
    if cp > 0:
        n = 27 * ease_out_cubic(cp)
        text(img, (120, 392), str(int(n)), 146, 800, ACCENT, m=True)
        text(img, (124, 566), "rules · 12 broker schedules", 20, 500, DIM,
             alpha=seg(cp, 0.4, 1.0))
        text(img, (124, 610), "No account. No server. No card.", 20, 550, INK,
             alpha=seg(p, 0.40, 0.56))
    pill_alpha = seg(p, 0.54, 0.68)
    if pill_alpha > 0:
        pulse = 0.5 + 0.5 * math.sin(t * 5.0)
        chip(img, 124, 682, "CHECK FOR UPDATES", ACCENT, (14, 32, 28),
             border=mix((28, 86, 66), ACCENT, 0.5 * pulse), size=15, alpha=pill_alpha)
        text(img, 124, 734, "watches PSX · SECP · FBR · MUFAP", 16, 500, FAINT, alpha=pill_alpha)

    # rule cards
    cw, ch = 940, 148
    for i, (label, title, src) in enumerate(RULES):
        rp = seg(p, 0.12 + 0.09 * i, 0.28 + 0.09 * i)
        if rp <= 0:
            continue
        off = (1 - ease_out_expo(rp)) * 90
        layer, d = panel_layer(cw, ch, radius=20, fill=SURFACE1, border=LINE,
                               accent=[ACCENT, AMBER, BLUE][i], accent_w=4)
        text(layer, (30, 18), label, 16, 650, [ACCENT, AMBER, BLUE][i], m=True)
        text(layer, (30, 44), title, 28, 650, INK)
        text(layer, (30, 90), src, 18, 450, DIM)
        chip(layer, cw - 26, 18, "DATED", FAINT, SURFACE2, border=LINE, size=12, anchor="ra")
        paste_layer(img, layer, 860 + off, 170 + i * 166, alpha=rp)

    # sweep line across cards
    sw = seg(p, 0.46, 0.84)
    if 0 < sw < 1:
        sy = int(170 + sw * 498)
        d = ImageDraw.Draw(img)
        d.line([(860, sy), (1800, sy)], fill=mix(BG, ACCENT, 0.25), width=18)
        d.line([(860, sy), (1800, sy)], fill=mix(BG, ACCENT, 0.65), width=4)
    return img

def scene_council(p, t):
    img = canvas(t, [(1400, 280, 800, ACCENT, 0.10), (260, 780, 720, PURPLE, 0.10),
                     (960, 560, 900, BLUE, 0.05)])
    reveal_text(img, 120, 46, "The council debates.", 66, 700, INK, seg(p, 0.02, 0.18), rise=34)
    text(img, 124, 128, "Three voices. One synthesis. No buy or sell call.", 24, 500, DIM,
         alpha=seg(p, 0.12, 0.28))
    chip(img, W - 120, 64, "COUNCIL DEBATE", ACCENT, (14, 32, 28), border=(28, 86, 66),
         size=13, anchor="ra")

    # question
    qp = seg(p, 0.05, 0.22)
    if qp > 0:
        qw, qh = 1680, 92
        qlayer, qd = panel_layer(qw, qh, radius=22, fill=SURFACE1, border=LINE)
        text(qlayer, (28, 14), "YOUR QUESTION", 14, 650, ACCENT, m=True)
        q = "My largest holding is 30% of my portfolio. What should I be asking myself?"
        shown = q[: int(len(q) * ease_out_cubic(qp))]
        text(qlayer, (28, 38), shown, 27, 550, INK)
        if qp < 1:
            qd.rectangle([28 + text_w(shown, 27, 550) + 6, 44,
                          28 + text_w(shown, 27, 550) + 10, 74], fill=ACCENT)
        paste_layer(img, qlayer, 120, 166 + (1 - ease_out_expo(qp)) * 30,
                    alpha=seg(p, 0.05, 0.16))

    # three council cards
    cards = [
        ("Warren Buffett", "buffett", "Value · margin of safety",
         "At 30%, ask whether the moat is still there in ten years.", ACCENT),
        ("Charlie Munger", "munger", "Mental models · inversion",
         "Invert: what would make this position a permanent loss?", AMBER),
        ("Michael Burry", "burry", "Tail risk · deep value",
         "The position itself is the tail risk. What is the downside case?", RED),
    ]
    cw, chh = 520, 300
    for i, (name, key, tag, quote, col) in enumerate(cards):
        rp = seg(p, 0.10 + 0.06 * i, 0.24 + 0.06 * i)
        if rp <= 0:
            continue
        x = 120 + i * 580
        y = 290 + (1 - ease_out_expo(rp)) * 44
        layer, d = panel_layer(cw, chh, radius=22, fill=SURFACE1, border=LINE,
                               accent=col, accent_w=4)
        paste_layer(layer, portrait(key, 72), 24, 18, alpha=1.0)
        d.ellipse([22, 16, 98, 92], outline=col, width=3)
        text(layer, (112, 18), name, 30, 700, INK)
        text(layer, (112, 60), tag.upper(), 15, 600, FAINT, m=True)
        qy = 124
        for ln in wrap_text(quote, 27, 550, cw - 56):
            text(layer, (28, qy), ln, 27, 550, INK)
            qy += 37
        done = p > 0.34 + 0.04 * i
        chip(layer, cw - 24, 20, "DONE" if done else "REVIEWING",
             ACCENT if done else DIM, (14, 32, 28) if done else SURFACE2,
             border=(28, 86, 66) if done else LINE, size=13, anchor="ra")
        text(layer, (28, chh - 32), "AI PERSONA · NOT THE PERSON", 14, 550, FAINT, m=True)
        paste_layer(img, layer, x, y, alpha=rp)

    # converging lines
    cp = seg(p, 0.38, 0.50)
    if cp > 0:
        d = ImageDraw.Draw(img)
        for i in range(3):
            cx = 120 + i * 580 + 260
            x1 = lerp(cx, 960, cp)
            y1 = lerp(598, 622, cp)
            d.line([(cx, 598), (x1, y1)], fill=mix(BG, ACCENT, 0.55), width=2)
            d.ellipse([x1 - 4, y1 - 4, x1 + 4, y1 + 4], fill=mix(BG, ACCENT, 0.75))

    # synthesis
    sp = seg(p, 0.42, 0.56)
    if sp > 0:
        sw_, sh_ = 1680, 206
        slayer, sd = panel_layer(sw_, sh_, radius=22, fill=SURFACE2, border=(30, 62, 54),
                                 accent=ACCENT, accent_w=4, accent_top=False)
        sd.line([(2, 24), (2, sh_ - 24)], fill=ACCENT, width=4)
        text(slayer, (30, 18), "RAHNUMA · SYNTHESIS", 15, 650, ACCENT, m=True)
        text(slayer, (sw_ - 28, 18), "Warren Buffett + Charlie Munger + Michael Burry",
             15, 500, DIM, anchor="ra", m=True)
        body = ("The council agrees 30% is the fact. It splits on whether that is "
                "conviction or concentration risk. The balance sheet, the fee and the "
                "tax are the next facts to check.")
        by = 50
        for ln in wrap_text(body, 28, 550, sw_ - 60):
            text(slayer, (30, by), ln, 28, 550, INK)
            by += 35
        text(slayer, (30, sh_ - 40), "No buy. No sell. No hold.", 20, 650, ACCENT)
        paste_layer(img, slayer, 120, 624 + (1 - ease_out_expo(sp)) * 26, alpha=sp)

    # roster: all nine voices
    rp = seg(p, 0.58, 0.74)
    if rp > 0:
        text(img, 124, 842, "THE COUNCIL · 9 VOICES", 14, 600, FAINT, m=True, alpha=rp)
        names = [("Warren Buffett", True), ("Charlie Munger", True),
                 ("Michael Burry", True), ("Peter Lynch", False),
                 ("Ray Dalio", False), ("Jim Simons", False),
                 ("R.F. Habib", False), ("Pakistani Street", False),
                 ("Rahnuma", True)]
        x = 120
        for name, active in names:
            cw_, _ = chip(img, x, 870, name, ACCENT if active else DIM,
                          (14, 32, 28) if active else SURFACE1,
                          border=(28, 86, 66) if active else LINE, size=16,
                          alpha=rp * (1.0 if active else 0.62), m=False,
                          bold=active, padx=11, pady=6)
            x += cw_ + 8

    # privacy line
    pp = seg(p, 0.68, 0.84)
    if pp > 0:
        text(img, 124, 940, "Your ledger stays on your phone. No key, no send.",
             21, 500, DIM, alpha=pp)
        text(img, 124, 972, "Each review passes the no-directive guard before display.",
             18, 450, FAINT, alpha=pp)
        text(img, W - 120, 980, "PORTRAITS: WIKIMEDIA COMMONS · VANDERBILT MEDICINE",
             11, 500, FAINT, anchor="ra", m=True, alpha=pp)
    return img

def scene_pmex(p, t):
    img = canvas(t, [(480, 800, 720, AMBER, 0.10), (1500, 300, 640, BLUE, 0.08)])
    reveal_text(img, 120, 56, "Blocked feed? It says so.", 58, 700, INK, seg(p, 0.02, 0.20), rise=30)
    text(img, 124, 136, "PMEX board · snapshot fallback.", 24, 500, DIM, alpha=seg(p, 0.12, 0.28))

    w, h = 1320, 650
    cx, cy = 300, 200
    enter = ease_out_expo(seg(p, 0.04, 0.22))
    layer, d = panel_layer(w, h, radius=26, fill=SURFACE1, border=LINE, accent=AMBER, accent_w=4)
    text(layer, (30, 24), "PMEX BOARD", 16, 600, DIM, m=True)
    # snapshot badge stamp
    bp = seg(p, 0.10, 0.22)
    if bp > 0:
        chip(layer, w - 30, 20, "SNAPSHOT 2026-11-04 · LIVE FEED BLOCKED", AMBER,
             (44, 34, 14), border=(96, 72, 24), size=15, anchor="ra",
             alpha=bp)
    # search bar
    d.rounded_rectangle([(30, 74), (w - 30, 74 + 58)], radius=14, fill=SURFACE2,
                        outline=LINE, width=1)
    d.arc([(48, 92), (64, 108)], 0, 360, fill=FAINT, width=2)
    d.line([(62, 106), (72, 116)], fill=FAINT, width=2)
    q = "gold"
    typed = q[: int(len(q) * ease_out_cubic(seg(p, 0.30, 0.44)))]
    text(layer, (88, 88), typed, 26, 550, INK)
    if typed != q:
        d.rectangle([88 + text_w(typed, 26, 550) + 4, 90,
                     88 + text_w(typed, 26, 550) + 8, 118], fill=ACCENT)
    # filter chips
    for k, (label, active) in enumerate((("All", True), ("Metals", False), ("Energy", False), ("FX", False))):
        chip(layer, 30 + k * 112, 150, label, ACCENT if active else DIM,
             (14, 32, 28) if active else SURFACE2,
             border=(28, 86, 66) if active else LINE, size=15, anchor="la", m=False)

    # rows
    for i, (name, value, delta, is_gold) in enumerate(PMEX_ROWS):
        rp = seg(p, 0.16 + 0.045 * i, 0.30 + 0.045 * i)
        if rp <= 0:
            continue
        y = 226 + i * 86
        alpha = rp
        if not is_gold:
            alpha *= 1 - seg(p, 0.46 + 0.03 * i, 0.58 + 0.03 * i)
        if alpha <= 0.004:
            continue
        d.line([(30, y - 8), (w - 30, y - 8)], fill=LINE, width=1)
        text(layer, (30, y), name, 26, 650, INK, alpha=alpha)
        text(layer, (30, y + 34), "PKR per tola" if "TOLA" in name else "contract", 15, 450,
             FAINT, alpha=alpha)
        text(layer, (w - 30, y + 2), value, 28, 700, INK, anchor="ra", m=True, alpha=alpha)
        if delta != "—":
            col = ACCENT if delta.startswith("+") else RED
            chip(layer, w - 30, y + 36, delta, col,
                 (16, 44, 36) if col == ACCENT else (48, 22, 25),
                 border=(28, 86, 66) if col == ACCENT else (88, 40, 44),
                 size=15, anchor="ra", alpha=alpha)
        else:
            text(layer, (w - 30, y + 38), "—", 20, 500, FAINT, anchor="ra", m=True, alpha=alpha)
    text(layer, (30, h - 42), "Search works on the snapshot. Stale never looks live.",
         18, 500, DIM, alpha=seg(p, 0.42, 0.58))
    paste_layer(img, layer, cx, cy + (1 - enter) * 40, alpha=seg(p, 0.04, 0.18))
    return img


def scene_close(p, t):
    img = canvas(t, [(1320, 380, 820, ACCENT, 0.16), (280, 800, 620, BLUE, 0.08)])
    # trajectory line
    pts = [(120, 780), (420, 760), (780, 630), (1120, 520), (1460, 340), (1700, 260)]
    sm = smooth_curve([q[1] for q in pts], steps=24)
    total = seg(p, 0.04, 0.52)
    if total > 0:
        d = ImageDraw.Draw(img)
        poly = []
        n = len(sm)
        upto = total * (n - 1)
        for k in range(min(int(upto) + 1, n)):
            u, y = sm[k]
            poly.append((120 + u * (1700 - 120), y))
        if len(poly) >= 2:
            d.line(poly, fill=mix(BG, ACCENT, 0.22), width=22)
            d.line(poly, fill=mix(BG, ACCENT, 0.55), width=7)
            d.line(poly, fill=ACCENT, width=3)
            ex, ey = poly[-1]
            rr = 13 + 3 * math.sin(t * 3.0)
            d.ellipse([ex - 38, ey - 38, ex + 38, ey + 38], fill=mix(BG, ACCENT, 0.22))
            d.ellipse([ex - rr, ey - rr, ex + rr, ey + rr], fill=ACCENT)

    # logo lockup
    lp = seg(p, 0.02, 0.18)
    if lp > 0:
        paste_layer(img, logo_tile(118), 120, 132, alpha=lp,
                    scale=0.92 + 0.08 * ease_out_expo(lp))
    reveal_text(img, 270, 142, "RAHNUMA SABRE", 100, 800, INK, seg(p, 0.08, 0.34), rise=46)
    text(img, 272, 258, "SABRE = Strategic Advisory for Budget, Returns & Equity",
         23, 500, (190, 201, 212), alpha=seg(p, 0.16, 0.38))
    reveal_text(img, 120, 360, "The receipt, not the broker.", 44, 550, ACCENT,
                seg(p, 0.24, 0.48), rise=30)
    text(img, 124, 470, "github.com/COSMICnoob80/rahnuma-sabre", 26, 550, INK, m=True,
         alpha=seg(p, 0.34, 0.56))
    text(img, 124, 516, "build 17 · No buy. No sell. No server.", 22, 500, DIM,
         alpha=seg(p, 0.40, 0.60))
    text(img, 124, 576, "Sample portfolio and market data shown.", 16, 400, DIM,
         alpha=seg(p, 0.48, 0.66))

    # the three council faces in the end card, right side clear of the curve
    cr = seg(p, 0.52, 0.70)
    if cr > 0:
        text(img, 1150, 602, "THE COUNCIL · AI PERSONAS", 15, 600, DIM, m=True, alpha=cr)
        row = [("buffett", "Warren Buffett", "Margin of safety", ACCENT),
               ("munger", "Charlie Munger", "Inversion", AMBER),
               ("burry", "Michael Burry", "Tail risk", RED)]
        for i, (key, name, role, col) in enumerate(row):
            x = 1150 + i * 218
            paste_layer(img, portrait(key, 60), x, 640, alpha=cr)
            d = ImageDraw.Draw(img)
            d.ellipse([x - 2, 638, x + 62, 702], outline=col, width=2)
            text(img, (x, 710), name, 19, 600, INK, alpha=cr)
            text(img, (x, 736), role, 16, 450, DIM, alpha=cr)
    return img

# ------------------------------------------------------------------- timeline

SCENES = [
    ("intro", 4.5, scene_intro),
    ("ledger", 6.0, scene_ledger),
    ("fusion", 6.0, scene_fusion),
    ("compare", 8.5, scene_compare),
    ("rules", 5.0, scene_rules),
    ("council", 8.0, scene_council),
    ("pmex", 3.5, scene_pmex),
    ("close", 3.5, scene_close),
]
STARTS = []
_acc = 0.0
for _, dur, _ in SCENES:
    STARTS.append(_acc)
    _acc += dur
TOTAL = _acc
WIPE = 0.5


def render_scene(i, p, t):
    _, _, fn = SCENES[i]
    return finish(fn(clamp(p), t))


def wipe_frames(a, b, q):
    q = ease_in_out_cubic(q)
    x = int(W * q)
    # 1-D mask: left of the edge shows B, right shows A
    soft = 70
    row = bytearray()
    for px in range(W):
        if px < x - soft:
            row.append(255)
        elif px > x + soft:
            row.append(0)
        else:
            row.append(int(255 * (1 - (px - (x - soft)) / (2 * soft))))
    mask = Image.frombytes("L", (W, H), bytes(row) * H)
    out = Image.composite(b, a, mask)
    d = ImageDraw.Draw(out)
    if 0 < q < 1:
        d.rectangle([x - 60, 0, x + 60, H], fill=mix(BG, ACCENT, 0.10))
        d.rectangle([x - 24, 0, x + 24, H], fill=mix(BG, ACCENT, 0.25))
        d.rectangle([x - 8, 0, x + 8, H], fill=mix(BG, ACCENT, 0.60))
        d.rectangle([x - 2, 0, x + 2, H], fill=ACCENT)
        d.ellipse([x - 26, H / 2 - 26, x + 26, H / 2 + 26], fill=ACCENT)
        d.ellipse([x - 60, H / 2 - 60, x + 60, H / 2 + 60],
                  outline=mix(BG, ACCENT, 0.5), width=2)
    return out


def frame_at(t):
    t = clamp(t, 0, TOTAL - 1e-6)
    for i in range(len(SCENES) - 1):
        b = STARTS[i + 1]
        # The wipe runs from the boundary forward, so the incoming scene is
        # already moving as it is revealed. Nothing is wiped over a blank frame.
        if b <= t < b + WIPE:
            q = (t - b) / WIPE
            a = render_scene(i, 1.0, t)
            pb = (t - b) / SCENES[i + 1][1]
            bb = render_scene(i + 1, pb, t)
            img = wipe_frames(a, bb, q)
            if t < 0.45:
                img = Image.blend(Image.new("RGB", (W, H), (0, 0, 0)), img, clamp(t / 0.45))
            return img
    # find scene
    idx = 0
    for i, (_, _, _) in enumerate(SCENES):
        if t >= STARTS[i]:
            idx = i
    p = (t - STARTS[idx]) / SCENES[idx][1]
    img = render_scene(idx, p, t)
    if t < 0.45:
        img = Image.blend(Image.new("RGB", (W, H), (0, 0, 0)), img, clamp(t / 0.45))
    return img


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills", nargs="*", type=float, default=None)
    ap.add_argument("--out", default=str(OUT))
    ap.add_argument("--fps", type=int, default=FPS)
    args = ap.parse_args()
    if args.stills is not None:
        times = args.stills or [1.5, 3.2, 6.0, 9.5, 13.0, 16.0, 20.0, 25.0, 29.0, 34.0,
                                36.5, 39.5, 43.5]
        outdir = HERE / "stills"
        outdir.mkdir(parents=True, exist_ok=True)
        for t in times:
            im = frame_at(t)
            path = outdir / f"t{t:05.2f}.png"
            im.save(path)
            print("still", path)
        return
    fps = args.fps
    total_frames = int(round(TOTAL * fps))
    print(f"rendering {total_frames} frames ({TOTAL:.1f}s @ {fps}fps) -> {args.out}", flush=True)
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24",
           "-s", f"{W}x{H}", "-r", str(fps), "-i", "-", "-an",
           "-c:v", "libx264", "-preset", "medium", "-crf", "18",
           "-pix_fmt", "yuv420p", "-movflags", "+faststart", args.out]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for n in range(total_frames):
        t = n / fps
        im = frame_at(t)
        proc.stdin.write(im.tobytes())
        if n % 90 == 0:
            print(f"  {n}/{total_frames} ({t:.1f}s)", flush=True)
    proc.stdin.close()
    rc = proc.wait()
    if rc != 0:
        print("ffmpeg failed", rc, file=sys.stderr)
        sys.exit(rc)
    print(f"wrote {args.out} ({Path(args.out).stat().st_size} bytes)", flush=True)


if __name__ == "__main__":
    main()
