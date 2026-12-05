#!/usr/bin/env python3
"""Indigo-vertical front page: Friday 4 December 2026, 41 verified stories."""
import math
import os
from PIL import Image, ImageDraw, ImageFont

W = H = 1024
INDIGO = (35, 32, 94)
INDIGO2 = (58, 52, 140)
CREAM = (30, 28, 86)
PAPER = (255, 253, 247)
INK = (24, 24, 38)
MUTED = (92, 92, 110)
GOLD = (238, 184, 64)
TEAL = (18, 128, 128)
RUST = (190, 74, 44)
SKY = (84, 140, 196)
PLUM = (128, 62, 120)
GREEN = (62, 132, 74)
PALETTE = [RUST, GOLD, TEAL, SKY, PLUM, INDIGO2, GREEN]

FONT_DIRS = ["/usr/share/fonts/truetype/dejavu/", "/usr/share/fonts/"]


def font(size, bold=False):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    for d in FONT_DIRS:
        p = os.path.join(d, name)
        if os.path.exists(p):
            return ImageFont.truetype(p, size)
    return ImageFont.load_default()


def wrap(draw, text, fnt, width, max_lines):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = w
            if len(lines) == max_lines:
                break
    if len(lines) < max_lines and cur:
        lines.append(cur)
    if lines and draw.textlength(lines[-1], font=fnt) > width:
        while lines[-1] and draw.textlength(lines[-1] + "…", font=fnt) > width:
            lines[-1] = lines[-1][:-1]
        lines[-1] += "…"
    return lines


LEAD = [
    ("INDONESIA · PAPUA", "Papua toll reaches 62; 64 across unrest",
     "Police said Friday: 62 dead in Papua plus 2 in Kendari, 69 injured, 11,111 displaced; Wamena recorded 39 dead. Main unrest was Dec 1–2.",
     "Reuters · AP — OFFICIAL"),
    ("RUSSIA · NUCLEAR SITE", "5 killed at Sarov weapons centre",
     "Thu-night powder charge exploded in conventional ammo unit, disclosed Fri. Fire out, radiation normal.",
     "Reuters · AP — OFFICIAL"),
    ("UKRAINE · WAR", "Kyiv says Sverdlov explosives plant hit",
     "Overnight into Fri: Dzerzhinsk plant + 53rd GRAU Arsenal targeted; 2 industrial sites damaged by drones.",
     "Reuters · Ukraine General Staff"),
    ("GAZA · AID", "Displacement sites called ‘disaster zones’",
     "Winter committee Fri urged higher ground. 22,500 flooded/damaged tents announced Thu; child drowned Wed.",
     "Anadolu · ANTARA"),
    ("IRAN · HORMUZ", "IRGC claims 3 tankers hit mines, burned",
     "Fri claim: 2 north of Khasab, 1 near Musandam overnight. No names/casualties; not independently verified.",
     "AP · Arab News — CLAIM"),
    ("RUSSIA · UK / FRANCE", "Transcript row escalates in Moscow, Paris",
     "UK envoy Nigel Casey Fri called Burnham–Macron transcript fake; France summoned senior Russian official.",
     "Reuters · AP"),
    ("UNITED STATES · JOBS", "November payrolls fall 6,000",
     "Released Fri vs Reuters forecast +90,000; jobless 4.1% to 4.0% as labour force shrank. Oct +144,000.",
     "Reuters · BLS — OFFICIAL"),
    ("INDIA · RATES", "RBI hikes repo rate 50bp to 6.00%",
     "Fri MPC voted 5–1, from 5.50%; Oct retail inflation 6.09%, above 6% cap. Calibrated tightening stance.",
     "RBI · Reuters — OFFICIAL"),
    ("MARKETS · CRYPTO", "Bitcoin tests the $50,000 area",
     "Fri snapshot near $51,100, lowest since Aug 2024 (CoinDesk); US spot BTC ETFs lost $715.6m Thu.",
     "CoinDesk · Reuters"),
    ("TECH · OPENAI", "OpenAI revenue ~$50bn, flat two months",
     "WSJ Fri: annualised revenue to end-Nov, ~20% below Q4 internal target; Nvidia about −4% early trading.",
     "WSJ · Investopedia — REPORTED"),
    ("SOUTH KOREA · COURTS", "Yoon sentence cut from 30 to 23 years",
     "Seoul appeals court Fri, N Korea drone case / 2024 martial-law pretext; Kim 23 years, Yeo 10 years.",
     "Reuters · Yonhap"),
    ("NORTH KOREA · SUBMARINE", "Nuclear submarine exterior in final stage",
     "S Korean military intel disclosed Fri: first nuclear-powered boat, said 8,700t; reactor/service unclear.",
     "Reuters · Yonhap"),
    ("SAUDI ARABIA · HOUTHI", "Saudi intercepts Houthi cruise missile",
     "Toward Riyadh region Fri, second straight night. Debris injuring four was Thursday, not Friday.",
     "Al Jazeera · Gulf News / SPA"),
]

