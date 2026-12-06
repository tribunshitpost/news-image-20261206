#!/usr/bin/env python3
"""news-image-20261206 — Sunday 6 December 2026 world front page.

Renders entry.png (1024x1024, deterministic, no network) with Pillow.
Every story below happened, was first reported, or was scheduled on
Sunday 6 December 2026 (any time zone). Stories from 4-5 Dec are listed
in the DATE CHECK box as excluded, never as news.

Run:  python3 draw_poster.py   -> writes entry.png next to this file.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (246, 241, 229)
INK = (26, 26, 26)
NAVY = (15, 43, 77)
NAVY2 = (20, 58, 99)
RED = (169, 28, 34)
RED_DK = (127, 20, 25)
GOLD = (198, 148, 23)
TEAL = (15, 118, 110)
BLUE = (29, 78, 216)
GREY = (90, 90, 90)
LIGHT_LINE = (180, 172, 150)
CARD_BG = (255, 253, 247)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf"
SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"

_fonts = {}


def F(path, size):
    key = (path, size)
    if key not in _fonts:
        _fonts[key] = ImageFont.truetype(path, size)
    return _fonts[key]


def wrap(d, text, font, width):
    """Greedy word wrap; returns list of lines that fit `width` px."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if d.textlength(trial, font=font) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def text_block(d, x, y, text, font, fill, width, leading=None, max_lines=None):
    """Draw wrapped text; returns y just below the last line."""
    if leading is None:
        leading = int(font.size * 1.22)
    lines = wrap(d, text, font, width)
    if max_lines:
        lines = lines[:max_lines]
    for ln in lines:
        d.text((x, y), ln, font=font, fill=fill)
        y += leading
    return y


def pill(d, x, y, text, font, fg, bg):
    w = int(d.textlength(text, font=font)) + 10
    h = font.size + 6
    d.rounded_rectangle([x, y, x + w, y + h], radius=3, fill=bg)
    d.text((x + 5, y + 3), text, font=font, fill=fg)
    return w


def num_badge(d, cx, cy, n, r=11, fill=RED, fg=(255, 255, 255)):
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=fill, outline=(255, 255, 255), width=2)
    f = F(SANS_B, 13 if len(str(n)) < 2 else 11)
    tw = d.textlength(str(n), font=f)
    d.text((cx - tw / 2, cy - 7), str(n), font=f, fill=fg)


# ---------------------------------------------------------------- data
# VERIFIED 6 Dec 2026 research (cutoff ~13:15 UTC). Every item happened,
# was first reported, or was scheduled on Sunday 6 December 2026 (any
# time zone). Stories from 4-5 Dec are listed in the DATE CHECK box as
# excluded, never as news. Sources in FOOTER_SRC.
MASTHEAD_SUB = "Hamas chief killed in Gaza \u00b7 Eisenkot\u2019s midnight deadline \u00b7 Barrow leads in Gambia \u00b7 Bondi gathers to remember"

TIMELINE = [
    ("01:00", "Gaza strike"),
    ("02:02", "Mine claim"),
    ("04:00", "Riyadh drones"),
    ("06:00", "Dunne F2 title"),
    ("10:00", "Gambia 64% in"),
    ("13:00", "F1 lights out"),
]

STATS = [
    ("49.9%", "Barrow lead, 64% counted"),
    ("227,642", "Cyprus voters, 50 seats"),
    ("46\u00b0C", "Roxby Downs, S. Australia"),
    ("80", "Plateau toll rises"),
    ("1,536,000", "under-16 accounts barred"),
    ("71.85%", "Ladakh turnout, 8 councils"),
]

BIG = [
    dict(n=1, region="GAZA STRIP \u00b7 CONFLICT", tag="GAZA CITY",
         head="Israel says Hamas chief killed in Gaza",
         body="Overnight strike on a Gaza City flat kills Nafez Sbeih, head of Hamas\u2019 military wing; Hamas confirms.",
         why="Tests the US-brokered ceasefire.",
         src="CONFIRMED  Reuters, AP \u2014 6 Dec", illus="gaza"),
    dict(n=2, region="MIDDLE EAST \u00b7 ISRAEL", tag="KNESSET \u00b7 61 SEATS NEEDED",
         head="Eisenkot\u2019s midnight deadline to form a government",
         body="He has until midnight in Israel to show a coalition or seek 14 more days; at midday Sunday he was still short of 61 seats.",
         why="A deal could end Netanyahu\u2019s long rule.",
         src="REPORTED  AP, Reuters", illus="knesset"),
    dict(n=3, region="AFRICA \u00b7 THE GAMBIA", tag="POLLING STATION \u00b7 COUNT UNDER WAY",
         head="Barrow leads as Gambia counts its marbles",
         body="Partial count puts Barrow on 49.9% with 64% in; Darboe second on 27.9%. No winner yet.",
         why="A third term is within reach.",
         src="COUNTING  Tally to 10:00 GMT", illus="gambia"),
    dict(n=4, region="AUSTRALIA \u00b7 SYDNEY", tag="BONDI BEACH",
         head="Man held at Bondi before terror anniversary",
         body="Police arrest a 32-year-old at Bondi Beach and seal an exclusion zone hours before 15,000 gather for \u2018We Are One\u2019, a year after the Hanukkah attack.",
         why="A year on, the beach gathers to remember.",
         src="CONFIRMED  Reuters, Sky News", illus="bondi"),
]

SMALL = [
    dict(n=5, region="", tag="", head="Saudi defences down two Houthi drones",
         body="Coalition intercepts a second drone aimed at Riyadh on Sunday.",
         src="REPORTED", illus="drones"),
    dict(n=6, region="", tag="", head="Tanker hits mine east of Hormuz",
         body="Tanker catches fire after striking a naval mine; vessel unnamed.",
         src="CLAIM", illus="hormuz"),
    dict(n=7, region="", tag="", head="South Australia swelters at 46\u00b0C",
         body="Roxby Downs hits 46\u00b0C; a grass fire at Tungkillo is contained.",
         src="OFFICIAL", illus="heat"),
    dict(n=8, region="", tag="", head="Dunne crowned Formula 2 champion",
         body="Ireland\u2019s first F2 champion as rival Tsolov retires on lap one.",
         src="CONFIRMED", illus="trophy"),
    dict(n=9, region="", tag="", head="Search for missing MH370 resumes",
         body="Ocean Infinity resumes the hunt, families say, after an email on 4 Dec.",
         src="REPORTED", illus="search"),
    dict(n=10, region="", tag="", head="Meta barred 1.5m under-16 accounts",
         body="Compliance report issued Sunday: 1,536,000 barred since the ban began.",
         src="REPORTED", illus="phone"),
    dict(n=11, region="", tag="", head="Market collapses in East Java, two killed",
         body="Western side of Singosari Market falls before dawn; others feared trapped.",
         src="CONFIRMED", illus="collapse"),
    dict(n=12, region="", tag="", head="F1 finale under way in Abu Dhabi",
         body="The season finale started at 13:00 UTC; Hadjar on his first pole.",
         src="SCHEDULED", illus="f1"),
    dict(n=13, region="INDIA \u00b7 LADAKH", tag="", head="Congress sweeps Ladakh hill-council count",
         body="Sunday count puts Congress on 51 of 97 declared; BJP 20, Independents 22. Turnout 71.85%.",
         src="DECLARED", illus="ladakh"),
    dict(n=14, region="CYPRUS \u00b7 ELECTION DAY", tag="", head="Northern Cyprus votes for a new parliament",
         body="227,642 voters elect 50 Assembly members and 18 mayors at 998 ballot boxes, 08:00\u201318:00.",
         src="SCHEDULED", illus="cyprus"),
    dict(n=15, region="EUROPE \u00b7 FINLAND", tag="", head="Finland turns 109 at the Palace",
         body="Reception hosts about 1,700 guests on a Finnish-nature theme; students carry torches in Helsinki.",
         src="SCHEDULED", illus="finland"),
]

