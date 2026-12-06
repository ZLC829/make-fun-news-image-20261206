#!/usr/bin/env python3
"""Build the 6 December 2026 one-image world-news front page.

All text is typeset here; the thirteen illustrations in assets-v3/ were
generated for this entry as three detailed editorial sheets and sliced.
V2: concrete-outcome leads, claims demoted to briefs, numbered map pins
matching the cards, confirmed-only numbers, past-only timeline.
Output: entry.png, 1024x1024.
"""
import os
import textwrap

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
W = H = 1024
NAVY = (10, 32, 64)
NAVY2 = (16, 48, 92)
CREAM = (247, 243, 232)
PAPER = (255, 253, 247)
GOLD = (232, 164, 32)
RED = (196, 38, 44)
TEAL = (14, 116, 124)
INK = (24, 28, 36)
GREY = (96, 100, 108)
LINE = (186, 176, 152)

FD = "/usr/share/fonts/truetype/liberation/"


def font(name, size):
    return ImageFont.truetype(FD + name, size)


SANS = "LiberationSans-Regular.ttf"
SANSB = "LiberationSans-Bold.ttf"
SERIFB = "LiberationSerif-Bold.ttf"


def wrap(draw, text, fnt, width):
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_text(draw, xy, text, fnt, fill, width, leading=None, max_lines=99):
    x, y = xy
    leading = leading or int(fnt.size * 1.18)
    for line in wrap(draw, text, fnt, width)[:max_lines]:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


FOCUS = {"gambia": 0.45, "riyadh": 0.35, "watercannon": 0.45,
         "redkino": 0.4, "hormuz": 0.45, "australia": 0.45,
         "ladakh": 0.4, "bitcoin": 0.45, "f1": 0.5, "gaza": 0.45,
         "fujian": 0.45, "forthood": 0.45, "doha": 0.45}


def cover(im, w, h, focus=0.5):
    scale = max(w / im.width, h / im.height)
    nw, nh = int(im.width * scale + 0.5), int(im.height * scale + 0.5)
    im = im.resize((nw, nh), Image.LANCZOS)
    x = (nw - w) // 2
    y = int((nh - h) * focus)
    return im.crop((x, y, x + w, y + h))


def card(draw, img, box, asset, kicker, status, status_color, headline,
         body, source, big=False, number=None):
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, 8, fill=PAPER, outline=LINE, width=1)
    ih = 104 if big else 60
    art = cover(Image.open(os.path.join(HERE, "assets-v3", asset + ".jpg"))
                .convert("RGB"), x1 - x0 - 2, ih, FOCUS.get(asset, 0.5))
    img.paste(art, (x0 + 1, y0 + 1))
    if number is not None:
        draw = ImageDraw.Draw(img)
        r = 10 if big else 8
        draw.ellipse((x0 + 5, y0 + 5, x0 + 5 + 2 * r, y0 + 5 + 2 * r),
                     fill=RED, outline=(255, 255, 255), width=2)
        nf = font(SANSB, 11 if big else 9)
        label = str(number)
        draw.text((x0 + 5 + r - draw.textlength(label, font=nf) / 2,
                   y0 + 5 + r - nf.size / 2 - 1), label, font=nf,
                  fill=(255, 255, 255))
    if big:
        badge = {"gambia": "49.04%", "riyadh": "2 DOWNED",
                 "watercannon": "5 DEC"}.get(asset)
        if badge:
            bf2 = font(SANSB, 13)
            bw = draw.textlength(badge, font=bf2) + 14
            draw.rounded_rectangle((x1 - bw - 6, y0 + 6, x1 - 6,
                                    y0 + 28), 5, fill=NAVY)
            draw.text((x1 - bw + 1, y0 + 10), badge, font=bf2,
                      fill=GOLD)
    pad = 9 if big else 7
    y = y0 + ih + 5
    kf = font(SANSB, 9 if big else 7.5)
    draw.text((x0 + pad, y), kicker, font=kf, fill=RED)
    sf = font(SANSB, 8 if big else 7)
    tw = draw.textlength(status, font=sf) + 10
    draw.rounded_rectangle((x1 - pad - tw, y - 1, x1 - pad, y + 12), 5,
                           fill=status_color)
    draw.text((x1 - pad - tw + 5, y + 1), status, font=sf, fill=(255, 255, 255))
    y += 15
    hf = font(SERIFB, 20 if big else 12)
    y = draw_text(draw, (x0 + pad, y), headline, hf, INK,
                  x1 - x0 - 2 * pad, leading=int(hf.size * 1.12),
                  max_lines=3 if big else 3)
    y += 2
    bf = font(SANS, 10.5 if big else 8.5)
    y = draw_text(draw, (x0 + pad, y), body, bf, (52, 56, 64),
                  x1 - x0 - 2 * pad, leading=int(bf.size * 1.25),
                  max_lines=3)
    if big:
        draw.text((x0 + pad, y1 - 15), source, font=font(SANS, 8),
                  fill=GREY)