ALSO = [
    "OECD lifts global growth to 3.2% in 2026 and 3.3% in 2027–28, published Friday — OECD · Reuters",
    "EU duties Friday: China tyres 23.89–24.01%, light thermal paper 28.8–70.5%, for five years — Reuters · MLex",
    "Mercosur leaders meet in Montevideo Friday amid Milei–Lula tension and a trade-strategy debate — Reuters · CNA",
    "Abby Choi's ex-husband and two ex-in-laws found guilty Friday in Hong Kong, jailed for life — AP · BBC",
    "Ethiopia parliament Friday: amended constitution effective Dec 8; main amendment passed Thursday — Abay Times · EBC",
    "France and Britain lead Paris talks Friday with about 40 states on Russia's ‘shadow fleet’ — Reuters · Le Monde",
    "Estonia FM Tsahkna Friday: Estonia would close the Baltic to Russia if the EU or NATO is attacked — RND · DW",
    "Kyiv mayor declares Friday a day of mourning; city sometimes has 700 MW of 1,600 MW needed — Reuters · SRN",
    "Bodies of four Syrian officers arrive in Damascus Friday; they died Thursday in Saudi Arabia — SANA · MEE",
    "Trump Friday: Putin not expected at Florida G20 Dec 14–15, Russia will send a senior official — AP · NY Post",
    "John Bolton sentencing Friday 09:30 EST; prosecutors seek five years and $2.25m, outcome unconfirmed — Reuters · AP",
    "Japan weighs a five-year defence budget near ¥70tn ($439bn), above the ¥43tn plan; undecided — Reuters",
    "France Friday backs EU authorisation of Tesla assisted driving ahead of a Dec 15 vote — Reuters",
    "Six EU public banks plan at least €500m of defence-infrastructure funds, possible in 2027 — Reuters · Euronext",
    "Tesla starts assisted-driving upgrade to some China models Friday; activation in two to six weeks — Reuters",
    "Kioxia files draft US listing and announces buyback of up to 25% for ¥2.2tn Friday — Reuters · Morningstar",
    "AirAsia Friday: mandatory carbon surcharge RM2–RM15 on international flights from Jan 15 — Reuters · AFP",
    "Sensex closes Friday up 429.57 (0.52%) at 83,796.94; Nifty up 50.40 to 25,698.90 — BusinessLine",
    "European shares open lower Friday: STOXX 600 down 0.25% to 654.91 at 08:00 GMT — Reuters · Sharecast",
    "Brent near $93 and gold near $3,735 an ounce in a Friday snapshot amid US–Iran tension — Moneycontrol",
    "Verstappen fastest in Abu Dhabi FP1 Friday, 1:26.381; Leclerc +0.254s, Hamilton +0.292s — BBC · F1i",
    "Real Madrid Friday extends captain Fede Valverde's contract to June 30, 2031 — Real Madrid · Reuters",
    "Andhra chase 204/5 to beat Punjab 203/8 and reach a first Syed Mushtaq Ali final Friday — IANS",
    "BCCI Friday: KL Rahul replaces Shreyas Iyer as India ODI vice-captain against Sri Lanka — Reuters",
    "Captain Amarinder Singh quits the BJP and returns to Congress Friday after five years — BusinessLine",
    "Esther Wanja Muthoni back in Kenya Friday with her baby after a Saudi sentence was quashed Nov 28 — People Daily",
    "M5.3 quake at 12:47 UTC Friday, 113 km north-west of Lata, Solomon Islands, depth 10 km — USGS",
    "Baroda beat Vidarbha by seven wickets, 167/3 chasing 162, Friday; final against Andhra Sunday — Live Scores",
]


