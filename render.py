#!/usr/bin/env python3
"""Build the 6 December 2026 one-image world-news front page.

All text is typeset here; the thirteen illustrations in assets-v2/ were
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
LINE = (214, 206, 188)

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
    ih = 96 if big else 56
    art = cover(Image.open(os.path.join(HERE, "assets-v2", asset + ".jpg"))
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
    hf = font(SERIFB, 20 if big else 13)
    y = draw_text(draw, (x0 + pad, y), headline, hf, INK,
                  x1 - x0 - 2 * pad, leading=int(hf.size * 1.12),
                  max_lines=3 if big else 3)
    y += 2
    bf = font(SANS, 10.5 if big else 8.5)
    y = draw_text(draw, (x0 + pad, y), body, bf, (52, 56, 64),
                  x1 - x0 - 2 * pad, leading=int(bf.size * 1.25),
                  max_lines=4 if big else 4)
    draw.text((x0 + pad, y1 - 14), source, font=font(SANS, 7.5 if big else 6.5),
              fill=GREY)


LEADS = [
    ("gambia", "THE GAMBIA", "TODAY 6 DEC", RED,
     "Barrow leads Gambia count on 49% of votes",
     "At 03:00 GMT, 18.87% reported: Barrow 35,252 votes (49.04%), "
     "Darboe 29.81%, Bensouda 15.06%. Marble ballots; result expected Sunday.",
     "6 DEC 2026 - Alkamba Times / IEC reporting"),
    ("riyadh", "RIYADH, SAUDI ARABIA", "TODAY 6 DEC", RED,
     "Coalition: two drones downed over Riyadh",
     "Air defences intercepted two Houthi drones early Sunday, the coalition "
     "said, after Saturday attacks and a hit on Farasan port.",
     "6 DEC 2026 - Coalition / Arab News / Gulf News"),
    ("watercannon", "SOUTH CHINA SEA", "TODAY 6 DEC", RED,
     "US condemns China water-cannon incident",
     "Washington condemned Sunday after China Coast Guard fired water "
     "cannon at a Philippine ship off Ilocos Norte on 5 Dec. No crew hurt.",
     "6 DEC 2026 - US Embassy / Reuters / PCG"),
]

SMALL = [
    ("redkino", "REDKINO, RUSSIA", "REPORTED 6 DEC", TEAL,
     "Ukraine reportedly hits missile-fuel plant",
     "Monitoring channels reported strikes on the sanctioned Redkino "
     "chemical plant overnight, with at least 10 explosions.",
     "6 DEC 2026 - Kyiv Independent / monitoring channels"),
    ("hormuz", "STRAIT OF HORMUZ", "CLAIM", GOLD,
     "Iran claims 5 tankers exploded in Hormuz",
     "IRGC said Saturday five tankers burned during ship-to-ship "
     "transfers. AP could not verify; no ships named.",
     "Reported 6 Dec - IRGC / AP / Reuters"),
    ("australia", "AUSTRALIA", "TODAY 6 DEC", RED,
     "Extreme fire danger as heat tops 40C",
     "Nine South Australian districts on total fire ban Sunday; Adelaide "
     "38C forecast, northern SA 44-45C. No major fire confirmed.",
     "6 DEC 2026 - Bureau of Meteorology / CFS"),
    ("ladakh", "LADAKH, INDIA", "TODAY 6 DEC", RED,
     "Ladakh counts votes after 71.85% turnout",
     "Counting Sunday for eight hill councils, 100 seats, 266 candidates "
     "including 100 women. Polling was 4 Dec in sub-zero cold.",
     "6 DEC 2026 - Greater Kashmir / Ladakh admin"),
    ("bitcoin", "CRYPTO MARKETS", "TODAY 6 DEC", RED,
     "Bitcoin steadies near $44,100 after crash",
     "About $44,123 at 04:13 UTC Sunday, after falling near $40,833 on "
     "Saturday. Worst week since 2022 continues.",
     "6 DEC 2026 - Finnhub / CoinGecko"),
    ("f1", "ABU DHABI", "SCHEDULED TODAY", NAVY2,
     "F1 finale today: Hadjar on pole",
     "58 laps at Yas Marina from 13:00 UTC. Antonelli already champion; "
     "Russell, Hamilton and Norris fight for third.",
     "6 DEC 2026 - Formula 1 timetable"),
    ("gaza", "GAZA", "ONGOING", TEAL,
     "Storm floods Gaza tents; more rain due",
     "About 1.4m people in tents; floods hit 12 camps, more rain "
     "expected Sunday; a 5-year-old drowned earlier this week.",
     "6 DEC 2026 - UN / Al Jazeera / WHO"),
    ("fujian", "FUJIAN, CHINA", "REPORTED 6 DEC", TEAL,
     "Five detained over tunnel fire that killed 26",
     "Truck burned in Jikeng tunnel near midnight Friday; five people "
     "detained, detention reported Sunday. Toll confirmed Saturday.",
     "Reported 6 Dec - CCTV"),
    ("forthood", "FORT HOOD, TEXAS", "TODAY 6 DEC", RED,
     "First US military execution since 1961",
     "Army executed Nidal Hasan by firing squad Sat 19:17 UTC "
     "(Sun in Asia), first US military execution since 1961.",
     "5-6 DEC 2026 - AP"),
    ("doha", "DOHA, QATAR", "TODAY 6 DEC", RED,
     "Doha Forum reaches final day",
     "Forum closes Sunday after Araghchi met Saudi and Egyptian foreign "
     "ministers Saturday; 6,750 delegates, 126 countries.",
     "6 DEC 2026 - IRNA / Qatar Tribune"),
]

BRIEFS = [
    ("UKRAINE", "Zaporizhzhia plant reconnected 17:46 Sat after 9th IAEA ceasefire; off diesel since 25 Nov. Energoatom."),
    ("PAKISTAN", "Reko Diq mine suspended after siege ended Sat: 8 hostages dead, 7 attackers killed, 1,000+ evacuated. Dawn."),
    ("ENGLISH CHANNEL", "Three crossing deaths in two days, incl. girl, 11, on Fri; 303 reached Britain Fri. Kent Police."),
    ("FRANCE", "Paris to halve Russian tourist visas in 2027 vs 2025, Barrot announced Sat in Narva. AFP."),
    ("GREECE", "Tax portal taken offline Sat after government cyberattack; possible N. Korea link unconfirmed. BBC."),
    ("BRAZIL", "Lula, 81, had skin lesion removed Sat. Reuters."),
    ("BRAZIL", "Bolsonaro discharged Sat after 16 days, to house arrest. Reuters."),
    ("VENEZUELA", "Stones thrown at Machado convoy Sat; no injuries, first such threat since October return. Reuters."),
    ("LEBANON", "Hezbollah vows continued protests; PM says 80+ security personnel injured since Tuesday. Reuters."),
    ("ISRAEL", "Eisenkot government deadline 21:59 GMT tonight; bloc 48/120 seats, needs 61. Al Jazeera."),
    ("DR CONGO", "11 nations told rebels Sat to halt advance on Uvira. WHO."),
    ("DR CONGO", "Ebola data to 2 Dec: 12,550 cases, 6,209 deaths. WHO."),
    ("NVIDIA", "Late 10-Q filing, material control weaknesses disclosed; shares fell 7.81% Fri. SEC / WSJ."),
    ("US MARKETS", "23-hour weekday stock trading starts 21:00 ET tonight on NYSE Arca, Nasdaq and others. WSJ."),
    ("FOOTBALL", "Newcastle v Sunderland derby today 14:00 GMT."),
    ("FOOTBALL", "Tottenham v Arsenal today 16:30 GMT."),
    ("FOOTBALL", "Schalke v Dortmund today 14:30 GMT."),
    ("PAPUA NEW GUINEA", "PM stripped defence minister of portfolio Sunday pending recruitment inquiry. PM statement."),
    ("PHILIPPINES", "Sara Duterte impeachment vote tentatively set 17 Dec after defence rested Fri. Manila Times."),
    ("PLATEAU, NIGERIA", "Sunday papers put toll at 62 killed, 1,000+ houses burnt in 3-4 Dec attacks; police unconfirmed. Punch."),
    ("MI6 CLAIM", "Metreweli said Sat over 600,000 Russian troops killed, 1.6m+ casualties in Ukraine. Reuters / AP."),
    ("TECHNOLOGY", "OpenAI/Anthropic said Sat unreleased models found maths flaws in some internet cryptography. Guardian."),
    ("YEMEN", "Coalition said Sat it struck two missile launchers in Sanaa and Dhamar used against Saudi cities."),
    ("YEMEN", "Houthis said Sat Saudi strikes killed 8, incl. 4 children, in Saada and Hodeidah. Al-Masirah."),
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

    # Masthead
    d.rectangle((0, 0, W, 94), fill=NAVY)
    d.rectangle((0, 94, W, 98), fill=GOLD)
    d.text((18, 10), "THE WORLD IN ONE DAY", font=font(SANSB, 13), fill=GOLD)
    d.text((16, 28), "SUNDAY 6 DECEMBER 2026", font=font(SERIFB, 42),
           fill=(255, 255, 255))
    d.text((18, 76), "Barrow leads Gambia count - drones downed over Riyadh - US condemns water cannon - checked to 05:00 UTC",
           font=font(SANS, 12), fill=(205, 216, 235))
    d.rounded_rectangle((884, 12, 1006, 82), 8, fill=RED)
    d.text((900, 18), "37 STORIES", font=font(SANSB, 17), fill=(255, 255, 255))
    d.text((906, 42), "6 continents", font=font(SANSB, 12), fill=(255, 255, 255))
    d.text((906, 58), "13 illustrated", font=font(SANS, 11), fill=(255, 220, 220))

    # Timeline
    d.text((14, 108), "UTC\nTIMELINE", font=font(SANSB, 9), fill=NAVY)
    x0, x1, ty = 92, 1004, 122
    d.line((x0, ty, x1, ty), fill=NAVY2, width=2)
    step = (x1 - x0) / len(TIMELINE)
    for i, (t, label) in enumerate(TIMELINE):
        cx = x0 + step * i + step / 2
        d.ellipse((cx - 4, ty - 4, cx + 4, ty + 4), fill=RED)
        tf = font(SANSB, 10)
        d.text((cx - d.textlength(t, font=tf) / 2, ty - 18), t, font=tf, fill=INK)
        lf = font(SANS, 7.5)
        lines = wrap(d, label, lf, step - 6)
        for j, line in enumerate(lines[:2]):
            d.text((cx - d.textlength(line, font=lf) / 2, ty + 8 + j * 9),
                   line, font=lf, fill=GREY)

    # Numbers strip
    ny0, ny1 = 150, 198
    d.rounded_rectangle((12, ny0, 1012, ny1), 8, fill=(252, 244, 214),
                        outline=LINE)
    d.text((20, ny0 + 5), "IN NUMBERS", font=font(SANSB, 9), fill=GOLD)
    step = 1000 / len(NUMBERS)
    for i, (num, label) in enumerate(NUMBERS):
        cx = 12 + step * i + step / 2
        nf = font(SANSB, 19)
        d.text((cx - d.textlength(num, font=nf) / 2, ny0 + 17), num,
               font=nf, fill=RED)
        lf = font(SANS, 8)
        d.text((cx - d.textlength(label, font=lf) / 2, ny0 + 40), label,
               font=lf, fill=GREY)

    # Lead cards
    margin, gap = 12, 8
    cw = (W - 2 * margin - 2 * gap) // 3
    for i, args in enumerate(LEADS):
        x = margin + i * (cw + gap)
        card(d, img, (x, 206, x + cw, 446), *args, big=True, number=i + 1)
        d = ImageDraw.Draw(img)

    # Small cards, two rows of five
    sw = (W - 2 * margin - 4 * gap) // 5
    for i, args in enumerate(SMALL):
        row, col = divmod(i, 5)
        x = margin + col * (sw + gap)
        y = 454 + row * 158
        card(d, img, (x, y, x + sw, y + 150), *args, big=False, number=i + 4)
        d = ImageDraw.Draw(img)

    # Bottom: map + briefs
    by0, by1 = 770, 940
    d.rounded_rectangle((12, by0, 352, by1), 8, fill=(232, 240, 232),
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
                  fill=(168, 196, 160), outline=(110, 142, 108))
    # Numbered pins matching cards 1-13 (Gulf cluster nudged apart).
    pins = [(-15, 13, 1), (44, 21, 2), (120, 18, 3), (36, 57, 4),
            (59, 29, 5), (134, -25, 6), (78, 34, 7), (-74, 40, 8),
            (55, 20, 9), (34, 31, 10), (118, 26, 11), (-98, 31, 12),
            (50, 27, 13)]
    for lon, lat, num in pins:
        px, py = proj(lon, lat)
        r = 7
        d.ellipse((px - r, py - r, px + r, py + r), fill=RED,
                  outline=(255, 255, 255), width=1)
        nf = font(SANSB, 8)
        label = str(num)
        d.text((px - d.textlength(label, font=nf) / 2, py - 5), label,
               font=nf, fill=(255, 255, 255))
    d.text((22, by1 - 16), "pins 1-13 match the numbered cards",
           font=font(SANS, 7.5), fill=GREY)

    d.rounded_rectangle((360, by0, 1012, by1), 8, fill=PAPER, outline=LINE)
    d.text((370, by0 + 7), "AND ALSO ON 6 DECEMBER", font=font(SANSB, 10),
           fill=NAVY)
    d.text((952, by0 + 7), "24 more", font=font(SANS, 8), fill=GREY)
    colw = 208
    for i, (place, text) in enumerate(BRIEFS):
        col, row = divmod(i, 8)
        x = 370 + col * (colw + 8)
        y = by0 + 25 + row * 17.6
        d.text((x, y), place, font=font(SANSB, 6.8), fill=RED)
        pw = d.textlength(place + " ", font=font(SANSB, 6.8))
        lines = wrap(d, text, font(SANS, 6.8), colw - pw)
        if lines:
            d.text((x + pw, y), lines[0], font=font(SANS, 6.8), fill=INK)
        if len(lines) > 1:
            rest = " ".join(lines[1:])
            while rest and d.textlength(rest, font=font(SANS, 6.8)) > colw:
                rest = rest.rsplit(" ", 1)[0]
            d.text((x, y + 8), rest, font=font(SANS, 6.8), fill=INK)

    # Date check
    d.rounded_rectangle((12, 948, 1012, 1014), 8, fill=NAVY)
    d.text((22, 956), "DATE CHECK", font=font(SANSB, 12), fill=GOLD)
    d.text((122, 958), "how this page keeps 6 December honest",
           font=font(SANS, 10), fill=(205, 216, 235))
    notes = [
        "INCLUDED: happened or first reported on 6 Dec in some time zone; every card shows its status and the real event day.",
        "CLAIMS are attributed and kept out of the leads (Iran tankers, MI6 toll, Redkino strike). Gambia/Ladakh results pending.",
        "LEFT OUT as earlier days: Tunisia boat deaths 4 Dec, Sydney 40C peak 4 Dec, Mauritania boat 1-2 Dec, Kim Jong Un home 4 Dec.",
    ]
    for i, note in enumerate(notes):
        d.text((22, 976 + i * 13), "- " + note, font=font(SANS, 9),
               fill=(235, 240, 250))

    out = os.path.join(HERE, "entry.png")
    img.save(out, optimize=True)
    print(out, os.path.getsize(out), "bytes")


if __name__ == "__main__":
    main()
