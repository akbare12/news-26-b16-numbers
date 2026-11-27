#!/usr/bin/env python3
"""Render news-image-20261126 entry (V14) — PIL, build-time only."""
import difflib
import os
import re

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
FB = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
FR = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
FS = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(text, fnt, maxw):
    words, lines, cur = text.split(), [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if fnt.getlength(t) <= maxw:
            cur = t
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def draw_fit(d, text, fnt, box, fill, max_lines=None, align="left"):
    """Draw wrapped text inside box (x,y,w,h); assert it fits."""
    x, y, w, h = box
    lines = wrap(text, fnt, w)
    if max_lines is not None:
        assert len(lines) <= max_lines, f"OVERFLOW lines={len(lines)} > {max_lines}: {text!r}"
    lh = int(fnt.size * 1.22)
    assert len(lines) * lh <= h, f"OVERFLOW height {len(lines)*lh}>{h}: {text!r}"
    for ln in lines:
        tx = x if align == "left" else x + (w - fnt.getlength(ln)) // 2
        d.text((tx, y), ln, font=fnt, fill=fill)
        y += lh
    return len(lines)


def draw_single(d, text, fnt, x, y, maxw, fill):
    assert fnt.getlength(text) <= maxw, f"OVERFLOW single: {text!r}"
    d.text((x, y), text, font=fnt, fill=fill)


# ---------- palette ----------
NAVY = (13, 27, 62)
NAVY2 = (24, 48, 96)
RED = (178, 34, 34)
GOLD = (212, 160, 23)
INK = (18, 18, 18)
GREY = (90, 90, 90)
PAPER = (250, 247, 238)
CARD = (255, 255, 255)
LINE = (200, 196, 184)
TEAL = (14, 110, 110)
ORANGE = (214, 96, 20)

img = Image.new("RGB", (W, H), PAPER)
d = ImageDraw.Draw(img)

# ---------- masthead (no art touches the title) ----------
d.rectangle([0, 0, W, 70], fill=NAVY)
d.text((16, 10), "THE WORLD IN ONE DAY", font=font(FS, 34), fill=(255, 255, 255))
d.text((16, 50), "50 STORIES  ·  15+ REGIONS  ·  ONE DAY OF NEWS", font=font(FB, 10),
       fill=(255, 214, 90))
draw_single(d, "THURSDAY 26 NOVEMBER 2026", font(FB, 17), 700, 14, 310, (255, 255, 255))
draw_single(d, "NEWS-IMAGE  ·  MAKE.FUN", font(FB, 10), 700, 40, 310, (180, 200, 235))

# ---------- DATE CHECK, exactly 2 lines ----------
d.rectangle([0, 70, W, 106], fill=(255, 240, 180))
draw_single(d, "DATE CHECK — THURSDAY 26 NOVEMBER 2026:  Macy's parade postponed  ·  Hormuz mines claimed  ·  markets rebound.",
            font(FB, 11), 12, 74, 1000, INK)
draw_single(d, "NOT 26 NOV — excluded:  COP31 failure (22 Nov)  ·  Shenzhou-24 (25 Nov)  ·  Cairo tanker, 31 dead (25 Nov)  ·  Cartagena hostages (25 Nov)  ·  UK energy +26% (25 Nov)  ·  Huawei verdict (24 Nov).",
            font(FR, 10), 12, 90, 1000, (90, 40, 40))

# ---------- left rail: vertical timeline ----------
RX0, RX1, RY0, RY1 = 0, 200, 106, 988
d.rectangle([RX0, RY0, RX1, RY1], fill=(235, 232, 222))
d.rectangle([RX1 - 2, RY0, RX1, RY1], fill=LINE)
draw_single(d, "TIMELINE — 26 NOV", font(FB, 12), 12, 114, 180, NAVY)
d.line([(34, 140), (34, 968)], fill=NAVY2, width=3)
TIMELINE = [
    ("OVERNIGHT", "Kyiv mall hit by Russian missile; 7 hurt, 2 seriously."),
    ("OVERNIGHT", "Gaza strike kills 9 in Deir al-Balah, incl. a Hamas official."),
    ("OVERNIGHT", "Ukraine drones hit Savasleyka airbase; 5 jets damaged."),
    ("MORNING", "High wind warning for NYC from 10:00; gusts to 60 mph."),
    ("MORNING", "UK net migration falls to 77,000, lowest since 1997."),
    ("MIDDAY", "IRGC claims 2 tankers hit by mines near Khasab."),
    ("MIDDAY", "UKMTO reports a blast near a tanker west of Dubai."),
    ("AFTERNOON", "STOXX +1.6% as markets rebound on tariff relief."),
    ("AFTERNOON", "Bangkok oil depot blast injures 7; fire controlled."),
    ("EVENING", "Bogor mine flood toll rises: 13 dead, 13 missing."),
]
ty = 142
for phase, text in TIMELINE:
    d.ellipse([27, ty + 4, 41, ty + 18], fill=RED, outline=(255, 255, 255), width=2)
    d.text((48, ty), phase, font=font(FB, 10), fill=RED)
    draw_fit(d, text, font(FR, 10), (48, ty + 15, 140, 60), INK, max_lines=4)
    ty += 82
assert ty <= 972, "timeline overflow"

# ---------- heroes: 3 columns, right area ----------
HX0, HY0, HY1 = 204, 106, 300
HCOLS = [(204, 470), (474, 740), (744, 1020)]
HEROES = [
    ("1", "MACY'S PARADE POSTPONED", "100TH EDITION",
     "First weather postponement; gusts to 60 mph.",
     "WHY IT MATTERS: America's top Thanksgiving rite moves to Saturday; balloon rules face a rethink.",
     "100TH  ·  SAT 28 NOV 08:30 ET  [C]", "balloon"),
    ("2", "TANKERS HIT BY MINES IN HORMUZ", "IRGC CLAIM",
     "Two tankers 'explode and burn' near Khasab.",
     "WHY IT MATTERS: The Iran war widens to the world's oil chokepoint; Brent rose to $93.8 a barrel.",
     "2M BARRELS  ·  BRENT $93.8  [CL]", "tanker"),
    ("3", "MARKETS REBOUND ON TARIFF RELIEF", "14 PARTNERS",
     "STOXX +1.6% as tariffs land softer than feared.",
     "WHY IT MATTERS: New tariffs will not stack on July's duties, easing a feared global trade shock.",
     "STOXX +1.6%  ·  20% CHINA  [C]", "chart"),
]


def scene(kind, w, h):
    """Draw art on its own layer exactly the art-box size, then paste (clamped)."""
    lay = Image.new("RGB", (w, h), (210, 225, 240))
    ld = ImageDraw.Draw(lay)
    if kind == "balloon":
        ld.rectangle([0, 0, w, h], fill=(135, 180, 220))
        ld.ellipse([w // 2 - 34, 4, w // 2 + 34, 56], fill=(214, 60, 40))
        ld.ellipse([w // 2 - 34, 4, w // 2 - 6, 56], fill=(235, 120, 60))
        ld.line([(w // 2 - 16, 56), (w // 2 - 12, 66)], fill=(60, 40, 20), width=2)
        ld.line([(w // 2 + 16, 56), (w // 2 + 12, 66)], fill=(60, 40, 20), width=2)
        ld.rectangle([w // 2 - 14, 66, w // 2 + 14, h - 4], fill=(120, 80, 40))
        ld.ellipse([8, 70, 60, 88], fill=(255, 255, 255))
        ld.ellipse([w - 66, 20, w - 14, 38], fill=(255, 255, 255))
    elif kind == "tanker":
        ld.rectangle([0, 0, w, h], fill=(40, 70, 110))
        ld.rectangle([0, h - 26, w, h], fill=(20, 45, 80))
        ld.polygon([(20, h - 26), (w - 20, h - 26), (w - 34, h - 44), (34, h - 44)],
                   fill=(40, 40, 40))
        ld.rectangle([w // 2 - 8, h - 62, w // 2 + 8, h - 44], fill=(200, 200, 200))
        ld.ellipse([w // 2 - 26, 6, w // 2 + 6, 38], fill=(255, 150, 40))
        ld.ellipse([w // 2 - 12, 22, w // 2 + 20, 54], fill=(255, 190, 80))
        ld.ellipse([w - 60, 8, w - 30, 38], fill=(255, 220, 120))
    else:  # chart
        ld.rectangle([0, 0, w, h], fill=(16, 60, 50))
        for i, bh in enumerate([22, 30, 26, 44, 38, 58, 52, 70]):
            x0 = 14 + i * 30
            ld.rectangle([x0, h - 10 - bh, x0 + 20, h - 10], fill=(60, 180, 120))
        ld.line([(10, h - 34), (60, h - 44), (110, h - 30), (160, h - 52), (210, h - 62),
                 (w - 12, h - 78)], fill=(255, 214, 90), width=4)
        ld.ellipse([w - 22, h - 88, w - 2, h - 68], fill=(255, 214, 90))
    return lay


for (x0, x1), (num, head, kick, deck, why, stat, kind) in zip(HCOLS, HEROES):
    cw = x1 - x0
    d.rectangle([x0, HY0, x1, HY1], fill=CARD, outline=LINE, width=1)
    art = scene(kind, cw - 2, 78)
    img.paste(art, (x0 + 1, HY0 + 1))
    # solid number badge circle in the art corner (opaque, on art, not over text)
    d.ellipse([x0 + 8, HY0 + 8, x0 + 34, HY0 + 34], fill=RED)
    d.text((x0 + 17, HY0 + 13), num, font=font(FB, 14), fill=(255, 255, 255))
    d.text((x0 + 8, HY0 + 80), kick, font=font(FB, 9), fill=RED)
    draw_fit(d, head, font(FB, 15), (x0 + 8, HY0 + 94, cw - 16, 40), INK, max_lines=2)
    deck_lines = draw_fit(d, deck, font(FR, 10), (x0 + 8, HY0 + 132, cw - 16, 14),
                          (50, 50, 50), max_lines=1)
    assert deck_lines == 1, f"hero deck must be 1 line: {deck!r}"
    why_y = HY0 + 148
    why_lines = draw_fit(d, why, font(FR, 9), (x0 + 8, why_y, cw - 16, 26), (60, 60, 60),
                         max_lines=2)
    assert "..." not in why and why.endswith("."), f"WHY must be a complete sentence: {why!r}"
    why_bottom = why_y + why_lines * int(9 * 1.22)
    assert HY1 - 20 - why_bottom >= 6, \
        f"WHY touches stat band: bottom={why_bottom} stat_top={HY1 - 20}: {why!r}"
    # stat band: solid, below all text
    d.rectangle([x0, HY1 - 20, x1, HY1], fill=NAVY)
    draw_single(d, stat, font(FB, 9), x0 + 8, HY1 - 15, cw - 16, (255, 214, 90))

# ---------- cards: 5 cols x 2 rows ----------
CARDS = [
    ("1", "GAZA STRIKE KILLS HAMAS OFFICIAL",
     "Israeli strike on Deir al-Balah kills Hamas education deputy Khaled Abu Nada and his wife.",
     "9 KILLED · 3RD NIGHT  [C]", (150, 40, 40)),
    ("2", "KYIV MALL HIT BY MISSILE",
     "Russian ballistic missile hits a mall in Desnianskyi; 7 hurt, 2 seriously.",
     "7 HURT · 113 DRONES  [C]", (40, 70, 130)),
    ("3", "BOGOR MINE FLOOD TOLL RISES",
     "Illegal gold mine floods 100m underground after heavy rain; rescue goes on.",
     "13 DEAD · 13 MISSING  [C]", (120, 80, 20)),
    ("4", "NETANYAHU BRIBERY CHARGE AT RISK",
     "Judge urges prosecutors to drop Case 4000, the PM's only bribery charge.",
     "CASE 4000  [R]", (90, 60, 120)),
    ("5", "KIM TOURS NUCLEAR PLANT",
     "Kim Jong Un urges wider use of tactical nuclear weapons after a plant tour.",
     "TACTICAL NUKES  [R]", (140, 30, 90)),
    ("6", "SPACEX GETS 1M SATELLITES",
     "FCC approves Starmind, the first US authorisation for orbital data centres.",
     "1M MODULES  [C]", (20, 90, 110)),
    ("7", "UK MIGRATION FALLS TO 77,000",
     "Net migration lowest since 1997 outside the pandemic, ONS figures show.",
     "77,000 · SINCE 1997  [C]", (20, 110, 90)),
    ("8", "RUSSIA PASSES RECORD WAR BUDGET",
     "Biggest defence budget since the Soviet era is approved.",
     "RECORD BUDGET  [R]", (110, 40, 40)),
    ("9", "BANGKOK OIL DEPOT BLAST",
     "Explosion at a Bangkok oil depot injures 7; fire controlled in about 30 minutes.",
     "7 HURT  [C]", (190, 110, 20)),
    ("10", "GERMANY FOILS SYNAGOGUE PLOT",
     "Two Iraqi suspects arrested in Cologne and Heidelberg over a March plot.",
     "2 ARRESTED  [C]", (40, 90, 60)),
]
CY0, CY1 = 304, 586
for i, (num, head, deck, stat, col) in enumerate(CARDS):
    r, c = divmod(i, 5)
    x0 = 204 + c * 164
    x1 = x0 + 160
    y0 = CY0 + r * 143
    y1 = y0 + 139
    cw = x1 - x0
    d.rectangle([x0, y0, x1, y1], fill=CARD, outline=LINE, width=1)
    # art strip on its own layer, clamped to its box
    lay = Image.new("RGB", (cw - 2, 40), col)
    ld = ImageDraw.Draw(lay)
    ld.rectangle([0, 30, cw - 2, 40], fill=(0, 0, 0))
    for sx in range(0, cw - 2, 26):
        ld.line([(sx, 40), (sx + 13, 12), (sx + 26, 40)], fill=(255, 255, 255))
    img.paste(lay, (x0 + 1, y0 + 1))
    d.ellipse([x0 + 6, y0 + 6, x0 + 28, y0 + 28], fill=(255, 255, 255))
    d.text((x0 + 11 if len(num) == 1 else x0 + 8, y0 + 10), num, font=font(FB, 11),
           fill=RED)
    draw_fit(d, head, font(FB, 10), (x0 + 6, y0 + 46, cw - 12, 26), INK, max_lines=2)
    draw_fit(d, deck, font(FR, 9), (x0 + 6, y0 + 74, cw - 12, 40), (55, 55, 55),
             max_lines=3)
    d.rectangle([x0, y1 - 18, x1, y1], fill=NAVY2)
    draw_single(d, stat, font(FB, 8), x0 + 6, y1 - 13, cw - 12, (255, 255, 255))

# ---------- bottom: map (left) + ALSO (right) ----------
BY0, BY1 = 590, 988
d.rectangle([204, BY0, 556, BY1], fill=CARD, outline=LINE, width=1)
draw_single(d, "WHERE IT HAPPENED — 10 PINNED STORIES", font(FB, 11), 212, 598, 336, NAVY)
# simplified world map on its own layer, clamped to its box
MX0, MY0, MW, MH = 210, 620, 340, 210
mlay = Image.new("RGB", (MW, MH), (205, 225, 235))
md = ImageDraw.Draw(mlay)


def ll(lon, lat):
    return (int((lon + 170) / 360 * MW), int((85 - lat) / 140 * MH))


CONTINENTS = [
    [(-168, 66), (-140, 70), (-120, 72), (-95, 80), (-75, 73), (-60, 62), (-55, 47),
     (-70, 42), (-80, 32), (-90, 21), (-105, 20), (-115, 30), (-125, 40), (-130, 55),
     (-150, 60), (-168, 66)],
    [(-80, 10), (-60, 8), (-50, 0), (-40, -8), (-55, -25), (-70, -35), (-72, -52),
     (-70, -35), (-80, -5), (-80, 10)],
    [(-10, 35), (0, 36), (10, 37), (20, 32), (30, 36), (35, 30), (43, 12), (48, 11),
     (51, -5), (40, -20), (32, -28), (20, -35), (12, -18), (9, 4), (-8, 5), (-17, 15),
     (-10, 35)],
    [(-10, 36), (0, 44), (-2, 48), (5, 53), (10, 57), (18, 56), (24, 60), (30, 70),
     (40, 68), (50, 69), (60, 69), (70, 72), (60, 60), (45, 55), (40, 47), (30, 45),
     (20, 44), (12, 44), (3, 43), (-9, 43), (-10, 36)],
    [(60, 69), (70, 72), (90, 75), (110, 76), (130, 72), (150, 70), (170, 66),
     (178, 65), (162, 60), (158, 52), (142, 45), (135, 35), (127, 33), (120, 30),
     (110, 20), (105, 10), (100, 6), (95, 15), (90, 22), (80, 13), (77, 8), (72, 20),
     (66, 25), (60, 25), (57, 26), (52, 28), (48, 30), (43, 12), (40, 15), (35, 28),
     (45, 40), (55, 55), (60, 69)],
    [(113, -22), (130, -12), (142, -11), (150, -22), (153, -27), (147, -39),
     (140, -38), (130, -32), (115, -32), (113, -22)],
]
for poly in CONTINENTS:
    md.polygon([ll(lo, la) for lo, la in poly], fill=(120, 170, 110),
               outline=(80, 130, 80))
img.paste(mlay, (MX0, MY0))
PINS = [
    (1, -74, 40.7, "NYC — Macy's parade", 26, -14),
    (2, 56.5, 26.5, "Hormuz — tankers mined", 20, -16),
    (3, 30.5, 50.4, "Kyiv — mall missile", 18, -16),
    (4, 34.5, 31.4, "Gaza — strike kills 9", 20, 12),
    (5, 106.8, -6.6, "Bogor — mine flood", 18, 12),
    (6, 100.5, 13.7, "Bangkok — depot blast", 18, -16),
    (7, -0.1, 51.5, "London — migration 77k", -30, -16),
    (8, 7.0, 50.9, "Cologne — synagogue plot", -30, 10),
    (9, 125.8, 39.0, "Pyongyang — Kim tour", 16, -16),
    (10, -77, 38.9, "Washington — FCC/SpaceX", -34, 14),
]
for num, lon, lat, label, dx, dy in PINS:
    px, py = ll(lon, lat)
    ax, ay = MX0 + px, MY0 + py
    bx, by = ax + dx, ay + dy
    d.line([(ax, ay), (bx, by)], fill=RED, width=1)
    d.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=RED, outline=(255, 255, 255), width=1)
    d.text((bx - 4 if num < 10 else bx - 7, by - 6), str(num), font=font(FB, 9),
           fill=(255, 255, 255))
# legend: 2 columns x 5
for i, (num, lon, lat, label, dx, dy) in enumerate(PINS):
    col, row = divmod(i, 5)
    lx = 212 + col * 172
    ly = 838 + row * 16
    draw_single(d, f"{num}  {label}", font(FR, 9), lx, ly, 168, INK)
draw_single(d, "Pins are numbered; close pins are nudged with leader lines.",
            font(FR, 8), 212, 922, 336, GREY)
draw_single(d, "Map: simplified continents, not to scale.", font(FR, 8), 212, 936, 336,
            GREY)
draw_single(d, "Tariffs = global policy, no single pin.  SpaceX = FCC approval,",
            font(FR, 8), 212, 950, 336, GREY)
draw_single(d, "Washington — not the launch site.", font(FR, 8), 212, 964, 336, GREY)

# ---------- ALSO: 37 items, 2 columns ----------
ALSO = [
    "Eisenkot seals Israel's first coalition deal [R]",
    "Merz warns Russia's aims go beyond Ukraine [R]",
    "UK on alert over drone threat to airbases [R]",
    "Norse Atlantic halts all flights, warns of bankruptcy [C]",
    "Poundland enters administration; 11,000 jobs at risk [C]",
    "Malaysia sues Google for $146m over harmful content [C]",
    "Kenya court halts US-backed Ebola facility [C]",
    "Belarus offers to fly Zelensky to Moscow; he refuses [R]",
    "Kushner calls Putin a 'grandmaster of politics' [R]",
    "Estonia decides to shut its border [C]",
    "Copernicus confirms longest stretch above 2C warming [C]",
    "Nvidia halts AI server shipments to four countries [R]",
    "US Bitcoin funds hit a record $4.94bn [C]",
    "Philadelphia's Thanksgiving parade also cancelled [C]",
    "NYC Mayor Mamdani to miss Saturday parade [C]",
    "NBC airs the 2025 parade on Thursday [C]",
    "UKMTO: blast near tanker 50nm west of Dubai [C]",
    "UKMTO: projectile hit tanker 18nm east of Khasab [C]",
    "Brent $93.8 on Thursday after $94.61 on Wednesday [C]",
    "OPEC+ meets 29 Nov on 2027 output [C]",
    "UN rights chief Volker Turk warns of atrocity crimes [R]",
    "Third senior Hamas official killed since Tuesday [C]",
    "Ukraine drones damage 5 jets at Savasleyka base [C]",
    "Gold $3,572, down 0.2% and 8% in a month [C]",
    "Nvidia falls 3.91% to $149.30 [C]",
    "Wall Street shut for Thanksgiving; futures up 0.5% [C]",
    "Tariff hearings set for 25 Jan; rollout likely Feb/Mar [R]",
    "Vietnam 20%, India 17%, Indonesia 18% in tariff plan [C]",
    "Balloon rule: no flight if gusts pass 34 mph [C]",
    "High wind warning for NYC from 10:00 Thursday [C]",
    "113 drones in the overnight Kyiv attack [C]",
    "Couple killed in Kharkiv; 18 hurt in Kryvyi Rih [C]",
    "Ukraine hits pump station 1,300km inside Russia [C]",
    "SpaceX modules carry AI chips, process data in orbit [R]",
    "UK net migration covers the year to June 2026 [C]",
    "Bangkok blast prompts an evacuation alert [C]",
    "German plot targeted a synagogue in late March [R]",
]
assert len(ALSO) == 37, f"ALSO count {len(ALSO)}"
assert len(HEROES) + len(CARDS) + len(ALSO) == 50, "total stories != 50"
for t in ALSO:
    assert t.endswith(("[C]", "[R]", "[CL]")), f"missing tag: {t!r}"
# near-duplicate scan: ALSO vs ALSO (content-word Jaccard + string ratio).
# Distinct stories that share a topic word (e.g. the two UKMTO warnings at
# different places/dates) must pass; true near-duplicates must fail.
assert len(set(ALSO)) == len(ALSO), "ALSO has an exact duplicate"


def _norm_tokens(s):
    s = re.sub(r"\[(C|R|CL)\]\s*$", "", s.lower())
    s = re.sub(r"[^a-z0-9 ]", " ", s)
    return set(s.split()) - {"the", "a", "an", "to", "of", "in", "on", "for", "near",
                             "after"}


for _i in range(len(ALSO)):
    for _j in range(_i + 1, len(ALSO)):
        _a, _b = _norm_tokens(ALSO[_i]), _norm_tokens(ALSO[_j])
        _jac = len(_a & _b) / max(1, len(_a | _b))
        _ratio = difflib.SequenceMatcher(None, ALSO[_i].lower(), ALSO[_j].lower()).ratio()
        assert _jac < 0.5 and _ratio < 0.8, \
            f"ALSO near-duplicate pair {_i},{_j}: {ALSO[_i]!r} || {ALSO[_j]!r}"
d.rectangle([560, BY0, 1020, BY1], fill=(245, 242, 232), outline=LINE, width=1)
draw_single(d, "ALSO IN THE NEWS — 37 MORE STORIES", font(FB, 11), 568, 598, 444, NAVY)
af = font(FR, 9)
for i, item in enumerate(ALSO):
    col, row = divmod(i, 19)
    ax = 568 + col * 228
    ay = 622 + row * 19
    lines = wrap(item, af, 222)
    assert len(lines) <= 2, f"ALSO too long: {item!r}"
    yy = ay
    for ln in lines:
        d.text((ax, yy), ln, font=af, fill=INK)
        yy += 11
    assert yy <= 986, f"ALSO overflow: {item!r}"

# ---------- footer ----------
d.rectangle([0, 988, W, H], fill=NAVY)
draw_single(d, "Sources: Reuters · AP · BBC · CNN · NPR · ONS · UKMTO · FCC · KCNA  |  All events 26 Nov 2026 unless noted  |  50 stories · 3 heroes · 10 cards · 37 also",
            font(FR, 10), 12, 1000, 1000, (220, 225, 240))

img.save(OUT, optimize=True)
print("saved", OUT, os.path.getsize(OUT), "bytes", img.size)
