#!/usr/bin/env python3
"""Render the Rahnuma Sabre demo v5 in the Outbreak Sentinel v3 pattern.

Full-frame recreated app UI, caption-driven, no audio. Each scene draws its
own page with a progressive reveal (REVEAL_SPAN of the scene), then holds; the
rulebook scene ends on one magnification move, like Outbreak's money scene.
Every figure is the app's own: four holdings, Rs. 86,000 cost basis, 27 sourced
rulebook entries, 294 tests, and the live Gemini answer captured 26 Dec 2026.

    python3 design/demo/v5/render_v5.py
    python3 design/demo/v5/render_v5.py --stills design/demo/v5/stills
"""
from __future__ import annotations

import argparse
import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
ASSETS = HERE / "assets"
OUT = HERE.parent / "rahnuma-demo-v5.mp4"

W, H, FPS = 1920, 1080, 30
MARGIN_X = 120
SHELL_W = W - 2 * MARGIN_X
MAST_DIVIDER_Y = 150
BODY_TOP = 170
CAPTION_TOP = 956
BODY_BOT = 916
REVEAL_SPAN = 0.55

ZOOM_MAX = 1.5
ZOOM_RAMP_S = 0.5
ZOOM_HOLD_S = 8.5
ZOOM_TOTAL_S = ZOOM_RAMP_S + ZOOM_HOLD_S
ZOOM_BOX = (MARGIN_X, 162, W - MARGIN_X, BODY_BOT)

CAPTION_SIZE = 30
CAPTION_LEAD = 42

# Rahnuma Sabre palette (src/theme/colors.ts)
BG = (5, 9, 13)
SURFACE1 = (14, 19, 25)
SURFACE2 = (22, 29, 36)
SURFACE3 = (33, 39, 46)
LINE = (33, 39, 46)
LINE_STRONG = (48, 57, 66)
INK = (231, 236, 240)
INK_MID = (200, 208, 216)
INK_DIM = (131, 141, 152)
INK_FAINT = (87, 94, 102)
ACCENT = (58, 221, 158)
ACCENT_BORDER = (0, 95, 58)
ACCENT_TINT = (0, 30, 16)
DANGER = (255, 105, 109)
WARNING = (221, 176, 73)
INFO = (103, 170, 237)
PURPLE = (167, 139, 250)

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


def mix(a, b, f):
    f = max(0.0, min(1.0, f))
    return tuple(int(a[i] + (b[i] - a[i]) * f) for i in range(3))


def ease(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3.0 - 2.0 * t)


def wrap(text: str, fnt, max_w: int) -> list[str]:
    words, lines, cur = (text or "").split(), [], ""
    for w in words:
        trial = f"{cur} {w}".strip()
        if fnt.getlength(trial) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def trunc(s: str, fnt, max_w: int) -> str:
    s = s or ""
    if fnt.getlength(s) <= max_w:
        return s
    while s and fnt.getlength(s + "...") > max_w:
        s = s[:-1]
    return s.rstrip() + "..."


def wrap_clamped(text: str, fnt, max_w: int, max_lines: int) -> list[str]:
    lines = wrap(text, fnt, max_w)
    if len(lines) <= max_lines:
        return lines
    kept = lines[:max_lines]
    tail = " ".join(lines[max_lines - 1:])
    kept[-1] = trunc(tail, fnt, max_w)
    return kept


_CURRENT = {"i": 0}
_SCENE_N: dict[int, int] = {}


class Frame:
    """Progressive reveal: every draw call takes the next reveal slot."""

    _counting = False
    _count = 0

    def __init__(self, img, p: float):
        self.img = img
        self.d = ImageDraw.Draw(img)
        self.p = p
        self.n = max(1, _SCENE_N.get(_CURRENT["i"], 16))
        self._shown = 0

    def _reveal(self) -> float:
        idx = self._shown
        self._shown += 1
        if Frame._counting:
            Frame._count += 1
            return 1.0
        step = 1.0 / (self.n + 1)
        start = idx * step
        pe = min(1.0, self.p / REVEAL_SPAN)
        if pe < start:
            return 0.0
        return min(1.0, (pe - start) / max(step * 0.6, 1e-6))

    def _visible(self, a: float) -> bool:
        return (not Frame._counting) and a > 0

    def text(self, xy, s, size=25, color=INK, weight=450, mono_bold=False,
             telemetry=False, anchor="la"):
        a = self._reveal()
        if self._visible(a):
            fnt = mono(size, mono_bold) if telemetry else ui(size, weight)
            self.d.text(xy, s, font=fnt, fill=mix(BG, color, a), anchor=anchor)
        return size

    def panel(self, box, border=LINE, fill=SURFACE1, radius=16, width=2,
              top_edge=None, left_edge=None, edge_w=6, edge_inset=2):
        a = self._reveal()
        if not self._visible(a):
            return
        x0, y0, x1, y1 = box
        self.d.rounded_rectangle([(x0, y0), (x1, y1)], radius=radius,
                                 outline=mix(BG, border, a),
                                 fill=mix(BG, fill, a), width=width)
        if top_edge is not None:
            self.d.line([(x0 + radius + edge_inset, y0 + edge_w / 2 - 1),
                         (x1 - radius - edge_inset, y0 + edge_w / 2 - 1)],
                        fill=mix(BG, top_edge, a), width=edge_w)
        if left_edge is not None:
            self.d.line([(x0 + edge_w / 2 - 1, y0 + radius),
                         (x0 + edge_w / 2 - 1, y1 - radius)],
                        fill=mix(BG, left_edge, a), width=edge_w)

    def rect(self, box, color, radius=0):
        a = self._reveal()
        if not self._visible(a):
            return
        if radius:
            self.d.rounded_rectangle(box, radius=radius, fill=mix(BG, color, a))
        else:
            self.d.rectangle(box, fill=mix(BG, color, a))

    def line(self, pts, color, width=2):
        a = self._reveal()
        if not self._visible(a):
            return
        self.d.line(pts, fill=mix(BG, color, a), width=width)

    def hline(self, x0, x1, y, color=LINE, width=1):
        self.line([(x0, y), (x1, y)], color, width)

    def chip(self, xy, s, fg=INK_DIM, bg=None, border=LINE, size=17,
             padx=10, pady=4, telemetry=True, draw=True):
        fnt = mono(size) if telemetry else ui(size)
        x, y = xy
        h = size + 2 * pady + 4
        w = int(fnt.getlength(s)) + 2 * padx
        if not draw:
            return w, h
        a = self._reveal()
        if self._visible(a):
            fill = bg if bg is not None else SURFACE1
            self.d.rounded_rectangle([(x, y), (x + w, y + h)], radius=6,
                                     outline=mix(BG, border, a),
                                     fill=mix(BG, fill, a), width=1)
            self.d.text((x + padx, y + pady + 1), s, font=fnt,
                        fill=mix(BG, fg, a))
        return w, h