ALSO_ON = [
    "Shark kills surfer, 22, at NSW beach Reuters",
    "Russian strikes injure 24 across Ukraine United24",
    "Ukrainian drones hit Redkino chemical plant Kyiv",
    "BOJ plans Dec rate rise to 1.5% Kyodo",
    "India\u2013Israel FTA talks due to open in Jerusalem Reuters",
    "Lebanon: security injury toll hits 100 since 1 Dec Azernews",
    "Gaza: aid groups warn of new storm as tents flood ICSPR",
    "Sri Lanka police announce 120 arrests at scam centre AFP",
    "Genoa lead Torino 2\u20131 late in Serie A Sportradar",
    "Nigeria: Plateau toll rises to 80 Reuters",
    "Snooker: UK final in York \u2014 Trump v Wu Yize, 13:00 TNT",
    "Japan: M4.6 quake off Amami islands, 05:28 JST USGS",
    "US: Trump pardons Billie Holiday posthumously UPI",
    "Bitcoin steadies near $44,000 after Sat low CoinGecko",
    "Le Pen meets Meloni in Rome, first talks since 2015 Reuters",
    "Iran: women to get motorcycle licences from 22 Dec Rudaw",
    "French Guiana: six Indigenous remains reburied UPI",
    "Netherlands: Black Pete tradition changing Al Jazeera",
    "Spain: 48 years of Constitution, 87.78% yes in 1978 El Constitucional",
    "Valencia Marathon runs on Sunday, 08:15 start valenciamove.com",
]

EXCLUDED = ("Fort Hood firing-squad execution (Sat) \u00b7 Reko Diq mine attack, 8 killed (Sat) \u00b7 "
            "US F-16 lost near Hormuz, pilot rescued (Fri\u2013Sat) \u00b7 China Jikeng tunnel fire, 26 dead (Fri) \u00b7 "
            "Azores floods (Sat) \u00b7 Machado convoy attacked (Sat) \u00b7 Georgia SEC title (Sat) \u00b7 "
            "Doha Forum speeches (Sat) \u00b7 Greece tax portal (Sat) \u00b7 Ecuador floods (Sat).")

FOOTER_NOTE = ("Every story above happened, was first reported, or is scheduled on Sunday 6 December 2026. "
               "Tags: OFFICIAL = authority \u00b7 CONFIRMED = several outlets \u00b7 REPORTED = one outlet "
               "\u00b7 CLAIM = one side. Times are UTC.")
FOOTER_SRC = ("Sources: Reuters, AP, BBC, Al Jazeera, ABC News, Arab News, FIA, Antara, AFP, Azernews, Kyodo, "
              "USGS, UPI, Rudaw, TNT Sports, CoinGecko. All drawings are original.")

# ---------------------------------------------------------------- illustrations
# All drawings are original vector-style scenes drawn with Pillow primitives.

def illus_hormuz(d, x, y, w, h):
    # dusk sky, dark sea, three tankers, flames
    for i in range(5):
        d.rectangle([x, y + i * h / 14, x + w, y + (i + 1) * h / 14 + 1],
                    fill=(38 + i * 6, 32 + i * 5, 74 + i * 8))
    d.rectangle([x, y + h * 0.52, x + w, y + h], fill=(16, 42, 74))
    for yy in (0.60, 0.72, 0.84):
        for xx in range(0, int(w), 26):
            d.arc([x + xx, y + h * yy, x + xx + 22, y + h * yy + 10], 180, 360, fill=(90, 140, 190), width=2)
    # tankers
    for tx, tw, th in ((0.06, 0.26, 0.16), (0.38, 0.24, 0.14), (0.68, 0.26, 0.15)):
        hx, hy = x + w * tx, y + h * 0.62
        d.rectangle([hx, hy, hx + w * tw, hy + h * th], fill=(20, 20, 24))
        d.rectangle([hx + w * tw * 0.62, hy - h * 0.10, hx + w * tw * 0.82, hy], fill=(230, 230, 225))
        d.rectangle([hx + w * tw * 0.70, hy - h * 0.20, hx + w * tw * 0.74, hy - h * 0.10], fill=(120, 120, 115))
        # flames
        for fx, fs in ((0.15, 0.16), (0.45, 0.20), (0.72, 0.13)):
            cx, cy = hx + w * tw * fx, hy - h * 0.02
            d.polygon([(cx - w * fs / 2, cy), (cx, cy - h * fs * 1.6), (cx + w * fs / 2, cy)],
                      fill=(255, 140, 30))
            d.polygon([(cx - w * fs / 4, cy), (cx, cy - h * fs), (cx + w * fs / 4, cy)],
                      fill=(255, 210, 60))
    # smoke
    for sx in (0.2, 0.55, 0.85):
        d.ellipse([x + w * sx - 8, y + h * 0.10, x + w * sx + 8, y + h * 0.10 + 14], fill=(90, 90, 100))


def illus_knesset(d, x, y, w, h):
    # pale sky, parliament building with columns, blue seat bars
    d.rectangle([x, y, x + w, y + h], fill=(214, 205, 184))
    d.rectangle([x, y + h * 0.72, x + w, y + h], fill=(120, 105, 80))
    bx, bw = x + w * 0.06, w * 0.56
    by = y + h * 0.30
    d.polygon([(bx, by), (bx + bw / 2, by - h * 0.22), (bx + bw, by)], fill=(240, 232, 210))
    d.rectangle([bx, by, bx + bw, by + h * 0.42], fill=(245, 238, 218))
    for i in range(5):
        cx = bx + bw * (0.12 + i * 0.19)
        d.rectangle([cx, by + h * 0.04, cx + 7, by + h * 0.40], fill=(200, 190, 165))
    d.rectangle([bx - 4, by + h * 0.42, bx + bw + 4, by + h * 0.48], fill=(210, 200, 175))
    # menorah hint: small gold candelabrum, low right so the seat bars stay clear
    mx, my = x + w * 0.74, y + h * 0.82
    d.line([mx, my, mx, my - 22], fill=GOLD, width=4)
    d.arc([mx - 16, my - 30, mx - 3, my - 8], 90, 270, fill=GOLD, width=3)
    d.arc([mx + 3, my - 30, mx + 16, my - 8], 270, 90, fill=GOLD, width=3)
    # seat bars 27 / 27 — two HORIZONTAL segmented bars, never pillars
    for i, (by2, val) in enumerate(((0.30, "27"), (0.44, "27"))):
        bx0 = x + w * 0.70
        bw2 = w * 0.27
        seg = (bw2 - 8 * 2) / 9
        for s in range(9):
            sx = bx0 + s * (seg + 2)
            d.rectangle([sx, y + h * by2, sx + seg, y + h * by2 + 10], fill=NAVY2)
        d.text((x + w * 0.635, y + h * by2 - 2), val, font=F(SANS_B, 11), fill=NAVY)