LEADS = [
    ("gambia", "THE GAMBIA", "TODAY 6 DEC", RED,
     "Barrow leads Gambia count on 49% of votes",
     "03:00 GMT, 18.87% reported: Barrow 35,252 (49.04%), "
     "Darboe 29.81%. Marble ballots; result due Sunday.",
     "6 DEC 2026 - Alkamba Times / IEC reporting"),
    ("riyadh", "RIYADH, SAUDI ARABIA", "TODAY 6 DEC", RED,
     "Coalition: two drones downed over Riyadh",
     "Air defences intercepted two Houthi drones early Sunday, the coalition "
     "said, after Saturday attacks and a hit on Farasan port.",
     "6 DEC 2026 - Coalition / Arab News / Gulf News"),
    ("watercannon", "SOUTH CHINA SEA", "TODAY 6 DEC", RED,
     "US condemns China water-cannon incident",
     "Washington condemned Sunday after a water cannon hit a "
     "Philippine ship off Ilocos Norte on 5 Dec. No crew hurt.",
     "6 DEC 2026 - US Embassy / Reuters / PCG"),
]

SMALL = [
    ("redkino", "REDKINO", "REPORTED", TEAL,
     "Ukraine reportedly hits missile-fuel plant",
     "Monitoring channels reported strikes on the Redkino plant "
     "overnight, at least 10 explosions.",
     "6 DEC 2026 - Kyiv Independent / monitoring channels"),
    ("hormuz", "HORMUZ", "CLAIM", (160, 100, 0),
     "Iran claims 5 tankers exploded in Hormuz",
     "IRGC said Saturday five tankers burned during ship-to-ship "
     "transfers. AP could not verify; no ships named.",
     "Reported 6 Dec - IRGC / AP / Reuters"),
    ("australia", "AUSTRALIA", "6 DEC", RED,
     "Extreme fire danger as heat tops 40C",
     "Nine SA districts on total fire ban; Adelaide 38C, north "
     "44-45C. No major fire confirmed.",
     "6 DEC 2026 - Bureau of Meteorology / CFS"),
    ("ladakh", "LADAKH", "6 DEC", RED,
     "Ladakh counts votes after 71.85% turnout",
     "Counting Sunday: 100 seats, 266 candidates incl. 100 women. "
     "Polling was 4 Dec.",
     "6 DEC 2026 - Greater Kashmir / Ladakh admin"),
    ("bitcoin", "CRYPTO", "6 DEC", RED,
     "Bitcoin steadies at $44,123 after crash",
     "$44,123 at 04:13 UTC, after $40,833 Saturday. Worst week "
     "since 2022.",
     "6 DEC 2026 - Finnhub / CoinGecko"),
    ("f1", "ABU DHABI", "TODAY", NAVY2,
     "F1 finale today: Hadjar on pole",
     "58 laps, Yas Marina, 13:00 UTC. Antonelli champion; three "
     "fight for third.",
     "6 DEC 2026 - Formula 1 timetable"),
    ("gaza", "GAZA", "ONGOING", TEAL,
     "Storm floods Gaza tents; more rain due",
     "1.4m in tents; floods hit 12 camps, more rain due Sunday.",
     "6 DEC 2026 - UN / Al Jazeera / WHO"),
    ("fujian", "FUJIAN", "REPORTED", TEAL,
     "Five detained over tunnel fire that killed 26",
     "Truck burned in Jikeng tunnel Friday night; five detained, "
     "reported Sunday.",
     "Reported 6 Dec - CCTV"),
    ("forthood", "FORT HOOD", "6 DEC", RED,
     "First US military execution since 1961",
     "Nidal Hasan executed Sat 19:17 UTC, first US military "
     "execution since 1961.",
     "5-6 DEC 2026 - AP"),
    ("doha", "DOHA", "6 DEC", RED,
     "Doha Forum reaches final day",
     "Closes Sunday; 6,750 delegates, 126 countries. Araghchi "
     "met Saudi, Egyptian FMs Sat.",
     "6 DEC 2026 - IRNA / Qatar Tribune"),
    ("ukraine", "ZAPORIZHZHIA", "REPORTED", TEAL,
     "Nuclear plant back on grid after ceasefire",
     "Reconnected 17:46 Sat after 9th IAEA ceasefire.",
     "Reported 6 Dec - Energoatom / IAEA"),
    ("football", "FOOTBALL", "TODAY", NAVY2,
     "Derby Sunday across Europe",
     "Newcastle v Sunderland 14:00, Schalke v Dortmund 14:30, "
     "Tottenham v Arsenal 16:30 GMT.",
     "6 DEC 2026 - fixture lists"),
]