class Measure(Frame):
    def __init__(self):
        self.img = None
        self.d = None
        self.p = 1.0
        self._shown = 0
        self.bottom = 0
        self.right = 0

    def text(self, xy, s, size=25, color=INK, weight=450, mono_bold=False,
             telemetry=False, anchor="la"):
        self.bottom = max(self.bottom, xy[1] + int(size * 1.3))
        return size

    def panel(self, box, border=LINE, fill=SURFACE1, radius=16, width=2,
              top_edge=None, left_edge=None, edge_w=6, edge_inset=2):
        self.bottom = max(self.bottom, box[3])
        self.right = max(self.right, box[2])

    def rect(self, box, color, radius=0):
        self.bottom = max(self.bottom, box[3])

    def line(self, pts, color, width=2):
        self.bottom = max(self.bottom, max(p[1] for p in pts))

    def chip(self, xy, s, fg=INK_DIM, bg=None, border=LINE, size=17,
             padx=10, pady=4, telemetry=True, draw=True):
        fnt = mono(size) if telemetry else ui(size)
        x, y = xy
        h = size + 2 * pady + 4
        w = int(fnt.getlength(s)) + 2 * padx
        if draw:
            self.bottom = max(self.bottom, y + h)
        return w, h


class Captions:
    def __init__(self, subs):
        self.subs = subs

    def draw(self, img, p):
        text = ""
        for start, s in self.subs:
            if p >= start:
                text = s
        d = ImageDraw.Draw(img)
        d.rectangle([(0, CAPTION_TOP - 18), (W, H)], fill=BG)
        d.line([(MARGIN_X, CAPTION_TOP - 18), (W - MARGIN_X, CAPTION_TOP - 18)],
               fill=LINE, width=1)
        if not text:
            return
        fnt = ui(CAPTION_SIZE, 450)
        y = CAPTION_TOP
        for ln in wrap(text, fnt, SHELL_W - 60)[:2]:
            d.text((W // 2, y), ln, font=fnt, fill=INK_MID, anchor="ma")
            y += CAPTION_LEAD


# ── data (the app's own numbers) ─────────────────────────────────────────────
HOLDINGS = [
    ("HBL", 100, 150, 15000, 17.4, "Banks", INFO),
    ("LUCK", 50, 300, 15000, 17.4, "Cement", WARNING),
    ("MEBL", 200, 180, 36000, 41.9, "Banks", ACCENT),
    ("OGDC", 100, 200, 20000, 23.3, "E&P", PURPLE),
]
HOLDINGS_BY_WEIGHT = [HOLDINGS[2], HOLDINGS[3], HOLDINGS[0], HOLDINGS[1]]
SECTORS = [("Banks", 59.3, ACCENT), ("E&P", 23.3, PURPLE), ("Cement", 17.4, WARNING)]

RULEBOOK = [
    ("PSX brokerage commission", "0.15% or 3 paisa/share, whichever higher, up to 2.5% per side",
     "PSX Regulations Annexure-III · 23 Sep 2026 · checked 25 Dec 2026", False),
    ("Chase Securities via Nafa", "0.15% per side; Rs 1,000 minimum; no account fee; Raast",
     "App Store listing · 10 Dec 2026; TBT x Nafa podcast · Dec 2026", True),
    ("AKD Securities", "Rs 0.03/share to Rs 4.99; Rs 0.05/share or 0.15% from Rs 5",
     "AKD Commission Structure PDF · OCR · checked 25 Dec 2026", False),
    ("KTrade Securities", "Classic 0.03/share to Rs 20, 0.15% above; Premier 0.25%; Premier-I 0.20%",
     "KTrade · checked 25 Dec 2026", False),
    ("Foundation Securities", "Edge Prime: Rs 0.05/share or 0.17% from Rs 2.00",
     "Foundation commission slab PDF · checked 25 Dec 2026", False),
    ("Standard Capital", "Rs 0.03/share to Rs 10; Rs 0.05/share or 0.15% above",
     "Standard Capital · checked 25 Dec 2026", False),
    ("CGT on PSX after 2024-07-01", "Flat 15% · PMEX 5% · mutual funds 15% · Section 4C",
     "NCCPL notice 2025-08-05; Finance Act 2025", False),
    ("PSX TREC holder registry", "286 TREC holders, 210 active",
     "PSX list · 10 Dec 2026 · checked 25 Dec 2026", False),
]

WATCHED = [
    ("PSX Regulations", "PSX Annexure-III · 23 Sep 2026"),
    ("PSX TREC list", "286 holders, 210 active · 10 Dec 2026"),
    ("NCCPL / FBR", "CGT notice 5 Aug 2025; Finance Act 2025"),
    ("MUFAP", "daily NAV report · AMC registry"),
    ("CDC / NCCPL fees", "not verified in this build · URL kept"),
]

COUNCIL_CHIPS = ["Auto", "Warren Buffett", "Peter Lynch", "Ray Dalio",
                 "Pakistani Street", "Jim Simons", "Michael Burry",
                 "Charlie Munger", "R.F. Habib", "Council debate"]

QUESTION = ("What is my largest holding and what share of my portfolio is it? "
            "Answer in two short sentences.")
ANSWER = ("Your largest holding is MEBL. It accounts for 41.9% of your total "
          "portfolio value.")


# ── shared components ────────────────────────────────────────────────────────
def chrome(img, scene_label, overall_p, scene_i):
    d = ImageDraw.Draw(img)
    x, y = MARGIN_X, 44
    d.rounded_rectangle([(x - 4, y - 4), (x + 18, y + 18)], radius=7,
                        outline=mix(BG, ACCENT, 0.35), width=2)
    d.rounded_rectangle([(x, y), (x + 14, y + 14)], radius=4, fill=ACCENT)
    title = "Rahnuma Sabre"
    d.text((x + 34, y - 10), title, font=ui(34, 650), fill=INK)
    bx = x + 34 + int(ui(34, 650).getlength(title)) + 24
    label = "on-device"
    bw = int(mono(16).getlength(label)) + 40
    d.rounded_rectangle([(bx, y + 2), (bx + bw, y + 32)], radius=15,
                        outline=mix(BG, ACCENT, 0.40), fill=SURFACE1, width=1)
    d.ellipse([(bx + 12, y + 14), (bx + 18, y + 20)], fill=ACCENT)
    d.text((bx + 26, y + 10), label, font=mono(16), fill=ACCENT)

    d.text((W - MARGIN_X, y - 2),
           "build 17 · 4 holdings · Rs. 86,000 cost basis",
           font=mono(17), fill=INK_FAINT, anchor="ra")
    d.text((W - MARGIN_X, y + 24), "captured 2026-12-26 · PKT",
           font=mono(17), fill=INK_FAINT, anchor="ra")

    sub = ("The receipt, not the broker. An on-device ledger, a sourced rulebook "
           "and an advisory council that never says buy or sell. Information only.")
    d.text((MARGIN_X, y + 40), trunc(sub, ui(19), SHELL_W), font=ui(19),
           fill=INK_DIM)
    d.line([(MARGIN_X, MAST_DIVIDER_Y), (W - MARGIN_X, MAST_DIVIDER_Y)],
           fill=LINE, width=1)

    d.text((MARGIN_X, 1016),
           f"{scene_i + 1:02d} / {len(SCENES):02d}   {scene_label.upper()}",
           font=mono(17), fill=INK_FAINT)
    d.text((W - MARGIN_X, 1016), "github.com/COSMICnoob80/rahnuma-sabre",
           font=mono(17), fill=INK_FAINT, anchor="ra")
    d.rectangle([(MARGIN_X, 1048), (W - MARGIN_X, 1052)], fill=LINE)
    d.rectangle([(MARGIN_X, 1048),
                 (MARGIN_X + int(SHELL_W * overall_p), 1052)], fill=ACCENT)


def rail_rows(f, x, y, w, rows, row_h=40):
    for i, (k, v, col, tel) in enumerate(rows):
        ry = y + i * row_h
        if i:
            f.hline(x, x + w, ry)
        f.text((x, ry + 10), k, 18, INK_DIM)
        f.text((x + w, ry + 10), str(v), 18, col, telemetry=tel, anchor="ra")


def bars(f, x, y, w, pct, color, h=10):
    f.rect((x, y, x + w, y + h), SURFACE3, radius=5)
    f.rect((x, y, x + max(4, int(w * pct / 100.0)), y + h), color, radius=5)


def instruments(f, x0, x1, y, h, cells):
    ratios = [1.15, 1.10, 0.95, 0.95, 0.80]
    f.panel((x0, y, x1, y + h))
    total = sum(ratios)
    cx = x0
    bounds = []
    for r in ratios:
        w = (x1 - x0) * r / total
        bounds.append((cx, w))
        cx += w
    for i, ((label, value, note, tel, col), (cx, cw)) in enumerate(zip(cells, bounds)):
        if i:
            f.line([(cx, y + 12), (cx, y + h - 12)], LINE, 1)
        pad = 22
        f.text((cx + pad, y + 14), label, 15, INK_FAINT, telemetry=True)
        if tel:
            f.text((cx + pad, y + 38), value, 28, col, telemetry=True, mono_bold=True)
        else:
            f.text((cx + pad, y + 40), trunc(value, ui(20, 600), cw - 2 * pad),
                   20, col, 600)
        f.text((cx + pad, y + 76), note, 14, INK_FAINT)


# ── scenes ───────────────────────────────────────────────────────────────────
def scene_open(img, p, S):
    f = Frame(img, p)
    y = BODY_TOP + 40
    y += f.text((MARGIN_X, y), "Rahnuma Sabre", 84, INK, 650) + 24
    y += f.text((MARGIN_X, y), "the receipt, not the broker", 32, INK_DIM) + 26
    cw, ch = f.chip((MARGIN_X, y), "on-device · no account · no server", ACCENT,
                    bg=ACCENT_TINT, border=ACCENT_BORDER, size=22, padx=14,
                    pady=8, telemetry=False)
    y += ch + 30
    for ln in wrap("4 holdings · Rs. 86,000 cost basis · 27 sourced rules · "
                   "294 tests · PKR 0", ui(28), 1180):
        y += f.text((MARGIN_X, y), ln, 28, INK) + 10
    y += 18
    y += f.text((MARGIN_X, y), "INFORMATION ONLY — never a buy or sell call",
                28, WARNING, 600) + 18
    f.text((MARGIN_X, y), "Every number carries its source and the date it was "
                          "checked.", 22, INK_DIM)

    bx = MARGIN_X + 1220
    f.panel((bx, BODY_TOP + 40, W - MARGIN_X, BODY_TOP + 610), radius=16,
            top_edge=ACCENT, edge_w=4)
    f.text((bx + 26, BODY_TOP + 60), "LEDGER SNAPSHOT", 15, ACCENT,
           telemetry=True)
    rail_rows(f, bx + 26, BODY_TOP + 92, W - MARGIN_X - bx - 52, [
        ("holdings", "4", INK, True),
        ("cost basis", "Rs. 86,000", INK, True),
        ("largest", "MEBL 41.9%", ACCENT, True),
        ("HHI", "0.290", INK, True),
        ("sourced rules", "27", INK, True),
        ("broker schedules", "12", INK, True),
        ("tests", "294", ACCENT, True),
        ("build", "17 · v1.0.1", INK_MID, True),
        ("captured", "2026-12-26", INK_FAINT, True),
    ], row_h=48)
    return Captions([
        (0.0, "Rahnuma Sabre — an on-device ledger for Pakistani retail investors."),
        (0.45, "Every number on its screens carries a source and the date it was checked."),
    ])


def scene_ledger(img, p, S):
    f = Frame(img, p)
    y = BODY_TOP
    y += f.text((MARGIN_X, y), "THE LEDGER", 38, INK, 650) + 12
    y += f.text((MARGIN_X, y),
                "what you own, what it cost, and the arithmetic over your own rows",
                24, INK_DIM) + 8
    f.text((MARGIN_X, y),
           "/portfolio · 4 holdings · Rs. 86,000 cost basis · largest MEBL 41.9% · "
           "top five 100.0% · HHI 0.290", 20, INK_FAINT)

    top, bot = 250, 900
    lx1 = MARGIN_X + 1010
    f.panel((MARGIN_X, top, lx1, bot), radius=16, top_edge=ACCENT, edge_w=4)
    f.text((MARGIN_X + 30, top + 22),
           "Your composition — facts from your own ledger.", 26, INK, 600)
    f.text((MARGIN_X + 30, top + 56),
           "Holdings only — no cash rows in this ledger.", 18, INK_FAINT)
    f.text((MARGIN_X + 30, top + 96), "MEBL", 54, INK, 650)
    cw, ch = f.chip((0, 0), "41.9% LARGEST", ACCENT, size=17, draw=False)
    f.chip((MARGIN_X + 30 + int(ui(54, 650).getlength("MEBL")) + 20, top + 108),
           "41.9% LARGEST", ACCENT, bg=ACCENT_TINT, border=ACCENT_BORDER, size=17)
    f.text((lx1 - 30, top + 104), "Rs. 36,000", 28, INK, telemetry=True, anchor="ra")

    cells = [
        ("Largest holding", "41.9%", "MEBL", True, ACCENT),
        ("Top five share", "100.0%", "sum of five", True, INK),
        ("HHI", "0.290", "sum of w²", True, INK),
        ("Holdings", "4", "rows", True, INK),
        ("Cost basis", "Rs. 86,000", "your ledger", True, INK),
    ]
    cy = top + 166
    cw_ = (lx1 - MARGIN_X - 60) // len(cells)
    for i, (label, value, note, tel, col) in enumerate(cells):
        cx = MARGIN_X + 30 + i * cw_
        if i:
            f.line([(cx - 14, cy + 4), (cx - 14, cy + 76)], LINE, 1)
        f.text((cx, cy), label, 14, INK_FAINT, telemetry=True)
        f.text((cx, cy + 24), value, 26, col, telemetry=True, mono_bold=True)
        f.text((cx, cy + 56), note, 14, INK_FAINT)

    wy = top + 280
    f.text((MARGIN_X + 30, wy), "WEIGHTS", 15, INK_FAINT, telemetry=True)
    wy += 26
    for ticker, qty, price, value, pct, sector, col in HOLDINGS_BY_WEIGHT:
        f.text((MARGIN_X + 30, wy), ticker, 21, INK, telemetry=True, mono_bold=True)
        f.text((MARGIN_X + 110, wy + 1), f"{qty} shares @ Rs. {price}", 18, INK_DIM)
        f.text((MARGIN_X + 400, wy), f"Rs. {value:,}", 20, INK, telemetry=True)
        bars(f, MARGIN_X + 580, wy + 3, 330, pct, col, h=10)
        f.text((lx1 - 30, wy), f"{pct:.1f}%", 20, INK, telemetry=True, anchor="ra")
        wy += 36

    sy = wy + 18
    f.text((MARGIN_X + 30, sy), "SECTOR SHARE", 15, INK_FAINT, telemetry=True)
    sy += 26
    for name, pct, col in SECTORS:
        f.text((MARGIN_X + 30, sy), name, 20, INK)
        bars(f, MARGIN_X + 200, sy + 3, 710, pct, col, h=10)
        f.text((lx1 - 30, sy), f"{pct:.1f}%", 20, INK, telemetry=True, anchor="ra")
        sy += 36

    rx0, rx1 = MARGIN_X + 1034, W - MARGIN_X
    f.panel((rx0, top, rx1, top + 220), radius=16, top_edge=ACCENT, edge_w=4)
    f.text((rx0 + 24, top + 20), "NET WORTH", 15, INK_FAINT, telemetry=True)
    f.text((rx0 + 24, top + 44), "Rs. 86,000", 44, INK, 700, telemetry=True)
    f.text((rx0 + 24, top + 108), "Stocks: Rs. 86,000", 20, INK_MID)
    f.text((rx0 + 24, top + 138), "Cash: Rs. 0", 20, INK_MID)
    f.text((rx0 + 24, top + 176), "from your ledger · 26 Dec 2026", 15,
           INK_FAINT, telemetry=True)

    f.panel((rx0, top + 236, rx1, top + 420), radius=16)
    f.text((rx0 + 24, top + 256), "TODAY'S FACTS", 15, INK_FAINT, telemetry=True)
    f.text((rx0 + 24, top + 284), "MEBL · 41.9% of portfolio", 22, INK)
    f.text((rx0 + 24, top + 316), "Top five · 100.0% of portfolio", 22, INK)
    f.text((rx0 + 24, top + 348), "+Rs. 0 unrealized, from your ledger", 19, INK_DIM)
    f.text((rx0 + 24, top + 380), "prices are a separate phone feed", 15,
           INK_FAINT, telemetry=True)

    f.panel((rx0, top + 436, rx1, bot), radius=16)
    f.text((rx0 + 24, top + 456), "SAVINGS RATE THIS MONTH", 15, INK_FAINT,
           telemetry=True)
    f.text((rx0 + 24, top + 480), "0.0%", 40, WARNING, 700, telemetry=True)
    f.text((rx0 + 24, top + 536), "This month: Rs. 0 income, Rs. 0 spent", 18,
           INK_DIM)
    f.text((rx0 + 24, top + 566), "Portfolio gain/loss: +Rs. 0 · +0.00%", 18,
           INK_DIM)

    return Captions([
        (0.0, "The ledger is the source: four holdings, Rs. 86,000 cost basis, all on the phone."),
        (0.28, "The X-ray is arithmetic over your own rows: weights, largest holding, top-five share, HHI."),
        (0.52, "MEBL is 41.9% of the portfolio. Top five 100.0%. HHI 0.290. No score, no forecast."),
        (0.76, "Sector share: Banks 59.3%, E&P 23.3%, Cement 17.4%."),
    ])


def scene_cost(img, p, S):
    f = Frame(img, p)
    y = BODY_TOP
    y += f.text((MARGIN_X, y), "THE COST BAND", 38, INK, 650) + 12
    f.text((MARGIN_X, y),
           "what the alternatives charge, with a source and a date on every figure",
           24, INK_DIM)

    top, bot = 250, 620
    f.panel((MARGIN_X, top, MARGIN_X + 600, bot), radius=16, top_edge=ACCENT,
            edge_w=4)
    f.text((MARGIN_X + 26, top + 22), "WHAT RAHNUMA COSTS", 15, ACCENT,
           telemetry=True)
    f.text((MARGIN_X + 26, top + 54), "PKR 0", 92, INK, 700, telemetry=True)
    x = MARGIN_X + 26
    for chip in ("no account", "no contract", "no server", "no card"):
        cw, ch = f.chip((0, 0), chip, INK_DIM, border=LINE, size=16, draw=False)
        if x + cw > MARGIN_X + 574:
            break
        f.chip((x, top + 180), chip, INK_DIM, border=LINE, size=16)
        x += cw + 8
    f.text((MARGIN_X + 26, top + 236), "The ledger, the rulebook and the calculators",
           22, INK_MID)
    f.text((MARGIN_X + 26, top + 266), "are free. No account, no subscription, no server.",
           22, INK_MID)

    rx0 = MARGIN_X + 624
    f.panel((rx0, top, W - MARGIN_X, bot), radius=16)
    f.text((rx0 + 26, top + 22), "THE ALTERNATIVES", 15, INK_FAINT, telemetry=True)
    rows = [
        ("PRO ADVISORY SEAT (REPORTED)", "$31,980 / year", "PKR 8,943,358 / year", DANGER),
        ("INDIA FAMILY ADVISORY TIER (REPORTED)", "$151,000 / year", "or up to 2.5% of assets", WARNING),
        ("BROKERAGE COMMISSION", "0.15% – 2.5% per side", "floor 0.15% or 3 paisa/share", INK),
        ("CHASE SECURITIES VIA NAFA", "0.15% per side", "Rs 1,000 min · no account fee · Raast", ACCENT),
    ]
    ry = top + 58
    for i, (label, value, note, col) in enumerate(rows):
        if i:
            f.hline(rx0 + 26, W - MARGIN_X - 26, ry)
        f.text((rx0 + 26, ry + 12), label, 15, INK_FAINT, telemetry=True)
        f.text((rx0 + 26, ry + 34), value, 27, col, 600)
        f.text((W - MARGIN_X - 26, ry + 38), note, 17, INK_DIM, telemetry=True,
               anchor="ra")
        ry += 80

    by0, by1 = 640, 900
    f.panel((MARGIN_X, by0, W - MARGIN_X, by1), radius=16)
    f.text((MARGIN_X + 26, by0 + 20), "THE PSX BAND — ANNEXURE-III", 15, ACCENT,
           telemetry=True)
    f.text((MARGIN_X + 26, by0 + 46), "0.15% or 3 paisa/share, whichever higher — "
                                      "up to 2.5% per side", 26, INK, 600)
    sx0, sx1, sy = MARGIN_X + 60, W - MARGIN_X - 60, by0 + 126
    f.rect((sx0, sy, sx1, sy + 16), SURFACE3, radius=8)
    f.rect((sx0, sy, sx0 + int((sx1 - sx0) * 0.36), sy + 16), mix(ACCENT, BG, 0.55),
           radius=8)
    for frac, label in ((0.0, "0.15%"), (0.149, "0.50%"), (0.362, "1.00%"), (1.0, "2.50%")):
        tx = sx0 + int((sx1 - sx0) * frac)
        f.line([(tx, sy - 8), (tx, sy + 24)], LINE_STRONG, 2)
        anchor = "la" if frac < 0.5 else ("ra" if frac > 0.9 else "ma")
        f.text((tx, sy + 34), label, 18, INK_DIM, telemetry=True, anchor=anchor)
    f.line([(sx0, sy - 8), (sx0, sy + 24)], ACCENT, 4)
    f.text((sx0 + 12, sy - 34), "Nafa 0.15%", 18, ACCENT, telemetry=True)
    f.text((sx1, sy - 34), "ceiling 2.5% per side", 18, INK_DIM, telemetry=True,
           anchor="ra")
    cxp = MARGIN_X + 26
    for chip, col in (("PSX Regulations Annexure-III · 23 Sep 2026", ACCENT),
                      ("Nafa App Store listing · 10 Dec 2026", INK_DIM),
                      ("TBT x Nafa podcast · Dec 2026", INK_DIM)):
        cw, ch = f.chip((0, 0), chip, col, border=LINE, size=15, draw=False)
        f.chip((cxp, by0 + 196), chip, col, border=LINE, size=15)
        cxp += cw + 8
    f.text((MARGIN_X + 26, by0 + 228), "No ranking. No recommendation. A price table "
                                       "with a source and a date.", 18, INK_FAINT)

    return Captions([
        (0.0, "The receipt starts with what the alternatives charge."),
        (0.28, "Rahnuma costs PKR 0. The Pro seat is reported at PKR 8.9 million a year."),
        (0.55, "The PSX band is 0.15% or 3 paisa a share, up to 2.5% per side. Source dated 23 September 2026."),
        (0.8, "Nafa is one row: 0.15%, Rs 1,000 minimum, no account fee, Raast. The podcast is cited beside it."),
    ])


def rulebook_base_body(img, p, S):
    f = Frame(img, p)
    y = BODY_TOP
    y += f.text((MARGIN_X, y), "THE RULEBOOK", 38, INK, 650) + 12
    y += f.text((MARGIN_X, y),
                "every number on screen, its source, and the day it was checked",
                24, INK_DIM) + 8
    f.text((MARGIN_X, y),
           "/rulebook · 27 entries · 12 broker schedules · PSX, SECP, NCCPL, MUFAP",
           20, INK_FAINT)

    top, bot = 250, 900
    lx1 = MARGIN_X + 1030
    f.panel((MARGIN_X, top, lx1, bot), radius=16, top_edge=ACCENT, edge_w=4)
    ry = top + 22
    for title, value, source, highlight in RULEBOOK:
        if highlight:
            f.panel((MARGIN_X + 18, ry - 4, lx1 - 18, ry + 54), radius=10,
                    fill=mix(SURFACE2, ACCENT, 0.06), border=ACCENT_BORDER,
                    left_edge=ACCENT, edge_w=4)
        f.text((MARGIN_X + 34, ry), title, 21, ACCENT if highlight else INK, 600)
        f.text((MARGIN_X + 410, ry + 2), trunc(value, ui(18), lx1 - 410 - 30),
               18, INK_MID)
        f.text((MARGIN_X + 410, ry + 26), trunc(source, mono(14), lx1 - 410 - 30),
               14, INK_FAINT, telemetry=True)
        ry += 62
    f.text((MARGIN_X + 34, bot - 34),
           "27 entries · 12 broker schedules · every row carries a URL and a checked date",
           16, INK_FAINT, telemetry=True)

    rx0 = MARGIN_X + 1054
    f.panel((rx0, top, W - MARGIN_X, bot), radius=16)
    f.text((rx0 + 24, top + 22), "CHECK FOR UPDATES", 15, ACCENT, telemetry=True)
    f.panel((rx0 + 24, top + 52, W - MARGIN_X - 24, top + 112), radius=12,
            fill=ACCENT_TINT, border=ACCENT_BORDER, width=1)
    f.text((rx0 + 44, top + 68), "Check for updates", 24, ACCENT, 600)
    wy = top + 128
    for ln in wrap("The source watch checks PSX, SECP, FBR and MUFAP pages and "
                   "writes what changed into the local rulebook.", ui(18),
                   W - MARGIN_X - rx0 - 48):
        f.text((rx0 + 24, wy), ln, 18, INK_DIM)
        wy += 26
    wy += 18
    for name, note in WATCHED:
        f.text((rx0 + 24, wy), name, 19, INK, 600)
        f.text((rx0 + 24, wy + 24), note, 15, INK_FAINT, telemetry=True)
        wy += 58
    f.hline(rx0 + 24, W - MARGIN_X - 24, bot - 70)
    f.text((rx0 + 24, bot - 56), "Every entry carries a URL and a checked date.",
           17, ACCENT)

    return Captions([
        (0.0, "The rulebook is the part that is hard to copy: 27 entries, every one sourced and dated."),
        (0.28, "The PSX band, the broker schedules, CGT, the TREC registry — in one place."),
        (0.52, "Nafa is one row of twelve, with the podcast cited beside the App Store listing."),
        (1.0 - ZOOM_TOTAL_S / 44.0 + 0.001,
         "The source, the date and the note — magnified, never cropped."),
    ])


_PLATE: dict[str, Image.Image] = {}


def rulebook_detail_plate():
    """The Nafa entry at the 1.5x layout, fitted inside ZOOM_BOX."""
    if "img" in _PLATE:
        return _PLATE["img"]
    pw, ph = ZOOM_BOX[2] - ZOOM_BOX[0], ZOOM_BOX[3] - ZOOM_BOX[1]
    img = Image.new("RGB", (pw, ph), BG)
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([(1, 1), (pw - 2, ph - 2)], radius=18, outline=ACCENT,
                        fill=SURFACE1, width=2)
    d.line([(24, 4), (pw - 24, 4)], fill=ACCENT, width=6)
    d.text((60, 36), "RULEBOOK · CHASE SECURITIES VIA NAFA", font=mono(22),
           fill=ACCENT)
    d.text((60, 82), "Chase Securities via Nafa", font=ui(56, 650), fill=INK)
    d.text((60, 166), "0.15% per side", font=ui(72, 700), fill=ACCENT)
    d.text((60, 258), "Rs 1,000 minimum · no account fee · Raast funding",
           font=ui(34, 450), fill=INK)
    d.line([(60, 326), (pw - 60, 326)], fill=LINE, width=1)
    d.text((60, 348), "SOURCE", font=mono(20), fill=INK_FAINT)
    y = 382
    for ln in wrap("Nafa App Store listing, checked 2026-12-10; TBT x Nafa "
                   "(Saad Pasta) podcast, Dec 2026", ui(32), pw - 120):
        d.text((60, y), ln, font=ui(32, 450), fill=INK)
        y += 42
    d.text((60, y + 8), "Source date 2026-12-10 · Checked 2026-12-25",
           font=mono(26), fill=INK_DIM)
    y += 54
    for ln in wrap("The App Store listing is the verified price; the podcast is "
                   "the interview source. A public listing, not an endorsement; "
                   "confirm current terms with the provider.", ui(26), pw - 120):
        d.text((60, y), ln, font=ui(26, 450), fill=INK_DIM)
        y += 36
    d.text((60, ph - 120),
           "https://apps.apple.com/pk/app/nafa-by-tickeranalysts/id6783932932",
           font=mono(24), fill=ACCENT)
    d.rounded_rectangle([(60, ph - 70), (660, ph - 28)], radius=10,
                        outline=ACCENT_BORDER, fill=ACCENT_TINT, width=1)
    d.text((78, ph - 58), "ONE ROW OF TWELVE BROKER SCHEDULES · NO RANKING",
           font=mono(18), fill=ACCENT)
    _PLATE["img"] = img
    return img


def rulebook_detail_frame(img, elapsed):
    plate = rulebook_detail_plate()
    x0, y0, x1, y1 = ZOOM_BOX
    start = 1.0 / ZOOM_MAX
    f = start + (1.0 - start) * ease(elapsed / ZOOM_RAMP_S)
    if f >= 0.999:
        img.paste(plate, (x0, y0))
        return
    w, h = int(round(plate.width * f)), int(round(plate.height * f))
    img.paste(plate.resize((w, h), Image.LANCZOS),
              (x0 + ((x1 - x0) - w) // 2, y0 + ((y1 - y0) - h) // 2))


def scene_rulebook(img, p, S):
    zoom_start = 1.0 - ZOOM_TOTAL_S / S["dur"]
    if Frame._counting or p < zoom_start:
        return rulebook_base_body(img, p, S)
    rulebook_detail_frame(img, (p - zoom_start) * S["dur"])
    ImageDraw.Draw(img).text((MARGIN_X, 124),
                             "rulebook detail — Chase Securities via Nafa",
                             font=mono(19), fill=ACCENT)
    return Captions([
        (0.0, "The rulebook is the part that is hard to copy: 27 entries, every one sourced and dated."),
        (0.28, "The PSX band, the broker schedules, CGT, the TREC registry — in one place."),
        (0.52, "Nafa is one row of twelve, with the podcast cited beside the App Store listing."),
        (zoom_start, "The source, the date and the note — magnified, never cropped."),
    ])


def scene_plan(img, p, S):
    f = Frame(img, p)
    y = BODY_TOP
    y += f.text((MARGIN_X, y), "THE PLAN", 38, INK, 650) + 12
    f.text((MARGIN_X, y),
           "the briefing restates your own plan; it does not forecast the market",
           24, INK_DIM)
    top, bot = 250, 900
    lx1 = MARGIN_X + 910
    f.panel((MARGIN_X, top, lx1, bot), radius=16, top_edge=ACCENT, edge_w=4)
    f.text((MARGIN_X + 28, top + 22), "MORNING BRIEFING", 15, ACCENT, telemetry=True)
    f.text((MARGIN_X + 28, top + 52), "Plan restated", 28, INK, 600)
    f.text((MARGIN_X + 28, top + 100), "SIP due this month", 21, INK_DIM)
    f.text((lx1 - 28, top + 96), "Rs. 12,000", 30, ACCENT, 700, telemetry=True,
           anchor="ra")
    f.text((MARGIN_X + 28, top + 140), "Spare capacity", 21, INK_DIM)
    f.text((lx1 - 28, top + 138), "Rs. 0", 24, INK, telemetry=True, anchor="ra")
    f.text((MARGIN_X + 28, top + 186), "Short of the plan amount this month.",
           21, WARNING, 500)
    f.hline(MARGIN_X + 28, lx1 - 28, top + 230)
    f.text((MARGIN_X + 28, top + 252), "Fixed amount", 19, INK_FAINT, telemetry=True)
    f.text((MARGIN_X + 28, top + 280), "last build 2025-05 · 200.00 units", 21, INK)
    f.text((MARGIN_X + 28, top + 314), "Today at quote —", 21, INK_DIM)
    f.text((MARGIN_X + 28, top + 354),
           "Same rupees, more units — by definition. No forecast stated.", 19, INK_DIM)
    f.hline(MARGIN_X + 28, lx1 - 28, top + 404)
    f.text((MARGIN_X + 28, top + 424), "STREAK", 15, INK_FAINT, telemetry=True)
    f.text((MARGIN_X + 28, top + 452), "1 monthly build · no skips", 28, INK, 600)
    f.text((MARGIN_X + 28, top + 500),
           "When the quote is missing, it says so: no timestamped quote.",
           18, INK_FAINT)

    rx0 = MARGIN_X + 934
    f.panel((rx0, top, W - MARGIN_X, bot), radius=16)
    f.text((rx0 + 28, top + 22), "THE GUARDRAIL", 15, ACCENT, telemetry=True)
    f.text((rx0 + 28, top + 58), "Information only.", 44, INK, 650)
    f.text((rx0 + 28, top + 114), "Never a buy or sell call.", 44, ACCENT, 650)
    x = rx0 + 28
    for chip in ("no buy", "no sell", "no hold", "no target price"):
        cw, ch = f.chip((0, 0), chip, INK_DIM, border=LINE, size=17, draw=False)
        f.chip((x, top + 190), chip, INK_DIM, border=LINE, size=17)
        x += cw + 8
    f.text((rx0 + 28, top + 244), "No direction. No forecast.", 22, INK_MID)
    f.text((rx0 + 28, top + 284),
           "The app never connects to your broker and never places an order.",
           20, INK_DIM)
    f.hline(rx0 + 28, W - MARGIN_X - 28, top + 340)
    f.text((rx0 + 28, top + 362), "YOUR LEDGER STAYS ON YOUR PHONE.", 15,
           ACCENT, telemetry=True)
    py = top + 394
    for ln in wrap("When you press Send in the advisory, your holdings, this "
                   "month's budget and your question go to the AI provider you "
                   "chose. No key, no send.", ui(20), W - MARGIN_X - rx0 - 56):
        f.text((rx0 + 28, py), ln, 20, INK_DIM)
        py += 30
    f.text((rx0 + 28, py + 8), "The source watch fetches public rulebook pages only.",
           17, INK_FAINT)

    return Captions([
        (0.0, "The briefing restates your plan, your units and your streak. It does not forecast the market."),
        (0.4, "Where the data is missing, it says so: no timestamped quote."),
        (0.7, "The guardrail is in the product: information only, never a buy or sell call."),
    ])


def scene_advisory(img, p, S):
    f = Frame(img, p)
    y = BODY_TOP
    y += f.text((MARGIN_X, y), "THE ADVISORY", 38, INK, 650) + 12
    f.text((MARGIN_X, y),
           "your own numbers, a named voice, and a provider you chose; no key, no send",
           24, INK_DIM)
    top, bot = 250, 900
    lx1 = MARGIN_X + 1030
    f.panel((MARGIN_X, top, lx1, bot), radius=16, top_edge=ACCENT, edge_w=4)
    f.text((MARGIN_X + 28, top + 22), "ADVISORY · LIVE ANSWER", 15, ACCENT,
           telemetry=True)
    cw, ch = f.chip((0, 0), "captured 26 Dec 2026", INK_DIM, border=LINE, size=14,
                    draw=False)
    f.chip((lx1 - 28 - cw, top + 16), "captured 26 Dec 2026", INK_DIM, border=LINE,
           size=14)

    f.text((MARGIN_X + 28, top + 68), "YOU", 14, INK_FAINT, telemetry=True)
    qy = top + 94
    for ln in wrap(QUESTION, ui(24), lx1 - MARGIN_X - 70)[:2]:
        f.text((MARGIN_X + 28, qy), ln, 24, INK)
        qy += 32
    f.hline(MARGIN_X + 28, lx1 - 28, qy + 14)

    f.text((MARGIN_X + 28, qy + 36), "AUTO / MICHAEL BURRY", 15, ACCENT,
           telemetry=True)
    ay = qy + 66
    for ln in wrap(ANSWER, ui(32, 550), lx1 - MARGIN_X - 70)[:2]:
        f.text((MARGIN_X + 28, ay), ln, 32, INK, 550)
        ay += 42
    cy = ay + 14
    cx2 = MARGIN_X + 28
    for chip, col, bg, brd in (("Google Gemini", ACCENT, ACCENT_TINT, ACCENT_BORDER),
                                ("gemini-3.1-flash-lite", INK_DIM, SURFACE1, LINE),
                                ("personal build key active", INK_DIM, SURFACE1, LINE)):
        cw, ch = f.chip((0, 0), chip, col, border=brd, size=15, draw=False)
        f.chip((cx2, cy), chip, col, bg=bg, border=brd, size=15)
        cx2 += cw + 8
    fy = cy + 62
    for ln in wrap("The prompt carried the ledger's computed facts: total Rs. 86,000, "
                   "largest holding MEBL 41.9%, top five 100.0%, HHI 0.290.",
                   ui(18), lx1 - MARGIN_X - 56):
        f.text((MARGIN_X + 28, fy), ln, 18, INK_DIM)
        fy += 26
    f.text((MARGIN_X + 28, fy + 8),
           "The guard strips directives before display. The ledger never leaves the phone.",
           18, INK_FAINT)

    rx0 = MARGIN_X + 1054
    f.panel((rx0, top, W - MARGIN_X, bot), radius=16)
    f.text((rx0 + 26, top + 22), "THE COUNCIL", 15, INK_FAINT, telemetry=True)
    cx = rx0 + 26
    ry = top + 54
    for chip in COUNCIL_CHIPS:
        cw, ch = f.chip((0, 0), chip, INK_DIM, border=LINE, size=16,
                        telemetry=False, draw=False)
        if cx + cw > W - MARGIN_X - 26:
            cx = rx0 + 26
            ry += ch + 8
        f.chip((cx, ry), chip, INK_DIM, border=LINE, size=16, telemetry=False)
        cx += cw + 8
    ry += 52
    f.text((rx0 + 26, ry), "Auto picks the best-suited voice for each question.",
           18, INK_DIM)
    ry += 30
    for ln in wrap("Council debate: the Oracle and the Risk Manager answer, then "
                   "Rahnuma synthesises. Uses 3 model calls.", ui(17),
                   W - MARGIN_X - rx0 - 52):
        f.text((rx0 + 26, ry), ln, 17, INK_FAINT)
        ry += 26
    ry += 20
    f.hline(rx0 + 26, W - MARGIN_X - 26, ry)
    ry += 22
    f.text((rx0 + 26, ry), "YOUR LEDGER STAYS ON YOUR PHONE.", 15, ACCENT,
           telemetry=True)
    py = ry + 30
    for ln in wrap("Pressing Send sends your holdings, this month's budget and "
                   "your question to the AI provider you chose (Groq, Gemini or "
                   "OpenRouter). No key, no send.", ui(19), W - MARGIN_X - rx0 - 52):
        f.text((rx0 + 26, py), ln, 19, INK_DIM)
        py += 28
    f.text((rx0 + 26, py + 14),
           "No key configured? The council is off; the ledger, rulebook and "
           "calculators keep working offline.", 17, INK_FAINT)

    return Captions([
        (0.0, "The advisory is optional, and the ledger never leaves the phone."),
        (0.28, "Pressing Send sends your holdings, this month's budget and your question to the provider you chose."),
        (0.55, "Live, on the Gemini key: the largest holding is MEBL, 41.9% of Rs. 86,000."),
        (0.8, "No key, no send. The council is off and the rest of the app still works."),
    ])


def scene_close(img, p, S):
    f = Frame(img, p)
    y = BODY_TOP + 36
    y += f.text((MARGIN_X, y), "Rahnuma Sabre", 72, INK, 650) + 22
    y += f.text((MARGIN_X, y), "The receipt, not the broker.", 32, ACCENT, 500) + 24
    y += f.text((MARGIN_X, y),
                "On-device ledger · 27 sourced rules · 12 broker schedules · "
                "294 tests · MIT · PKR 0", 26, INK_MID) + 12
    y += f.text((MARGIN_X, y), "github.com/COSMICnoob80/rahnuma-sabre", 26,
                ACCENT, 500) + 22
    y += f.text((MARGIN_X, y), "Information only — never a buy or sell call.",
                24, WARNING) + 12
    f.text((MARGIN_X, y),
           "Build 17 · versionCode 17 · captured 26 December 2026 · one live "
           "Gemini answer on the ledger's own numbers.", 20, INK_FAINT)

    cy0 = 560
    f.panel((MARGIN_X, cy0, W - MARGIN_X, cy0 + 180), radius=16)
    cols = [
        ("LEDGER", "on device only", INK),
        ("RULEBOOK", "27 entries, source + date", INK),
        ("COUNCIL", "no key, no send", INK),
        ("ADVICE", "never a buy or sell call", WARNING),
    ]
    cw_col = (W - 2 * MARGIN_X) // 4
    for i, (label, value, col) in enumerate(cols):
        cx = MARGIN_X + i * cw_col
        if i:
            f.line([(cx, cy0 + 18), (cx, cy0 + 162)], LINE, 1)
        f.text((cx + 30, cy0 + 26), label, 15, INK_FAINT, telemetry=True)
        f.text((cx + 30, cy0 + 60), value, 26, col, 600)
        f.text((cx + 30, cy0 + 110), "Rahnuma Sabre", 16, INK_FAINT, telemetry=True)

    instruments(f, MARGIN_X, W - MARGIN_X, BODY_BOT - 100, 100, [
        ("Holdings", "4", "on device", True, INK),
        ("Cost basis", "Rs. 86,000", "your ledger", True, INK),
        ("Sourced rules", "27", "URL + date", True, ACCENT),
        ("Broker schedules", "12", "no ranking", True, INK),
        ("Tests", "294", "tsc strict", True, ACCENT),
    ])
    return Captions([
        (0.0, "Rahnuma Sabre — the receipt that keeps itself correct."),
        (0.5, "The ledger, the rulebook and the council. Built from real data and one live Gemini answer."),
    ])


SCENES = [
    ("cold open", 20.0, scene_open),
    ("the ledger", 48.0, scene_ledger),
    ("the cost band", 38.0, scene_cost),
    ("the rulebook", 44.0, scene_rulebook),
    ("the plan", 30.0, scene_plan),
    ("the advisory", 38.0, scene_advisory),
    ("close", 18.0, scene_close),
]
TOTAL = sum(d for _, d, _ in SCENES)


def measure():
    Frame._counting = True
    for i, (_label, dur, fn) in enumerate(SCENES):
        _CURRENT["i"] = i
        Frame._count = 0
        fn(Image.new("RGB", (W, H), BG), 1.0, {"dur": dur})
        _SCENE_N[i] = Frame._count
    Frame._counting = False
    return _SCENE_N


def render_frame(scene_idx, p, overall_p):
    label, dur, fn = SCENES[scene_idx]
    _CURRENT["i"] = scene_idx
    img = Image.new("RGB", (W, H), BG)
    captions = fn(img, p, {"dur": dur})
    chrome(img, label, overall_p, scene_idx)
    captions.draw(img, p)
    return img


def render_stills(outdir: Path):
    measure()
    outdir.mkdir(parents=True, exist_ok=True)
    for i, (label, dur, fn) in enumerate(SCENES):
        img = render_frame(i, 0.78, sum(d for _, d, _ in SCENES[:i]) / TOTAL)
        img.save(outdir / f"{i + 1:02d}-{label.replace(' ', '-')}.png")
    print(f"stills -> {outdir}")


def build_video(out: Path):
    counts = measure()
    total_frames = sum(int(d * FPS) for _, d, _ in SCENES)
    print(f"reveal counts: {counts}")
    print(f"rendering {total_frames} frames ({TOTAL:.0f}s @ {FPS}fps) -> {out}")
    cmd = [
        "ffmpeg", "-y", "-loglevel", "error",
        "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
        "-i", "-", "-an",
        "-c:v", "libx264", "-crf", "20", "-pix_fmt", "yuv420p",
        "-movflags", "+faststart", str(out),
    ]
    proc = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    done = 0
    try:
        for si, (_label, dur, _fn) in enumerate(SCENES):
            n = int(dur * FPS)
            for i in range(n):
                p = i / max(1, n - 1)
                overall = (done + i) / max(1, total_frames - 1)
                proc.stdin.write(render_frame(si, p, overall).tobytes())
                done += 1
            print(f"  scene {si + 1}/{len(SCENES)} done ({done}/{total_frames})")
    finally:
        proc.stdin.close()
        proc.wait()
    if proc.returncode != 0:
        raise SystemExit(f"ffmpeg failed with {proc.returncode}")
    print(f"wrote {out} ({out.stat().st_size} bytes)")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--stills", type=Path, default=None)
    ap.add_argument("--out", type=Path, default=OUT)
    args = ap.parse_args()
    for path, what in ((FONT_UI, "InterVariable.ttf"), (MONO, "DejaVuSansMono.ttf")):
        if not path.exists():
            raise SystemExit(f"missing {what}: {path}")
    if args.stills:
        render_stills(args.stills)
    else:
        build_video(args.out)


if __name__ == "__main__":
    main()