def illus_azores(d, x, y, w, h):
    # grey rainy sky, green hill, white houses red roofs, flood water, red car
    d.rectangle([x, y, x + w, y + h * 0.34], fill=(120, 140, 160))
    for rx in range(0, w, 18):
        d.line([x + rx, y + 4, x + rx - 6, y + h * 0.30], fill=(90, 110, 130), width=1)
    d.polygon([(x, y + h * 0.34), (x + w * 0.5, y + h * 0.22), (x + w, y + h * 0.34), (x + w, y + h), (x, y + h)],
              fill=(110, 150, 90))
    # houses
    for hx, hy, hw in ((0.08, 0.30, 0.20), (0.34, 0.26, 0.22), (0.62, 0.30, 0.20)):
        px, py = x + w * hx, y + h * hy
        d.rectangle([px, py + h * 0.10, px + w * hw, py + h * 0.26], fill=(250, 248, 240))
        d.polygon([(px - 3, py + h * 0.10), (px + w * hw / 2, py), (px + w * hw + 3, py + h * 0.10)],
                  fill=(178, 52, 44))
    # flood water
    d.rectangle([x, y + h * 0.66, x + w, y + h], fill=(96, 74, 52))
    for yy in (0.72, 0.82, 0.92):
        for xx in range(0, w, 30):
            d.arc([x + xx, y + h * yy, x + xx + 24, y + h * yy + 8], 180, 360, fill=(220, 200, 170), width=2)
    # red car half-submerged
    cx, cy = x + w * 0.60, y + h * 0.74
    d.rounded_rectangle([cx, cy, cx + 44, cy + 12], radius=4, fill=(178, 40, 36))
    d.polygon([(cx + 8, cy), (cx + 14, cy - 9), (cx + 30, cy - 9), (cx + 36, cy)], fill=(178, 40, 36))


def illus_gambia(d, x, y, w, h):
    # three ballot drums, marbles
    d.rectangle([x, y, x + w, y + h], fill=(232, 222, 196))
    cols = [(34, 139, 34), (110, 110, 110), (178, 52, 44)]
    for i, c in enumerate(cols):
        dx = x + w * (0.10 + i * 0.30)
        dw, dh = w * 0.22, h * 0.46
        dy = y + h * 0.30
        d.ellipse([dx, dy, dx + dw, dy + 12], fill=(255, 255, 255))
        d.rectangle([dx, dy + 6, dx + dw, dy + dh], fill=c)
        d.ellipse([dx, dy + dh - 6, dx + dw, dy + dh + 6], fill=tuple(max(0, v - 30) for v in c))
        d.ellipse([dx + dw / 2 - 4, dy + 2, dx + dw / 2 + 4, dy + 10], fill=(60, 60, 60))
    # marbles dropping
    for mx, my, mc in ((0.21, 0.14, (34, 139, 34)), (0.51, 0.10, (110, 110, 110)),
                       (0.80, 0.14, (178, 52, 44)), (0.35, 0.22, (34, 139, 34))):
        d.ellipse([x + w * mx - 6, y + h * my, x + w * mx + 6, y + h * my + 12],
                  fill=mc, outline=(255, 255, 255), width=1)
    d.text((x + 8, y + h * 0.86), "1 MARBLE = 1 VOTE", font=F(SANS_B, 12), fill=NAVY)


def illus_gaza(d, x, y, w, h):
    # dawn sky over a Gaza cityscape, smoke column from a struck building
    for i in range(5):
        d.rectangle([x, y + i * h / 12, x + w, y + (i + 1) * h / 12 + 1],
                    fill=(58 + i * 12, 40 + i * 10, 92 + i * 6))
    d.ellipse([x + w * 0.70, y + h * 0.10, x + w * 0.86, y + h * 0.26], fill=(255, 190, 90))
    # skyline
    for bx, bw, bh in ((0.04, 0.14, 0.42), (0.20, 0.12, 0.52), (0.34, 0.16, 0.38),
                       (0.52, 0.13, 0.48), (0.67, 0.15, 0.40), (0.84, 0.12, 0.46)):
        d.rectangle([x + w * bx, y + h * (0.95 - bh), x + w * (bx + bw), y + h * 0.95],
                    fill=(28, 26, 40))
        for wy in (0.60, 0.72, 0.84):
            d.rectangle([x + w * (bx + 0.03), y + h * wy, x + w * (bx + 0.06), y + h * (wy + 0.04)],
                        fill=(255, 200, 90))
    # struck building: broken top + smoke (one jagged wind-blown column,
    # never a stack of round puffs)
    d.rectangle([x + w * 0.34, y + h * 0.57, x + w * 0.50, y + h * 0.95], fill=(20, 18, 30))
    d.polygon([(x + w * 0.34, y + h * 0.57), (x + w * 0.40, y + h * 0.50),
               (x + w * 0.46, y + h * 0.57)], fill=(20, 18, 30))
    d.polygon([(x + w * 0.40, y + h * 0.52), (x + w * 0.38, y + h * 0.40),
               (x + w * 0.43, y + h * 0.34), (x + w * 0.40, y + h * 0.26),
               (x + w * 0.46, y + h * 0.20), (x + w * 0.44, y + h * 0.12),
               (x + w * 0.52, y + h * 0.08), (x + w * 0.56, y + h * 0.14),
               (x + w * 0.52, y + h * 0.22), (x + w * 0.57, y + h * 0.30),
               (x + w * 0.52, y + h * 0.38), (x + w * 0.55, y + h * 0.46),
               (x + w * 0.48, y + h * 0.52)], fill=(118, 112, 118))
    for dx, dy, dr in ((0.30, 0.60, 6), (0.56, 0.62, 5)):
        d.ellipse([x + w * dx - dr, y + h * dy - dr, x + w * dx + dr, y + h * dy + dr],
                  fill=(140, 135, 140))
    # ground glow
    d.rectangle([x, y + h * 0.95, x + w, y + h], fill=(255, 140, 40))


def illus_bondi(d, x, y, w, h):
    # Bondi beach: pale sky, blue sea, sand, police tape, small crowd
    d.rectangle([x, y, x + w, y + h * 0.38], fill=(176, 216, 235))
    d.rectangle([x, y + h * 0.38, x + w, y + h * 0.68], fill=(32, 110, 170))
    for yy in (0.44, 0.54, 0.62):
        for xx in range(0, int(w), 30):
            d.arc([x + xx, y + h * yy, x + xx + 26, y + h * yy + 9], 180, 360,
                  fill=(160, 210, 240), width=2)
    d.rectangle([x, y + h * 0.68, x + w, y + h], fill=(232, 210, 165))
    # police tape diagonal
    d.polygon([(x, y + h * 0.62), (x + w, y + h * 0.52), (x + w, y + h * 0.60), (x, y + h * 0.70)],
              fill=(240, 200, 20))
    for i in range(14):
        tx = x + w * i / 14
        d.polygon([(tx, y + h * (0.62 - i * 0.007)), (tx + 8, y + h * (0.62 - i * 0.007)),
                   (tx + 8 - 6, y + h * (0.70 - i * 0.007)), (tx - 6, y + h * (0.70 - i * 0.007))],
                  fill=(20, 20, 20))
    # crowd silhouettes on the sand
    for i, cx in enumerate((0.16, 0.30, 0.44, 0.58, 0.72, 0.86)):
        px = x + w * cx
        d.ellipse([px - 7, y + h * 0.76, px + 7, y + h * 0.76 + 14], fill=(50, 42, 36))
        d.polygon([(px - 11, y + h), (px - 9, y + h * 0.86), (px + 9, y + h * 0.86), (px + 11, y + h)],
                  fill=(60, 55, 50) if i % 2 else (120, 40, 36))