BRIEFS = [
    ("PAKISTAN", "Mine siege ended Sat: 8 hostages, 7 attackers dead."),
    ("CHANNEL", "Three crossing deaths in two days, incl. girl, 11."),
    ("FRANCE", "Paris to halve Russian tourist visas in 2027."),
    ("BRAZIL", "Bolsonaro discharged Sat, to house arrest."),
    ("VENEZUELA", "Stones thrown at Machado convoy Sat; no injuries."),
    ("LEBANON", "Hezbollah vows more protests; 80+ officers hurt."),
    ("ISRAEL", "Eisenkot deadline 21:59 GMT; bloc 48/120 seats."),
    ("DR CONGO", "11 nations tell rebels to halt advance on Uvira."),
    ("DR CONGO", "Ebola to 2 Dec: 12,550 cases, 6,209 deaths."),
    ("NVIDIA", "Late filing, control weaknesses; shares -7.81% Fri."),
    ("US MARKETS", "23-hour stock trading starts 21:00 ET tonight."),
    ("PNG", "PM strips defence minister pending inquiry Sun."),
    ("PHILIPPINES", "Duterte impeachment vote set for 17 Dec."),
    ("PLATEAU", "Papers: 62 killed in 3-4 Dec attacks, unconfirmed."),
    ("MI6 CLAIM", "600,000+ Russian troops killed, Metreweli said Sat."),
    ("TECHNOLOGY", "AI models found maths flaws in some cryptography."),
    ("YEMEN", "Coalition struck two missile launchers Sat."),
    ("YEMEN", "Houthis: Saudi strikes killed 8 Sat, incl. 4 children."),
]

NUMBERS = [
    ("49.04%", "Barrow, partial count"),
    ("18.87%", "Gambia reported 03:00"),
    ("71.85%", "Ladakh turnout"),
    ("100", "Ladakh council seats"),
    ("45C", "N. South Australia fcst"),
    ("$44,123", "Bitcoin 04:13 UTC"),
    ("26", "Fujian tunnel dead"),
    ("1.4m", "in Gaza tents"),
]

TIMELINE = [
    ("00:41", "Redkino strike reported"),
    ("01:23", "Riyadh drones reported"),
    ("03:00", "Gambia 18.87% reported"),
    ("03:03", "US condemns water cannon"),
    ("04:16", "PNG minister stripped"),
    ("05:00", "checked to here UTC"),
]