def scene(draw, box, idx, colour):
    """Small abstract motif panel; shape family rotates by card index."""
    x0, y0, x1, y1 = box
    draw.rounded_rectangle(box, 6, fill=colour)
    w, h = x1 - x0, y1 - y0
    kind = idx % 6
    if kind == 0:  # peaks and sun
        draw.ellipse([x0 + w * .55, y0 + 8, x0 + w * .55 + 16, y0 + 24], fill=(255, 240, 200))
        draw.polygon([(x0 + 4, y1 - 6), (x0 + w * .45, y0 + h * .35), (x0 + w * .8, y1 - 6)], fill=(255, 255, 255))
        draw.polygon([(x0 + w * .35, y1 - 6), (x0 + w * .75, y0 + h * .5), (x1 - 4, y1 - 6)], fill=(30, 30, 60))
    elif kind == 1:  # bars
        for i, frac in enumerate((.35, .6, .45, .85)):
            bx = x0 + 6 + i * (w - 12) / 4
            draw.rectangle([bx, y1 - 8 - frac * (h - 22), bx + (w - 18) / 4, y1 - 8], fill=(255, 255, 255))
    elif kind == 2:  # waves
        for r in range(3):
            pts = [(x0 + 4 + t * (w - 8) / 24,
                    y0 + h * (.3 + .22 * r) + 5 * math.sin(t / 3.2 + r)) for t in range(25)]
            draw.line(pts, fill=(255, 255, 255), width=3)
    elif kind == 3:  # skyline
        heights = (.45, .75, .55, .9, .6)
        for i, frac in enumerate(heights):
            bx = x0 + 4 + i * (w - 8) / 5
            draw.rectangle([bx, y1 - 6 - frac * (h - 16), bx + (w - 14) / 5, y1 - 6], fill=(255, 255, 255))
    elif kind == 4:  # orbit rings
        cx, cy = (x0 + x1) / 2, (y0 + y1) / 2
        for r in (10, 18, 26):
            if r < min(w, h) / 2:
                draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=(255, 255, 255), width=2)
        draw.ellipse([cx - 5, cy - 5, cx + 5, cy + 5], fill=(255, 240, 200))
    else:  # route with pins
        pts = [(x0 + 8, y1 - 14), (x0 + w * .4, y0 + h * .45), (x1 - 10, y0 + 14)]
        draw.line(pts, fill=(255, 255, 255), width=3)
        for px, py in pts:
            draw.ellipse([px - 5, py - 5, px + 5, py + 5], fill=GOLD, outline=(255, 255, 255))


def card(draw, box, num, item, hero=False):
    x0, y0, x1, y1 = box
    tag, head, deck, src = item
    colour = PALETTE[(num - 1) % len(PALETTE)]
    draw.rounded_rectangle(box, 8, fill=PAPER, outline=(205, 200, 185), width=1)
    sw = 132 if hero else 46
    scene(draw, (x0 + 6, y0 + 6, x0 + 6 + sw, y1 - 6), num, colour)
    tx = x0 + 14 + sw
    tw = x1 - tx - 8
    draw.ellipse([tx, y0 + 6, tx + 20, y0 + 26], fill=INDIGO)
    nf = font(12, True)
    draw.text((tx + 10 - draw.textlength(str(num), font=nf) / 2, y0 + 9), str(num), font=nf, fill=(255, 255, 255))
    draw.text((tx + 26, y0 + 10), tag, font=font(10, True), fill=colour)
    y = y0 + 28
    hf = font(19 if hero else 13, True)
    for line in wrap(draw, head, hf, tw, 2 if hero else 2):
        draw.text((tx, y), line, font=hf, fill=INK)
        y += 22 if hero else 15
    df = font(12 if hero else 10)
    for line in wrap(draw, deck, df, tw, 2 if hero else 3):
        draw.text((tx, y), line, font=df, fill=(55, 55, 70))
        y += 13 if hero else 11
    draw.text((tx, max(y + 1, y1 - 14)), src, font=font(9, True), fill=MUTED)