def illus_small(d, kind, x, y, w, h):
    if kind == "convoy":
        d.rectangle([x, y, x + w, y + h], fill=(226, 214, 190))
        d.polygon([(x + w * 0.55, y + h * 0.30), (x + w * 0.75, y + h * 0.12), (x + w * 0.95, y + h * 0.30)],
                  fill=(150, 120, 90))
        d.rectangle([x + w * 0.58, y + h * 0.30, x + w * 0.92, y + h * 0.62], fill=(240, 232, 210))
        d.rectangle([x, y + h * 0.62, x + w, y + h], fill=(90, 90, 90))
        d.rounded_rectangle([x + 8, y + h * 0.66, x + w - 8, y + h * 0.82], radius=4, fill=(30, 30, 34))
        d.ellipse([x + 14, y + h * 0.80, x + 24, y + h * 0.90], fill=(10, 10, 10))
        d.ellipse([x + w - 24, y + h * 0.80, x + w - 14, y + h * 0.90], fill=(10, 10, 10))
    elif kind == "space":
        d.rectangle([x, y, x + w, y + h], fill=(12, 16, 38))
        for sx, sy in ((0.15, 0.2), (0.4, 0.12), (0.7, 0.25), (0.85, 0.15), (0.3, 0.4), (0.6, 0.45)):
            d.ellipse([x + w * sx, y + h * sy, x + w * sx + 3, y + h * sy + 3], fill=(255, 255, 255))
        d.rectangle([x + w * 0.42, y + h * 0.5, x + w * 0.58, y + h * 0.62], fill=(200, 200, 200))
        d.rectangle([x + w * 0.22, y + h * 0.53, x + w * 0.42, y + h * 0.59], fill=(40, 90, 180))
        d.rectangle([x + w * 0.58, y + h * 0.53, x + w * 0.78, y + h * 0.59], fill=(40, 90, 180))
        for i in range(5):
            px, py = x + w * (0.15 + i * 0.16), y + h * (0.78 - i * 0.06)
            d.ellipse([px, py, px + 4, py + 4], fill=(255, 180, 60))
        d.polygon([(x + w * 0.82, y + h * 0.30), (x + w * 0.92, y + h * 0.42), (x + w * 0.86, y + h * 0.44)],
                  fill=(255, 140, 30))
    elif kind == "protest":
        d.rectangle([x, y, x + w, y + h], fill=(238, 228, 205))
        for i, cx in enumerate((0.18, 0.38, 0.58, 0.78)):
            px = x + w * cx
            d.ellipse([px - 9, y + h * 0.42, px + 9, y + h * 0.42 + 18], fill=(60, 45, 35))
            d.polygon([(px - 14, y + h), (px - 12, y + h * 0.62), (px + 12, y + h * 0.62), (px + 14, y + h)],
                      fill=(40, 60, 110) if i % 2 else (120, 40, 36))
        d.rectangle([x + w * 0.10, y + h * 0.18, x + w * 0.42, y + h * 0.32], fill=(250, 245, 230),
                    outline=(120, 40, 36), width=2)
        d.line([x + w * 0.72, y + h * 0.15, x + w * 0.72, y + h * 0.55], fill=(60, 60, 60), width=2)
        d.polygon([(x + w * 0.72, y + h * 0.15), (x + w * 0.90, y + h * 0.22), (x + w * 0.72, y + h * 0.29)],
                  fill=(232, 190, 40))
    elif kind == "india":
        d.rectangle([x, y, x + w, y + h], fill=(232, 222, 200))
        d.pieslice([x + w * 0.28, y + h * 0.14, x + w * 0.72, y + h * 0.62], 180, 360, fill=(178, 52, 44))
        d.rectangle([x + w * 0.20, y + h * 0.55, x + w * 0.80, y + h * 0.62], fill=(200, 190, 165))
        for i in range(4):
            cx = x + w * (0.28 + i * 0.15)
            d.rectangle([cx, y + h * 0.62, cx + 5, y + h * 0.85], fill=(180, 170, 145))
        d.ellipse([x + w * 0.68, y + h * 0.10, x + w * 0.94, y + h * 0.36], fill=NAVY2)
        d.text((x + w * 0.76, y + h * 0.14), "7", font=F(SANS_B, 16), fill=(255, 255, 255))
    elif kind == "lock":
        d.rectangle([x, y, x + w, y + h], fill=(16, 24, 40))
        d.rounded_rectangle([x + w * 0.28, y + h * 0.45, x + w * 0.72, y + h * 0.88], radius=6, fill=(232, 190, 40))
        d.arc([x + w * 0.36, y + h * 0.22, x + w * 0.64, y + h * 0.52], 180, 360, fill=(220, 220, 220), width=6)
        d.ellipse([x + w * 0.46, y + h * 0.58, x + w * 0.54, y + h * 0.66], fill=(16, 24, 40))
        d.rectangle([x + w * 0.485, y + h * 0.64, x + w * 0.515, y + h * 0.76], fill=(16, 24, 40))
        for sx, sy in ((0.12, 0.15), (0.85, 0.2), (0.2, 0.8), (0.88, 0.75)):
            d.ellipse([x + w * sx, y + h * sy, x + w * sx + 3, y + h * sy + 3], fill=(90, 160, 220))
    elif kind == "heat":
        d.rectangle([x, y, x + w, y + h], fill=(250, 225, 170))
        d.ellipse([x + w * 0.10, y + h * 0.10, x + w * 0.42, y + h * 0.42], fill=(255, 140, 30))
        for i in range(8):
            import math
            a = i * math.pi / 4
            d.line([x + w * 0.26 + 22 * math.cos(a), y + h * 0.26 + 22 * math.sin(a),
                    x + w * 0.26 + 30 * math.cos(a), y + h * 0.26 + 30 * math.sin(a)],
                   fill=(255, 140, 30), width=3)
        d.rounded_rectangle([x + w * 0.62, y + h * 0.18, x + w * 0.72, y + h * 0.82], radius=5,
                            fill=(255, 255, 255), outline=(120, 120, 120), width=1)
        d.rectangle([x + w * 0.655, y + h * 0.30, x + w * 0.685, y + h * 0.72], fill=(200, 40, 36))
        d.ellipse([x + w * 0.60, y + h * 0.70, x + w * 0.74, y + h * 0.84], fill=(200, 40, 36))
        d.text((x + w * 0.76, y + h * 0.06), "46\u00b0", font=F(SANS_B, 13), fill=RED)
    elif kind == "flags":
        d.rectangle([x, y, x + w, y + h], fill=(238, 232, 214))
        # India tricolor
        fx, fy, fw, fh = x + 6, y + h * 0.16, w * 0.42, h * 0.30
        d.rectangle([fx, fy, fx + fw, fy + fh / 3], fill=(255, 153, 51))
        d.rectangle([fx, fy + fh / 3, fx + fw, fy + 2 * fh / 3], fill=(255, 255, 255))
        d.rectangle([fx, fy + 2 * fh / 3, fx + fw, fy + fh], fill=(19, 136, 8))
        d.ellipse([fx + fw / 2 - 5, fy + fh / 2 - 5, fx + fw / 2 + 5, fy + fh / 2 + 5],
                  outline=(0, 0, 128), width=1)
        # Canada
        fx2 = x + w * 0.52
        d.rectangle([fx2, fy, fx2 + fw, fy + fh], fill=(255, 255, 255))
        d.rectangle([fx2, fy, fx2 + fw * 0.25, fy + fh], fill=(200, 40, 36))
        d.rectangle([fx2 + fw * 0.75, fy, fx2 + fw, fy + fh], fill=(200, 40, 36))
        d.polygon([(fx2 + fw * 0.5, fy + fh * 0.22), (fx2 + fw * 0.58, fy + fh * 0.45),
                   (fx2 + fw * 0.66, fy + fh * 0.42), (fx2 + fw * 0.60, fy + fh * 0.60),
                   (fx2 + fw * 0.68, fy + fh * 0.62), (fx2 + fw * 0.56, fy + fh * 0.78),
                   (fx2 + fw * 0.52, fy + fh * 0.68), (fx2 + fw * 0.48, fy + fh * 0.78),
                   (fx2 + fw * 0.32, fy + fh * 0.62), (fx2 + fw * 0.40, fy + fh * 0.60),
                   (fx2 + fw * 0.34, fy + fh * 0.42), (fx2 + fw * 0.42, fy + fh * 0.45)],
                  fill=(200, 40, 36))
        d.text((x + 6, y + h * 0.58), "OTTAWA", font=F(SANS_B, 11), fill=NAVY)
        d.text((x + 6, y + h * 0.76), "DEAL \u201cCLOSE\u201d", font=F(SANS_B, 11), fill=RED)
    elif kind == "drones":
        d.rectangle([x, y, x + w, y + h], fill=(24, 34, 64))
        for sx, sy in ((0.15, 0.2), (0.4, 0.12), (0.7, 0.18), (0.85, 0.35), (0.3, 0.3)):
            d.ellipse([x + w * sx, y + h * sy, x + w * sx + 2, y + h * sy + 2], fill=(255, 255, 255))
        # two drones
        for dx, dy in ((0.28, 0.38), (0.62, 0.30)):
            cx, cy = x + w * dx, y + h * dy
            d.line([cx - 12, cy, cx + 12, cy], fill=(200, 200, 200), width=3)
            d.line([cx, cy - 8, cx, cy + 8], fill=(200, 200, 200), width=3)
            d.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=(230, 230, 230))
        # interceptor burst
        cx, cy = x + w * 0.78, y + h * 0.62
        for i in range(8):
            import math
            a = i * math.pi / 4
            d.line([cx, cy, cx + 14 * math.cos(a), cy + 14 * math.sin(a)], fill=(255, 180, 60), width=2)
        d.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(255, 220, 90))
    elif kind == "trophy":
        d.rectangle([x, y, x + w, y + h], fill=(16, 24, 48))
        for sx, sy, c in ((0.15, 0.15, (255, 210, 60)), (0.85, 0.2, (255, 255, 255)),
                          (0.1, 0.7, (255, 140, 60)), (0.9, 0.75, (255, 210, 60)),
                          (0.5, 0.1, (255, 255, 255))):
            d.ellipse([x + w * sx, y + h * sy, x + w * sx + 4, y + h * sy + 4], fill=c)
        # gold cup
        cx = x + w * 0.5
        d.pieslice([cx - 22, y + h * 0.18, cx + 22, y + h * 0.58], 0, 180, fill=(232, 190, 40))
        d.arc([cx - 30, y + h * 0.22, cx - 14, y + h * 0.44], 90, 270, fill=(232, 190, 40), width=3)
        d.arc([cx + 14, y + h * 0.22, cx + 30, y + h * 0.44], 270, 90, fill=(232, 190, 40), width=3)
        d.rectangle([cx - 3, y + h * 0.56, cx + 3, y + h * 0.74], fill=(232, 190, 40))
        d.rectangle([cx - 14, y + h * 0.74, cx + 14, y + h * 0.80], fill=(232, 190, 40))
        d.text((x + 4, y + h * 0.84), "F2 CHAMPION", font=F(SANS_B, 9), fill=(255, 210, 60))
    elif kind == "search":
        d.rectangle([x, y, x + w, y + h], fill=(16, 48, 84))
        for yy in (0.30, 0.45, 0.60, 0.75):
            for xx in range(0, int(w), 28):
                d.arc([x + xx, y + h * yy, x + xx + 24, y + h * yy + 8], 180, 360,
                      fill=(90, 150, 200), width=2)
        # survey ship
        d.polygon([(x + w * 0.10, y + h * 0.28), (x + w * 0.16, y + h * 0.16),
                   (x + w * 0.34, y + h * 0.16), (x + w * 0.30, y + h * 0.28)],
                  fill=(240, 240, 240))
        d.rectangle([x + w * 0.08, y + h * 0.28, x + w * 0.62, y + h * 0.40], fill=(220, 220, 220))
        d.rectangle([x + w * 0.08, y + h * 0.40, x + w * 0.62, y + h * 0.44], fill=(200, 40, 36))
        # sonar rings
        for r in (10, 18, 26):
            d.arc([x + w * 0.78 - r, y + h * 0.62 - r, x + w * 0.78 + r, y + h * 0.62 + r],
                  0, 360, fill=(120, 200, 240), width=2)
        d.ellipse([x + w * 0.78 - 3, y + h * 0.62 - 3, x + w * 0.78 + 3, y + h * 0.62 + 3],
                  fill=(255, 210, 60))
    elif kind == "phone":
        d.rectangle([x, y, x + w, y + h], fill=(20, 26, 44))
        d.rounded_rectangle([x + w * 0.30, y + h * 0.10, x + w * 0.70, y + h * 0.90], radius=8,
                            fill=(240, 240, 245), outline=(120, 120, 130), width=2)
        d.rectangle([x + w * 0.34, y + h * 0.18, x + w * 0.66, y + h * 0.62], fill=(40, 90, 180))
        d.text((x + w * 0.36, y + h * 0.30), "1.5m", font=F(SANS_B, 15), fill=(255, 255, 255))
        d.text((x + w * 0.36, y + h * 0.48), "BARRED", font=F(SANS_B, 9), fill=(255, 255, 255))
        d.rounded_rectangle([x + w * 0.42, y + h * 0.68, x + w * 0.58, y + h * 0.84], radius=3,
                            fill=(232, 190, 40))
        d.arc([x + w * 0.45, y + h * 0.62, x + w * 0.55, y + h * 0.74], 180, 360,
              fill=(120, 120, 130), width=2)
    elif kind == "collapse":
        d.rectangle([x, y, x + w, y + h], fill=(200, 195, 180))
        # standing part
        d.rectangle([x + w * 0.08, y + h * 0.30, x + w * 0.42, y + h * 0.85], fill=(150, 140, 120))
        for wy in (0.38, 0.50, 0.62):
            d.rectangle([x + w * 0.14, y + h * wy, x + w * 0.20, y + h * (wy + 0.06)], fill=(90, 85, 75))
            d.rectangle([x + w * 0.28, y + h * wy, x + w * 0.34, y + h * (wy + 0.06)], fill=(90, 85, 75))
        # tilted collapsed slab
        d.polygon([(x + w * 0.44, y + h * 0.42), (x + w * 0.92, y + h * 0.58),
                   (x + w * 0.88, y + h * 0.70), (x + w * 0.46, y + h * 0.56)], fill=(120, 112, 95))
        # rubble
        for rx, ry, rs in ((0.55, 0.80, 8), (0.66, 0.84, 10), (0.78, 0.78, 7), (0.88, 0.85, 9)):
            d.polygon([(x + w * rx, y + h * ry), (x + w * rx + rs, y + h * (ry - 0.08)),
                       (x + w * rx + rs * 1.6, y + h * ry)], fill=(100, 92, 78))
        # dust cloud
        for dx, dy, dr in ((0.62, 0.55, 9), (0.72, 0.50, 11), (0.82, 0.56, 8)):
            d.ellipse([x + w * dx - dr, y + h * dy - dr, x + w * dx + dr, y + h * dy + dr],
                      fill=(220, 214, 200))
    elif kind == "ladakh":
        # blue sky, three snowy peaks, small ballot box in front
        d.rectangle([x, y, x + w, y + h], fill=(90, 160, 220))
        d.polygon([(x, y + h * 0.55), (x + w * 0.22, y + h * 0.18), (x + w * 0.44, y + h * 0.55)],
                  fill=(120, 130, 145))
        d.polygon([(x + w * 0.30, y + h * 0.55), (x + w * 0.52, y + h * 0.10), (x + w * 0.74, y + h * 0.55)],
                  fill=(100, 110, 125))
        d.polygon([(x + w * 0.58, y + h * 0.55), (x + w * 0.78, y + h * 0.24), (x + w * 0.98, y + h * 0.55)],
                  fill=(130, 140, 155))
        d.polygon([(x + w * 0.18, y + h * 0.26), (x + w * 0.22, y + h * 0.18),
                   (x + w * 0.26, y + h * 0.26)], fill=(255, 255, 255))
        d.polygon([(x + w * 0.48, y + h * 0.18), (x + w * 0.52, y + h * 0.10),
                   (x + w * 0.56, y + h * 0.18)], fill=(255, 255, 255))
        d.polygon([(x + w * 0.74, y + h * 0.32), (x + w * 0.78, y + h * 0.24),
                   (x + w * 0.82, y + h * 0.32)], fill=(255, 255, 255))
        d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(190, 175, 140))
        # ballot box
        d.rectangle([x + w * 0.36, y + h * 0.62, x + w * 0.64, y + h * 0.92], fill=(250, 248, 240),
                    outline=(60, 60, 60), width=1)
        d.rectangle([x + w * 0.44, y + h * 0.62, x + w * 0.56, y + h * 0.66], fill=(60, 60, 60))
        d.polygon([(x + w * 0.47, y + h * 0.56), (x + w * 0.50, y + h * 0.50),
                   (x + w * 0.53, y + h * 0.56)], fill=(255, 255, 255))
    elif kind == "cyprus":
        # sunrise, big white ballot box, check mark; no flag drawn
        for i in range(5):
            d.rectangle([x, y + i * h / 10, x + w, y + (i + 1) * h / 10 + 1],
                        fill=(250 - i * 8, 200 - i * 12, 120 - i * 6))
        d.ellipse([x + w * 0.34, y + h * 0.08, x + w * 0.66, y + h * 0.40], fill=(255, 190, 60))
        d.rectangle([x, y + h * 0.55, x + w, y + h], fill=(210, 190, 150))
        d.rectangle([x + w * 0.30, y + h * 0.38, x + w * 0.70, y + h * 0.88], fill=(250, 248, 240),
                    outline=(60, 60, 60), width=1)
        d.rectangle([x + w * 0.42, y + h * 0.38, x + w * 0.58, y + h * 0.43], fill=(60, 60, 60))
        d.line([x + w * 0.38, y + h * 0.66, x + w * 0.47, y + h * 0.78], fill=(34, 139, 34), width=5)
        d.line([x + w * 0.47, y + h * 0.78, x + w * 0.64, y + h * 0.52], fill=(34, 139, 34), width=5)
    elif kind == "finland":
        # white palace, Finnish flag (white, blue cross), two burning torches
        d.rectangle([x, y, x + w, y + h * 0.45], fill=(120, 160, 210))
        d.rectangle([x, y + h * 0.45, x + w, y + h], fill=(220, 215, 200))
        d.rectangle([x + w * 0.18, y + h * 0.28, x + w * 0.82, y + h * 0.62], fill=(250, 248, 240))
        d.polygon([(x + w * 0.14, y + h * 0.28), (x + w * 0.50, y + h * 0.12),
                   (x + w * 0.86, y + h * 0.28)], fill=(230, 225, 210))
        for i in range(5):
            cx = x + w * (0.26 + i * 0.12)
            d.rectangle([cx, y + h * 0.36, cx + 6, y + h * 0.58], fill=(120, 130, 145))
        # Finnish flag on a pole at the palace front
        d.line([x + w * 0.88, y + h * 0.10, x + w * 0.88, y + h * 0.62], fill=(60, 60, 60), width=2)
        d.rectangle([x + w * 0.88, y + h * 0.12, x + w * 0.99, y + h * 0.26], fill=(255, 255, 255))
        d.rectangle([x + w * 0.915, y + h * 0.12, x + w * 0.935, y + h * 0.26], fill=(0, 82, 160))
        d.rectangle([x + w * 0.88, y + h * 0.175, x + w * 0.99, y + h * 0.205], fill=(0, 82, 160))
        # torches
        for tx in (0.24, 0.68):
            px = x + w * tx
            d.line([px, y + h * 0.72, px, y + h * 0.92], fill=(90, 60, 30), width=4)
            d.polygon([(px - 6, y + h * 0.72), (px, y + h * 0.58), (px + 6, y + h * 0.72)],
                      fill=(255, 140, 30))
            d.polygon([(px - 3, y + h * 0.72), (px, y + h * 0.64), (px + 3, y + h * 0.72)],
                      fill=(255, 210, 60))
    elif kind == "hormuz":
        illus_hormuz(d, x, y, w, h)
    elif kind == "f1":
        d.rectangle([x, y, x + w, y + h], fill=(20, 24, 40))
        # checkered flag
        for r in range(3):
            for c in range(4):
                if (r + c) % 2 == 0:
                    d.rectangle([x + w * 0.68 + c * 7, y + h * 0.12 + r * 7,
                                 x + w * 0.68 + (c + 1) * 7, y + h * 0.12 + (r + 1) * 7],
                                fill=(255, 255, 255))
        d.line([x + w * 0.68, y + h * 0.12, x + w * 0.68, y + h * 0.60], fill=(200, 200, 200), width=2)
        # race car
        d.polygon([(x + 8, y + h * 0.62), (x + 16, y + h * 0.50), (x + 34, y + h * 0.48),
                   (x + 52, y + h * 0.58), (x + 56, y + h * 0.62)], fill=(30, 90, 200))
        d.rectangle([x + 6, y + h * 0.60, x + 58, y + h * 0.68], fill=(20, 60, 160))
        d.ellipse([x + 14, y + h * 0.66, x + 24, y + h * 0.76], fill=(10, 10, 10))
        d.ellipse([x + 42, y + h * 0.66, x + 52, y + h * 0.76], fill=(10, 10, 10))
        d.text((x + 8, y + h * 0.76), "P1  HADJAR", font=F(SANS_B, 10), fill=(255, 210, 60))