def main():
    img = Image.new("RGB", (W, H), CREAM)
    d = ImageDraw.Draw(img)

    # Masthead: navy name band, cream date block
    d.rectangle((0, 0, W, 26), fill=NAVY)
    d.text((18, 6), "THE WORLD IN ONE DAY", font=font(SANSB, 13), fill=GOLD)
    d.text((760, 7), "33 STORIES - 6 CONTINENTS - 15 ILLUSTRATED",
           font=font(SANSB, 11), fill=(255, 255, 255))
    d.text((16, 30), "SUNDAY 6 DECEMBER 2026", font=font(SERIFB, 44),
           fill=INK)
    d.text((18, 80), "Barrow leads Gambia count - drones downed over Riyadh - US condemns water cannon",
           font=font(SERIFB, 14), fill=RED)
    d.rectangle((0, 100, W, 103), fill=NAVY)

    # Timeline: full UTC day, solid = reported, hollow = scheduled
    d.rectangle((0, 103, W, 147), fill=NAVY)
    d.text((14, 110), "UTC\nTIMELINE", font=font(SANSB, 9), fill=GOLD)
    x0, x1, ty = 92, 1004, 125
    d.line((x0, ty, x1, ty), fill=(120, 140, 175), width=2)
    def tx(hour):
        return x0 + (x1 - x0) * hour / 24
    d.line((x0, ty, tx(5), ty), fill=GOLD, width=3)
    for hour in (0, 6, 12, 18, 24):
        d.line((tx(hour), ty - 4, tx(hour), ty + 4), fill=(255, 255, 255), width=1)
        lab = f"{hour:02d}"
        d.text((tx(hour) - 6, ty + 8), lab, font=font(SANS, 7),
               fill=(160, 180, 210))
    events = [(0.68, "00:41", "Redkino", True), (1.38, "01:23", "Riyadh", True),
              (3.0, "03:00", "Gambia", True),
              (3.05, "03:03", "water cannon", True),
              (4.27, "04:16", "PNG", True),
              (13.0, "13:00", "F1 finale", False),
              (16.5, "16:30", "derby", False),
              (21.98, "21:59", "Israel deadline", False)]
    for i, (hour, t, label, done) in enumerate(events):
        cx = tx(hour)
        if done:
            d.ellipse((cx - 4, ty - 4, cx + 4, ty + 4), fill=GOLD)
        else:
            d.ellipse((cx - 4, ty - 4, cx + 4, ty + 4), fill=NAVY,
                      outline=(255, 255, 255), width=2)
        above = i % 2 == 0
        text = t + " " + label
        tf = font(SANSB, 9)
        tw = d.textlength(text, font=tf)
        lx = min(max(cx - tw / 2, x0), x1 - tw)
        if i == 1:
            lx = cx - 34
        if i == 2:
            lx = cx - 6
        if i == 3:
            lx = cx + 2
        if i == 4:
            lx = cx + 8
        d.text((lx, ty - 19 if above else ty + 7), text, font=tf,
               fill=(255, 255, 255) if done else (180, 200, 230))
    d.text((tx(6.6), ty + 7), "checked to 05:00 UTC", font=font(SANS, 8),
           fill=GOLD)

    # Numbers strip: six verified figures
    ny0, ny1 = 151, 202
    d.rounded_rectangle((12, ny0, 1012, ny1), 8, fill=PAPER, outline=LINE)
    d.text((20, ny0 + 5), "THE DAY IN NUMBERS", font=font(SANSB, 9), fill=NAVY)
    shown = [NUMBERS[0], ("6,750", "Doha delegates"), NUMBERS[2], NUMBERS[6], NUMBERS[5], NUMBERS[7]]
    step = 1000 / len(shown)
    for i, (num, label) in enumerate(shown):
        cx = 12 + step * i + step / 2
        if i:
            d.line((12 + step * i, ny0 + 22, 12 + step * i, ny1 - 8),
                   fill=LINE, width=1)
        nf = font(SERIFB, 26)
        d.text((cx - d.textlength(num, font=nf) / 2, ny0 + 16), num,
               font=nf, fill=RED)
        lf = font(SANS, 9)
        d.text((cx - d.textlength(label, font=lf) / 2, ny0 + 40), label,
               font=lf, fill=(70, 74, 82))

    # Region tags with story counts (cards + briefs = 37)
    regions = [("AFRICA 4", TEAL), ("MIDDLE EAST 9", RED), ("ASIA 5", NAVY2),
               ("EUROPE 6", NAVY), ("AMERICAS 5", (150, 90, 30)),
               ("OCEANIA 2", TEAL), ("GLOBAL 2", GREY)]
    rx = 12
    for label, colour in regions:
        rf = font(SANSB, 9)
        tw = d.textlength(label, font=rf) + 18
        d.rounded_rectangle((rx, 206, rx + tw, 221), 8, fill=colour)
        d.text((rx + 9, 209), label, font=rf, fill=(255, 255, 255))
        rx += tw + 8

    # Lead cards
    margin, gap = 12, 8
    cw = (W - 2 * margin - 2 * gap) // 3
    for i, args in enumerate(LEADS):
        x = margin + i * (cw + gap)
        card(d, img, (x, 224, x + cw, 438), *args, big=True, number=i + 1)
        d = ImageDraw.Draw(img)

    # Small cards, two rows of six
    sw = (W - 2 * margin - 5 * gap) // 6
    for i, args in enumerate(SMALL):
        row, col = divmod(i, 6)
        x = margin + col * (sw + gap)
        y = 446 + row * 156
        card(d, img, (x, y, x + sw, y + 150), *args, big=False, number=i + 4)
        d = ImageDraw.Draw(img)

    # Bottom: map + briefs
    by0, by1 = 762, 936
    d.rounded_rectangle((12, by0, 352, by1), 8, fill=(219, 233, 242),
                        outline=LINE)
    d.text((22, by0 + 7), "WHERE IT HAPPENED", font=font(SANSB, 10), fill=NAVY)
    d.text((272, by0 + 7), "6 CONTINENTS", font=font(SANS, 8), fill=GREY)
    # Simplified world map: continent outlines in lon/lat, projected
    # equirectangularly into the map box.
    def proj(lon, lat):
        return (24 + (lon + 172) / 362 * 316,
                800 + (80 - lat) / 142 * 130)

    continents = [
        # North America
        [(-168, 65), (-158, 71), (-140, 70), (-128, 70), (-115, 68),
         (-100, 69), (-90, 69), (-82, 66), (-78, 62), (-65, 60),
         (-55, 52), (-65, 45), (-70, 42), (-74, 40), (-76, 35),
         (-80, 32), (-81, 26), (-84, 30), (-89, 30), (-94, 29),
         (-97, 26), (-97, 22), (-94, 18), (-90, 21), (-87, 21),
         (-88, 16), (-83, 9), (-79, 9), (-83, 15), (-90, 14),
         (-95, 16), (-102, 18), (-105, 20), (-110, 24), (-114, 29),
         (-117, 33), (-122, 37), (-124, 46), (-130, 54), (-140, 60),
         (-152, 60), (-162, 58)],
        # Greenland
        [(-45, 60), (-30, 68), (-22, 70), (-25, 76), (-40, 79),
         (-55, 76), (-53, 66)],
        # South America
        [(-79, 9), (-72, 12), (-64, 10), (-52, 5), (-44, -3),
         (-35, -8), (-39, -13), (-40, -22), (-48, -28), (-57, -34),
         (-62, -39), (-65, -45), (-67, -50), (-69, -54), (-71, -54),
         (-74, -48), (-73, -40), (-72, -30), (-70, -20), (-70, -15),
         (-75, -10), (-80, -5), (-80, 1), (-77, 4)],
        # Eurasia
        [(-9, 37), (-9, 43), (-2, 44), (-5, 48), (0, 50), (5, 53),
         (8, 57), (12, 56), (18, 56), (21, 59), (24, 58), (28, 60),
         (30, 64), (32, 70), (45, 68), (60, 69), (75, 72), (90, 75),
         (105, 77), (120, 73), (135, 72), (150, 70), (165, 69),
         (178, 66), (170, 60), (160, 55), (156, 51), (142, 50),
         (140, 40), (129, 38), (122, 38), (120, 34), (122, 31),
         (118, 25), (110, 20), (108, 12), (104, 8), (100, 6),
         (98, 10), (94, 17), (91, 22), (88, 22), (80, 13), (77, 8),
         (72, 20), (66, 25), (61, 25), (57, 27), (55, 24), (59, 22),
         (55, 17), (45, 12), (43, 12), (39, 20), (35, 28), (36, 36),
         (30, 36), (27, 37), (23, 36), (19, 40), (15, 38), (16, 42),
         (12, 44), (7, 44), (3, 43), (0, 39), (-2, 37)],
        # Africa
        [(-6, 35), (10, 37), (11, 34), (20, 32), (30, 31), (35, 28),
         (38, 22), (40, 15), (43, 12), (48, 11), (51, 12), (48, 5),
         (41, -2), (40, -10), (36, -20), (33, -26), (28, -33),
         (20, -35), (17, -32), (14, -22), (12, -15), (13, -5),
         (9, 0), (9, 4), (-8, 5), (-13, 8), (-17, 15), (-16, 21),
         (-15, 27), (-10, 31)],
        # Madagascar
        [(43, -16), (47, -15), (50, -16), (47, -24), (45, -25),
         (43, -22)],
        # Australia
        [(113, -22), (114, -28), (115, -34), (118, -35), (124, -33),
         (130, -32), (136, -35), (140, -38), (145, -38), (150, -37),
         (153, -30), (153, -25), (151, -20), (146, -19), (143, -15),
         (142, -11), (142, -14), (136, -15), (136, -12), (132, -11),
         (126, -14), (122, -17), (118, -20)],
        # Britain, Japan, New Zealand
        [(-5, 50), (-3, 53), (-5, 55), (-3, 58), (-1, 57), (0, 53),
         (1, 51)],
        [(130, 31), (133, 34), (137, 35), (140, 36), (141, 40),
         (142, 44), (140, 42), (139, 38), (135, 34), (131, 33)],
        [(167, -45), (172, -41), (174, -37), (176, -38), (173, -42),
         (169, -46)],
        # Indonesia / New Guinea
        [(95, 5), (100, 0), (104, -3), (106, -6), (102, -4), (97, 2)],
        [(109, 1), (113, 4), (117, 6), (119, 1), (117, -3), (110, -3)],
        [(131, -1), (136, -2), (141, -3), (146, -6), (150, -9),
         (147, -9), (142, -8), (136, -7), (132, -4)],
    ]
    for shape in continents:
        d.polygon([proj(lon, lat) for lon, lat in shape],
                  fill=(150, 185, 145), outline=(95, 130, 95))
    # Numbered pins matching cards 1-13 (Gulf cluster nudged apart).
    pins = [(-13, 14, 1), (42, 24, 2), (120, 18, 3), (36, 57, 4),
            (60, 30, 5), (134, -25, 6), (78, 34, 7), (-74, 40, 8),
            (56, 17, 9), (34, 31, 10), (118, 26, 11), (-98, 31, 12),
            (49, 29, 13), (31, 47, 14), (7, 51, 15)]
    for lon, lat, num in pins:
        px, py = proj(lon, lat)
        r = 6
        d.ellipse((px - r, py - r, px + r, py + r), fill=RED,
                  outline=(255, 255, 255), width=1)
        nf = font(SANSB, 7)
        label = str(num)
        d.text((px - d.textlength(label, font=nf) / 2, py - 4), label,
               font=nf, fill=(255, 255, 255))
    d.text((22, by1 - 16), "pins match the numbered cards",
           font=font(SANS, 7.5), fill=GREY)

    d.rounded_rectangle((360, by0, 1012, by1), 8, fill=PAPER, outline=LINE)
    d.text((370, by0 + 7), "AND ALSO ON 6 DECEMBER", font=font(SANSB, 10),
           fill=NAVY)
    d.text((952, by0 + 7), "18 more", font=font(SANS, 8), fill=GREY)
    colw = 316
    for i, (place, text) in enumerate(BRIEFS):
        col, row = divmod(i, 9)
        x = 370 + col * (colw + 8)
        y = by0 + 25 + row * 16.5
        d.text((x, y), place, font=font(SANSB, 7.6), fill=RED)
        pw = d.textlength(place + " ", font=font(SANSB, 7.6))
        lines = wrap(d, text, font(SANS, 7.6), colw - pw)
        if lines:
            d.text((x + pw, y), lines[0], font=font(SANS, 7.6), fill=INK)
        if len(lines) > 1:
            rest = " ".join(lines[1:])
            while rest and d.textlength(rest, font=font(SANS, 7.6)) > colw:
                rest = rest.rsplit(" ", 1)[0]
            d.text((x, y + 9), rest, font=font(SANS, 7.6), fill=INK)

    # Date check
    d.rounded_rectangle((12, 944, 1012, 1014), 8, fill=(253, 240, 236),
                        outline=RED, width=2)
    d.text((22, 950), "DATE CHECK", font=font(SANSB, 12), fill=RED)
    d.text((122, 952), "how this page keeps 6 December honest",
           font=font(SANS, 10), fill=GREY)
    notes = [
        "INCLUDED: happened or first reported on 6 Dec in some time zone; every card shows its status and the real event day.",
        "CLAIMS are attributed and kept out of the leads (Iran tankers, MI6 toll, Redkino strike). Gambia/Ladakh results pending.",
        "LEFT OUT as earlier days: Tunisia boat deaths 4 Dec, Sydney 40C peak 4 Dec, Mauritania boat 1-2 Dec, Kim Jong Un home 4 Dec.",
    ]
    for i, note in enumerate(notes):
        d.text((22, 968 + i * 14), "- " + note, font=font(SANS, 10),
               fill=INK)

    out = os.path.join(HERE, "entry.png")
    img.save(out, optimize=True)
    print(out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