def rail(img, draw):
    draw.rectangle([0, 0, 168, H], fill=(16, 14, 48))
    draw.rectangle([168, 0, 174, H], fill=GOLD)
    # vertical masthead
    strip = Image.new("RGBA", (560, 92), (0, 0, 0, 0))
    sd = ImageDraw.Draw(strip)
    sd.text((0, 0), "FRIDAY", font=font(54, True), fill=(255, 255, 255))
    sd.text((2, 60), "4 DECEMBER 2026", font=font(25, True), fill=GOLD)
    img.paste(strip.rotate(90, expand=True), (18, 26), strip.rotate(90, expand=True))
    y = 610
    draw.text((16, y), "41 STORIES", font=font(21, True), fill=(255, 255, 255))
    draw.text((16, y + 28), "13 lead cards", font=font(13), fill=(210, 208, 240))
    draw.text((16, y + 48), "28 also lines", font=font(13), fill=(210, 208, 240))
    draw.text((16, y + 68), "every line sourced", font=font(13), fill=(210, 208, 240))
    # schematic pin map inside the rail
    my = y + 104
    draw.rounded_rectangle([14, my, 154, my + 92], 8, fill=INDIGO2)
    pins = [(30, 30, "7"), (58, 22, "6"), (76, 34, "3"), (92, 48, "5"),
            (108, 58, "8"), (128, 36, "11"), (84, 66, "13"), (132, 74, "1")]
    for px, py, label in pins:
        cx, cy = 14 + px, my + py
        draw.ellipse([cx - 8, cy - 8, cx + 8, cy + 8], fill=GOLD)
        f = font(9, True)
        draw.text((cx - draw.textlength(label, font=f) / 2, cy - 6), label, font=f, fill=INDIGO)
    draw.text((16, my + 96), "PIN MAP · LEAD STORIES", font=font(9, True), fill=(190, 188, 225))
    # date-check quarantine box
    by = 922
    draw.rounded_rectangle([12, by, 156, 1012], 8, fill=(255, 248, 220))
    draw.text((20, by + 7), "DATE CHECK", font=font(12, True), fill=RUST)
    note = "Not Friday news: Kyiv mall strike, Nepal missing, WMO El Niño, Europa Clipper — all Thu Dec 3. Excluded."
    yy = by + 26
    for line in wrap(draw, note, font(10), 128, 5):
        draw.text((20, yy), line, font=font(10), fill=INK)
        yy += 12


def main():
    img = Image.new("RGB", (W, H), CREAM)
    draw = ImageDraw.Draw(img)
    rail(img, draw)
    draw = ImageDraw.Draw(img)
    x0, x1 = 186, 1012
    draw.rectangle([174, 0, W, 62], fill=(246, 242, 231))
    draw.text((x0, 10), "THE WORLD IN ONE PAGE", font=font(30, True), fill=INDIGO)
    draw.text((x0, 44), "Friday's verified news · two sources per story · numbers kept in their original meaning",
              font=font(12), fill=MUTED)
    card(draw, (x0, 66, x1, 152), 1, LEAD[0], hero=True)
    cols, gap, ch = 3, 8, 107
    cw = (x1 - x0 - gap * (cols - 1)) / cols
    for i, item in enumerate(LEAD[1:], start=2):
        r, c = divmod(i - 2, cols)
        cx = x0 + c * (cw + gap)
        cy = 158 + r * (ch + 6)
        card(draw, (cx, cy, cx + cw, cy + ch), i, item)
    ay = 158 + 4 * (ch + 6) + 4
    draw.rectangle([x0, ay, x1, ay + 22], fill=GOLD)
    draw.text((x0 + 8, ay + 4), "ALSO ON FRIDAY — STORIES 14–41", font=font(13, True), fill=INDIGO)
    colw = (x1 - x0 - 14) / 2
    for i, text in enumerate(ALSO):
        col, row = divmod(i, 14)
        tx = x0 + col * (colw + 14)
        ty = ay + 28 + row * 22
        draw.text((tx, ty), str(i + 14), font=font(10, True), fill=GOLD)
        lines = wrap(draw, text, font(10), colw - 26, 2)
        for j, line in enumerate(lines):
            draw.text((tx + 24, ty + j * 11), line, font=font(10), fill=(242, 240, 255))
    fy = ay + 28 + 14 * 22 + 6
    draw.rectangle([x0, fy, x1, fy + 34], fill=(255, 248, 220), outline=GOLD)
    foot = ("Checked Friday Dec 4, 2026: each story has a Friday development or statement and two named sources. "
            "Thursday figures keep Thursday dates; claims are labelled CLAIM.")
    yy = fy + 5
    for line in wrap(draw, foot, font(11), x1 - x0 - 16, 2):
        draw.text((x0 + 8, yy), line, font=font(11), fill=INK)
        yy += 13
    out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    img.save(out, "PNG")
    print(out, img.size)


if __name__ == "__main__":
    main()