# ---------------------------------------------------------------- world map
# Coarse continent outlines (lon, lat) — stylised, drawn from scratch.
CONTINENTS = {
    "N America": [(-168, 66), (-140, 70), (-125, 72), (-110, 73), (-95, 80), (-85, 76), (-75, 73),
                  (-65, 62), (-55, 52), (-60, 47), (-70, 42), (-75, 35), (-80, 26), (-85, 20),
                  (-90, 15), (-95, 17), (-105, 20), (-115, 28), (-125, 40), (-130, 50), (-145, 60), (-165, 60)],
    "S America": [(-80, 10), (-75, 5), (-60, 5), (-50, 0), (-40, -5), (-35, -10), (-40, -20),
                  (-50, -30), (-60, -35), (-70, -40), (-70, -52), (-65, -55), (-72, -45),
                  (-75, -30), (-80, -15), (-82, -5), (-80, 5)],
    "Europe": [(-10, 36), (-5, 44), (-2, 48), (0, 50), (5, 55), (10, 58), (15, 60), (20, 62),
               (25, 65), (30, 70), (40, 68), (35, 60), (30, 55), (25, 50), (20, 45), (15, 42),
               (10, 38), (5, 38), (0, 40), (-5, 36)],
    "Africa": [(-15, 15), (-10, 25), (0, 32), (10, 35), (20, 32), (30, 31), (32, 30), (35, 28), (40, 15),
               (45, 10), (48, 7), (50, 5), (45, -5), (40, -15), (35, -25), (30, -32), (20, -35), (17, -33),
               (15, -30), (10, -20), (10, -10), (5, 0), (0, 5), (-8, 5), (-12, 7), (-15, 10)],
    "Asia": [(40, 70), (60, 72), (80, 73), (100, 76), (110, 75), (120, 73), (140, 72), (160, 70), (175, 66),
             (170, 60), (160, 55), (145, 50), (140, 40), (135, 38), (130, 35), (120, 30), (110, 20), (105, 10),
             (100, 5), (95, 10), (90, 20), (85, 25), (80, 15), (75, 10), (70, 20), (60, 25),
             (55, 28), (50, 30), (45, 35), (40, 40), (40, 50), (45, 60), (50, 68)],
    "Australia": [(113, -22), (120, -15), (130, -12), (140, -15), (145, -20), (150, -25),
                  (150, -35), (140, -38), (130, -32), (120, -34), (113, -30)],
    "Greenland": [(-58, 64), (-45, 60), (-32, 68), (-25, 70), (-30, 76), (-45, 78), (-58, 76), (-60, 70)],
    "Iceland": [(-22, 64), (-15, 64), (-14, 66), (-20, 66), (-24, 65)],
    "New Zealand": [(167, -45), (172, -41), (176, -38), (178, -38), (175, -42), (170, -46), (167, -47)],
}

# story number -> (lon, lat) for map pins
PINS = {1: (34.5, 31.4), 2: (35.2, 31.8), 3: (-16.6, 13.5), 4: (151.3, -33.9),
        5: (46.7, 24.7), 6: (57, 26.5), 7: (136.9, -30.6), 8: (54.4, 24.5),
        9: (95, -35), 10: (115.5, -31.9), 11: (112.6, -7.9), 12: (56.5, 26.5),
        13: (77.5, 34.5), 14: (33.4, 35.2), 15: (24.9, 60.2)}


NUDGE = {1: (-7, 7), 2: (11, -9), 6: (-9, -7), 8: (-11, 9), 12: (11, 9), 14: (-14, -12)}
ZOOM_NUDGE = {14: (12, -6)}


def draw_map(d, x, y, w, h):
    d.rectangle([x, y, x + w, y + h], fill=(198, 222, 235))
    # graticule
    for gx in range(1, 6):
        d.line([x + w * gx / 6, y, x + w * gx / 6, y + h], fill=(175, 205, 220), width=1)
    for gy in range(1, 4):
        d.line([x, y + h * gy / 4, x + w, y + h * gy / 4], fill=(175, 205, 220), width=1)

    def proj(lon, lat, bx, by, bw, bh):
        return (bx + (lon + 170) / 360 * bw, by + (90 - lat) / 165 * bh)

    for pts in CONTINENTS.values():
        poly = [proj(lon, lat, x + 4, y + 4, w - 8, h - 8) for lon, lat in pts]
        d.polygon(poly, fill=(222, 205, 160), outline=(140, 125, 95))
    for n, (lon, lat) in PINS.items():
        px, py = proj(lon, lat, x + 4, y + 4, w - 8, h - 8)
        dx, dy = NUDGE.get(n, (0, 0))
        num_badge(d, px + dx, py + dy, n, r=9)
    # Middle East zoom inset
    ix, iy, iw, ih = x + w - 108, y + h - 62, 104, 58
    d.rectangle([ix, iy, ix + iw, iy + ih], fill=(255, 253, 247), outline=RED, width=2)
    d.text((ix + 4, iy + 3), "MIDDLE EAST ZOOM", font=F(SANS_B, 8), fill=RED)
    zx, zy, zw, zh = ix + 4, iy + 16, iw - 8, ih - 20
    d.rectangle([zx, zy, zx + zw, zy + zh], fill=(198, 222, 235))
    for pts in (CONTINENTS["Asia"], CONTINENTS["Africa"]):
        poly = [(zx + (lon - 25) / 55 * zw, zy + (45 - lat) / 35 * zh) for lon, lat in pts
                if 25 <= lon <= 80 and 10 <= lat <= 45]
        if len(poly) > 2:
            d.polygon(poly, fill=(222, 205, 160), outline=(140, 125, 95))
    for n in (1, 2, 5, 6, 8, 12, 14):
        lon, lat = PINS[n]
        px = zx + (lon - 25) / 55 * zw
        py = zy + (45 - lat) / 35 * zh
        dx, dy = ZOOM_NUDGE.get(n, (0, 0))
        num_badge(d, px + dx, py + dy, n, r=8)


# ---------------------------------------------------------------- layout
def render():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 8
    CW = W - 2 * M  # 1008
    y = M

    # kicker
    d.text((M, y), "THE WORLD ON ONE PAGE  \u00b7  EVERY ITEM DATED  \u00b7  NEWS OF SUNDAY, IN ANY TIME ZONE",
           font=F(SANS_B, 11), fill=NAVY)
    d.text((W - M - d.textlength("AFTERNOON EDITION \u00b7 13:00 UTC", font=F(SANS_B, 11)), y),
           "AFTERNOON EDITION \u00b7 13:00 UTC", font=F(SANS_B, 11), fill=RED)
    y += 18
    d.line([M, y, W - M, y], fill=INK, width=2)
    y += 4

    # masthead
    mh = 88
    d.rectangle([M, y, W - M, y + mh], fill=NAVY)
    d.text((M + 12, y + 8), "Sunday 6 December 2026", font=F(SERIF_B, 47), fill=(255, 255, 255))
    d.text((M + 12, y + 66), MASTHEAD_SUB, font=F(SANS, 13), fill=(210, 220, 235))
    # red count box
    bx0, bx1 = W - M - 212, W - M
    d.rectangle([bx0, y + 6, bx1 - 6, y + mh - 6], fill=RED)
    d.text((bx0 + 12, y + 12), "DATED STORIES", font=F(SANS_B, 12), fill=(255, 255, 255))
    d.text((bx0 + 12, y + 32), "35", font=F(SERIF_B, 34), fill=(255, 255, 255))
    d.text((bx0 + 96, y + 40), "6 CONTINENTS", font=F(SANS_B, 10), fill=(255, 255, 255))
    d.text((bx0 + 96, y + 56), "10 FIELDS", font=F(SANS_B, 10), fill=(255, 255, 255))
    y += mh + 4

    # UTC timeline strip
    th = 20
    d.rectangle([M, y, W - M, y + th], fill=NAVY2)
    tx = M + 8
    d.text((tx, y + 4), "SUNDAY IN UTC", font=F(SANS_B, 11), fill=(255, 210, 60))
    tx += d.textlength("SUNDAY IN UTC", font=F(SANS_B, 11)) + 14
    for t, label in TIMELINE:
        d.text((tx, y + 4), t, font=F(SANS_B, 11), fill=(255, 210, 60))
        tx += d.textlength(t, font=F(SANS_B, 11)) + 5
        d.text((tx, y + 4), label, font=F(SANS, 11), fill=(255, 255, 255))
        tx += d.textlength(label, font=F(SANS, 11)) + 16
    y += th + 4

    # stat strip
    sh = 44
    cell = CW / 6
    for i, (big, label) in enumerate(STATS):
        cx = M + i * cell
        if i:
            d.line([cx, y + 4, cx, y + sh - 4], fill=LIGHT_LINE, width=1)
        d.text((cx + 8, y + 2), big, font=F(SERIF_B, 22), fill=RED)
        text_block(d, cx + 8, y + 26, label, F(SANS, 9), INK, cell - 14, leading=11, max_lines=2)
    d.line([M, y + sh, W - M, y + sh], fill=INK, width=1)
    y += sh + 6

    # 4 big cards
    bw = (CW - 3 * 8) // 4
    bh = 232
    for i, s in enumerate(BIG):
        cx = M + i * (bw + 8)
        d.rectangle([cx, y, cx + bw, y + bh], fill=CARD_BG, outline=INK, width=1)
        illus = {"hormuz": illus_hormuz, "knesset": illus_knesset,
                 "gaza": illus_gaza, "bondi": illus_bondi,
                 "gambia": illus_gambia}[s["illus"]]
        illus(d, cx + 1, y + 1, bw - 2, 104)
        num_badge(d, cx + 16, y + 110, s["n"])
        d.text((cx + 32, y + 102), s["region"], font=F(SANS_B, 9), fill=RED)
        yy = text_block(d, cx + 8, y + 118, s["head"], F(SERIF_B, 15), INK, bw - 16,
                        leading=15, max_lines=3)
        yy = text_block(d, cx + 8, yy + 2, s["body"], F(SANS, 10), INK, bw - 16,
                        leading=11, max_lines=3)
        yy = text_block(d, cx + 8, yy + 3, "WHY:  " + s["why"], F(SANS, 9),
                        (90, 30, 30), bw - 16, leading=11, max_lines=2)
        d.text((cx + 8, y + bh - 16), s["src"], font=F(SANS, 8), fill=GREY)
        d.rectangle([cx, y, cx + bw, y + bh], outline=INK, width=1)
    y += bh + 8

    # 11 small cards, 3 rows x 4 (last row 3)
    sw, sh2 = bw, 92
    for row in range(3):
        for col in range(4):
            idx = row * 4 + col
            if idx >= len(SMALL):
                continue
            s = SMALL[idx]
            cx = M + col * (sw + 8)
            cy = y + row * (sh2 + 8)
            d.rectangle([cx, cy, cx + sw, cy + sh2], fill=CARD_BG, outline=INK, width=1)
            iw = 64
            illus_small(d, s["illus"], cx + 1, cy + 1, iw - 2, sh2 - 2)
            num_badge(d, cx + iw + 12, cy + 12, s["n"], r=9)
            tx0 = cx + iw + 8
            yy = text_block(d, tx0, cy + 22, s["head"], F(SERIF_B, 12), INK, sw - iw - 14,
                            leading=13, max_lines=2)
            yy = text_block(d, tx0, yy + 1, s["body"], F(SANS, 9), INK, sw - iw - 14,
                            leading=10, max_lines=3)
            d.text((tx0, cy + sh2 - 13), s["src"], font=F(SANS_B, 8), fill=TEAL)
    y += 3 * sh2 + 2 * 8 + 8

    # bottom: map + ALSO ON
    by = y
    bh2 = 195
    map_w = 330
    d.rectangle([M, by, M + map_w, by + bh2], fill=CARD_BG, outline=INK, width=1)
    d.text((M + 8, by + 6), "WHERE SUNDAY HAPPENED \u00b7 pins = story nos.",
           font=F(SANS_B, 10), fill=NAVY)
    draw_map(d, M + 6, by + 24, map_w - 12, bh2 - 30)
    d.text((M + 8, by + bh2 - 14), "Colour = region \u00b7 own outline drawing",
           font=F(SANS, 8), fill=GREY)

    ax = M + map_w + 8
    aw = W - M - ax
    d.rectangle([ax, by, ax + aw, by + bh2], fill=CARD_BG, outline=INK, width=1)
    d.text((ax + 8, by + 6), "ALSO ON SUNDAY 6 DECEMBER", font=F(SANS_B, 12), fill=RED)
    d.text((ax + aw - 118, by + 6), "16\u201335 \u00b7 DATED 6 DEC", font=F(SANS_B, 10), fill=NAVY)
    d.line([ax, by + 24, ax + aw, by + 24], fill=INK, width=1)
    col_w = (aw - 24) / 2
    for i, item in enumerate(ALSO_ON):
        col = 0 if i < 10 else 1
        row = i if i < 10 else i - 10
        ix = ax + 8 + col * (col_w + 8)
        iy = by + 30 + row * 16
        d.text((ix, iy), str(16 + i), font=F(SANS_B, 10), fill=RED)
        d.text((ix + 22, iy), item, font=F(SANS, 9), fill=INK)
    y = by + bh2 + 6

    # DATE CHECK box
    d.rectangle([M, y, W - M, y + 44], outline=RED, width=2)
    d.text((M + 8, y + 5), "DATE CHECK.", font=F(SANS_B, 11), fill=RED)
    text_block(d, M + 8, y + 22, "Big stories of 4\u20135 Dec, NOT Sunday news, so left out: " + EXCLUDED,
               F(SANS, 10), INK, CW - 16, leading=12, max_lines=2)
    y += 44 + 6

    # footer
    text_block(d, M, y, FOOTER_NOTE, F(SANS, 9), INK, CW, leading=11, max_lines=1)
    y += 20
    d.text((M, y), FOOTER_SRC, font=F(SANS, 8), fill=GREY)
    y += 10
    assert y <= H - 4, f"layout overflow: y={y}"
    return img


def main():
    img = render()
    img.save(OUT, "PNG", optimize=True)
    import hashlib
    b = open(OUT, "rb").read()
    print(f"wrote {OUT} {len(b)} bytes sha256={hashlib.sha256(b).hexdigest()[:16]}")


if __name__ == "__main__":
    main()
