#!/usr/bin/env python3
"""THE WORLD TODAY — one-page broadsheet poster for 29 November 2026.

Renders entry.png (1024x1024, <= 1 MiB) with PIL only. All facts come from
RESEARCH.md (Bahlil, 30 Nov 2026); nothing is invented here. Deterministic:
same code, same bytes.
"""
import os
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")

PAPER = (248, 243, 232)
INK = (18, 18, 18)
GREY = (90, 86, 76)
RED = (158, 28, 28)
BLUE = (28, 52, 104)
GREEN = (24, 96, 54)
GOLD = (176, 132, 30)
RULE = (150, 142, 126)
LIGHT = (238, 231, 216)
WHITE = (255, 255, 255)

SERIF = "/usr/share/fonts/truetype/liberation/LiberationSerif-Bold.ttf"
SERIF_R = "/usr/share/fonts/truetype/liberation/LiberationSerif-Regular.ttf"
SERIF_I = "/usr/share/fonts/truetype/liberation/LiberationSerif-Italic.ttf"
SANS = "/usr/share/fonts/truetype/liberation/LiberationSans-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap; returns list of lines that fit `width`."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= width:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(draw, x, y, text, fnt, width, fill=INK, leading=None):
    lines = wrap(draw, text, fnt, width)
    lh = leading or int(fnt.size * 1.22)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=fill)
        y += lh
    return y, len(lines)


def centre(draw, y, text, fnt, fill=INK, cx=W // 2):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)
    return w


def hrule(draw, x0, x1, y, width=1, fill=RULE):
    draw.line([(x0, y), (x1, y)], fill=fill, width=width)


# ---------------------------------------------------------------- icons
def spain_flag(draw, x, y, w=34, h=22):
    draw.rectangle([x, y, x + w, y + h], fill=(170, 21, 27))
    draw.rectangle([x, y + h // 4, x + w, y + 3 * h // 4], fill=(241, 191, 0))
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=1)


def globe(draw, cx, cy, r=26):
    draw.ellipse([cx - r, cy - r, cx + r, cy + r], outline=BLUE, width=2)
    draw.ellipse([cx - r // 2, cy - r, cx + r // 2, cy + r], outline=BLUE, width=1)
    draw.line([(cx - r, cy), (cx + r, cy)], fill=BLUE, width=1)
    draw.arc([cx - r, cy - r // 2, cx + r, cy + r // 2], 0, 360, fill=BLUE, width=1)
    for (dx, dy, s) in [(-10, -8, 4), (8, -10, 3), (12, 6, 4), (-12, 8, 3), (0, 2, 3)]:
        draw.ellipse([cx + dx - s, cy + dy - s, cx + dx + s, cy + dy + s],
                     fill=GREEN)


def rocket(draw, x, y, s=1.0):
    # simple rocket, pointing up-right
    body = [(x, y + 26), (x + 8, y + 8), (x + 16, y + 26)]
    draw.polygon(body, fill=(210, 210, 210), outline=INK)
    draw.polygon([(x, y + 26), (x - 5, y + 34), (x + 2, y + 28)], fill=RED)
    draw.polygon([(x + 16, y + 26), (x + 21, y + 34), (x + 14, y + 28)], fill=RED)
    draw.ellipse([x + 5, y + 14, x + 11, y + 20], fill=BLUE)
    draw.polygon([(x + 5, y + 30), (x + 8, y + 40), (x + 11, y + 30)],
                 fill=(230, 120, 20))


def checkered_flag(draw, x, y, w=26, h=18):
    draw.line([(x, y - 2), (x, y + h + 4)], fill=INK, width=2)
    sq = 4
    for r in range(3):
        for c in range(5):
            if (r + c) % 2 == 0:
                draw.rectangle([x + 2 + c * sq, y + r * (h // 3),
                                x + 2 + (c + 1) * sq, y + (r + 1) * (h // 3)],
                               fill=INK)


def seismograph(draw, x, y, w=30, h=16):
    pts = [(x, y + h // 2)]
    import random
    rnd = random.Random(29)
    for i in range(1, 9):
        pts.append((x + i * w // 8, y + rnd.randint(1, h - 1)))
    draw.line(pts, fill=RED, width=2)


def med_cross(draw, x, y, s=18):
    draw.rectangle([x, y, x + s, y + s], fill=WHITE, outline=RED, width=1)
    draw.rectangle([x + s // 2 - 2, y + 3, x + s // 2 + 2, y + s - 3], fill=RED)
    draw.rectangle([x + 3, y + s // 2 - 2, x + s - 3, y + s // 2 + 2], fill=RED)


def trophy(draw, x, y, s=20):
    draw.ellipse([x, y, x + s, y + s // 2], fill=GOLD, outline=INK)
    draw.rectangle([x + s // 2 - 2, y + s // 2, x + s // 2 + 2, y + s - 4],
                   fill=GOLD, outline=INK)
    draw.rectangle([x + s // 2 - 6, y + s - 4, x + s // 2 + 6, y + s], fill=GOLD,
                   outline=INK)
    draw.arc([x - 4, y, x + 6, y + 12], 90, 270, fill=GOLD, width=2)
    draw.arc([x + s - 6, y, x + s + 4, y + 12], 270, 90, fill=GOLD, width=2)


# ---------------------------------------------------------------- content
# (title, fact, source) — every fact from RESEARCH.md only.
EUROPE = [
    ("Swiss back looser arms exports",
     "54% back sales to 36 Western states even at war; critics fear for neutrality.",
     "Euronews"),
    ("S&P cuts France outlook to negative",
     "A+ rating kept, downgrade warned; France reported in recession.",
     "France 24"),
    ("Tens of thousands march in Georgia",
     "Tbilisi marks 2 years since the EU path was paused; 5 parties face bans.",
     "AFP"),
    ("Day two of clashes in Albania",
     "At least 30 hurt in Tirana as crowds demand PM Rama quit; 3 arrested.",
     "Euronews"),
    ("Estonia ends last bus link to Russia",
     "Queues build at the Narva border as the final route closes from 1 Dec.",
     "France 24"),
    ("Belgium halts Google AI data centre",
     "Court calls the build illegal as data-centre pushback grows in Europe.",
     "BBC"),
    ("UK welfare dept offline after cyberattack",
     "DWP shuts systems as a precaution; no sign personal data leaked.",
     "Fox News"),
    ("Crete hit by migrant surge",
     "About 2,000 arrive in 24 hours, the year's highest total; 2 die in a wreck.",
     "BBC"),
    ("2,500 men march in Vienna",
     "Second men-led march this year against violence towards women.",
     "Al Jazeera"),
]
MIDDLE_EAST = [
    ("Two tankers hit mines in Hormuz",
     "Iran's Revolutionary Guard reports the strikes as a US blockade continues.",
     "Middle East Eye"),
    ("Iranian rial hits 3m per dollar",
     "Record low in the open market; the central bank says it is ready to intervene.",
     "BBC Persian"),
    ("Eight states urge Palestinian vote",
     "France, UK, Canada and 5 others call for elections in early 2027.",
     "RFI"),
    ("MSF: two staff killed in Gaza",
     "Israeli drone strike hits a Gaza clinic; UN chief Guterres 'shocked and saddened'.",
     "UN News"),
    ("Israel to seek first death penalty",
     "Prosecutors act under a new law; settlers attack Palestinians near Ramallah.",
     "SCMP"),
    ("Saudi rethinks Vision 2030 spending",
     "Minister tells CNBC the kingdom is moving to 'right-sized' spending.",
     "CNBC"),
]
AFRICA = [
    ("Drone strikes kill 14 in Sudan",
     "Two strikes in RSF-held West Kordofan; AFP reports 8 dead in one hit.",
     "Dabanga / AFP"),
    ("Newborn survives Ebola in Congo",
     "Two-week-old Hema lives after being born in an Ebola centre where her mother died.",
     "Africanews"),
    ("Uganda starts first African mRNA Ebola trial",
     "First trial on the continent for the rarer Bundibugyo strain.",
     "Al Jazeera"),
]
ASIA = [
    ("Taiwan's DPP wins big in local polls",
     "DPP nearly doubles its areas; KMT holds Taipei; voters end the nuclear-free policy.",
     "The Guardian"),
    ("China: 'reunification unstoppable'",
     "Beijing responds to the DPP win; Taipei urges talks without preconditions.",
     "Al Jazeera"),
    ("Duterte ICC trial starts Monday",
     "Ex-president, 81, faces crimes-against-humanity charges over the drug war.",
     "BBC"),
    ("Kim may visit China in early Dec",
     "South Korea's president says a trip is possible but unconfirmed.",
     "Yonhap"),
    ("Knife attacker hurts 3 at Korean school",
     "Intruder attacks staff at a high school in Sejong.",
     "The True Story"),
    ("Japan births rise for first time in 11 years",
     "Rise linked to more 2024 weddings; ruling party floats 10m yen for a third child.",
     "Japan Times"),
    ("Boy, 12, rescued from 30m borehole",
     "Trapped for over 3 hours in Indonesia before being freed.",
     "Al Jazeera"),
    ("Big warehouse fire in Hong Kong",
     "Black smoke over Tsing Yi; city safety checks planned after the Tuen Mun blaze.",
     "SCMP"),
    ("Ramayana rules India's box office",
     "'Ramayana Part One' passes Rs 963 crore in India after 3 weeks.",
     "NewsDataHub"),
]
AMERICAS = [
    ("US bank seized in Indiana",
     "United Fidelity, about $5.9bn in assets, is the biggest US bank failure since 2024.",
     "CNN"),
    ("Stocks rally, oil far off its peak",
     "Shanghai +3.73%, S&P 500 +1.6%; Brent $90.84, down 21.2% in a month.",
     "One Turn"),
    ("Bus crash kills 9 in Honduras",
     "Bus collides then plunges into a ravine near Siguatepeque; 28 hurt.",
     "Reuters"),
    ("Palmeiras win 4th Libertadores",
     "Brazilian side beat Estudiantes 1-0 in the final.",
     "FIFA"),
]
OCEANIA = [
    ("Coalition wins Victoria election",
     "Carroll concedes after 12 years; Wilson is the first woman elected premier.",
     "The Guardian"),
    ("Bondi Beach hero wins top honour",
     "Ahmed al Ahmed, who disarmed a gunman, receives Australia's highest bravery award.",
     "BBC"),
    ("England take T20 series 3-1",
     "Seven-run win in Sydney; Mitch Marsh hits a 49-ball century in defeat.",
     "BBC Sport"),
]
SPORT = [
    ("Italy win 4th straight Davis Cup",
     "Musetti and Vavassori beat Alcaraz and Granollers 6-2, 7-5 in the Bologna decider.",
     "Reuters"),
    ("France win first Rugby Nations title",
     "Les Bleus edge South Africa 40-34 after full time at Twickenham.",
     "France 24"),
]

COLUMNS = [
    ("EUROPE", EUROPE),
    ("MIDDLE EAST", MIDDLE_EAST),
    ("AFRICA", AFRICA),
    ("ASIA", ASIA),
    ("AMERICAS", AMERICAS),
    ("OCEANIA", OCEANIA),
    ("SPORT & CULTURE", SPORT),
]
# column assignment: (sections) per column
GRID = [
    [("EUROPE", EUROPE)],
    [("MIDDLE EAST", MIDDLE_EAST), ("AFRICA", AFRICA)],
    [("ASIA", ASIA)],
    [("AMERICAS", AMERICAS), ("OCEANIA", OCEANIA), ("SPORT & CULTURE", SPORT)],
]

SECONDARY = [
    ("PAKISTAN \u2192 SAUDI", RED,
     "Pakistan sends troops to Saudi Arabia",
     "First clear use of the Saudi\u2013Pakistan\u2013T\u00fcrkiye defence pact signed in August, "
     "as Houthis claim strikes on Jeddah; Riyadh says it shot down 3 cruise missiles and a drone.",
     "Seven Lights"),
    ("GAZA", BLUE,
     "Israel approves international force for Gaza",
     "Cabinet backs a first 4,000-strong stabilisation force to disarm Hamas under a US "
     "two-star general; a \u201cturning point\u201d for Trump\u2019s 20-point peace plan.",
     "France 24 / Le Monde"),
    ("UKRAINE", GREEN,
     "Russia claims 1,246 Ukrainian drones downed",
     "One of the war\u2019s biggest claimed drone nights; strikes across Ukraine kill at least 10. "
     "A 14-year-old girl is pulled alive from rubble in Zaporizhzhia.",
     "CBS / Euronews"),
]

ALSO_TODAY = [
    ("MYANMAR \u2022 26\u201328 NOV", RED, None,
     "Airstrikes kill 60\u201370+",
     "Three days of strikes hit a wedding in Mobye \u2014 21 dead, incl. 5 children \u2014 and a school "
     "in Magway. Reuters could not verify the toll.",
     "Reuters / AP"),
    ("SPACE", BLUE, "rocket",
     "Shenzhou-23 heads home",
     "China\u2019s capsule leaves Tiangong with Zeeshan Ali, the first Pakistani in orbit and "
     "the first foreign visitor to the station, after about 5 days.",
     "Reuters / Xinhua"),
    ("SPORT", GREEN, "flag",
     "Antonelli wins in Qatar",
     "The 20-year-old champion takes a 10th win of the season, 31.4s clear of Russell, "
     "after debris wrecks his team-mate\u2019s car.",
     "Reuters"),
    ("HEALTH", RED, "cross",
     "Measles deaths at record low",
     "WHO: about 72,000 deaths in 2025, down 91% from 2000. But the US, Mexico and Bolivia lost "
     "measles-elimination status in November.",
     "Reuters / WHO"),
    ("UNITED STATES \u2022 SAT 28 NOV", BLUE, "quake",
     "LA shaken by M5.0 quake",
     "Saturday\u2019s tremor off Manhattan Beach, the biggest since 2014, brings 100+ "
     "aftershocks; 15.84m people felt it. No serious injuries.",
     "CNN"),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    M = 16                      # outer margin
    X0, X1 = M, W - M
    CW = X1 - X0                # 992

    # ---- outer frame
    d.rectangle([6, 6, W - 7, H - 7], outline=INK, width=2)
    d.rectangle([10, 10, W - 11, H - 11], outline=RULE, width=1)

    # ---- masthead
    y = 18
    globe(d, 62, 52, 24)
    name_f = font(SERIF, 56)
    centre(d, y, "THE WORLD TODAY", name_f)
    y += 60
    sub_f = font(SANS_B, 12)
    centre(d, y, "THE DAY\u2019S NEWS  \u2022  IN ONE PAGE  \u2022  FROM EVERY CORNER OF THE EARTH",
           sub_f, fill=GREY)
    y += 18
    hrule(d, X0, X1, y, width=2, fill=INK)
    y += 5
    # date strip
    d.rectangle([X0, y, X1, y + 26], fill=INK)
    strip_f = font(SANS_B, 15)
    centre(d, y + 5, "SUNDAY  29  NOVEMBER  2026", strip_f, fill=WHITE)
    d.text((X0 + 8, y + 7), "No. 334", font=font(SANS_B, 11), fill=WHITE)
    rt = "45 STORIES \u2022 12 REGIONS"
    d.text((X1 - 8 - d.textlength(rt, font=font(SANS_B, 11)), y + 7), rt,
           font=font(SANS_B, 11), fill=WHITE)
    y += 26 + 6

    # ---- main headline: Spain
    kick_f = font(SANS_B, 13)
    d.text((X0, y), "SPAIN DECIDES  \u2022  EUROPE", font=kick_f, fill=RED)
    spain_flag(d, X1 - 36, y - 1)
    y += 20
    head_f = font(SERIF, 56)
    centre(d, y, "SPAIN SWINGS RIGHT", head_f)
    y += 62
    deck_f = font(SERIF_R, 17)
    deck = ("PP and Vox win 185 of 350 seats as S\u00e1nchez concedes after eight years in power.")
    y, _ = draw_wrapped(d, X0, y, deck, deck_f, CW, fill=INK, leading=20)
    y += 4
    # seat bar: PP 133 / PSOE 115 / Vox 52 of 350; majority 176
    bar_x, bar_w, bar_h = X0 + 90, CW - 180 - 110, 20
    seats = [("PP  133", 133, (38, 74, 158)), ("PSOE  115", 115, (198, 44, 44)),
             ("VOX  52", 52, (34, 128, 74)), ("OTHERS  50", 50, (170, 164, 148))]
    bx = bar_x
    for label, n, col in seats:
        wseg = bar_w * n / 350
        d.rectangle([bx, y, bx + wseg, y + bar_h], fill=col, outline=INK)
        lab_f = font(SANS_B, 11)
        tw = d.textlength(label, font=lab_f)
        d.text((bx + (wseg - tw) / 2, y + 4), label, font=lab_f, fill=WHITE)
        bx += wseg
    # majority marker at 176/350
    mx = bar_x + bar_w * 176 / 350
    d.line([(mx, y - 3), (mx, y + bar_h + 3)], fill=INK, width=2)
    d.text((bar_x + bar_w + 8, y + 4), "Majority: 176",
           font=font(SANS_B, 11), fill=INK)
    d.text((bar_x, y + bar_h + 4),
           "Turnout tops 79% \u2014 highest in nearly 50 years  \u2022  Feij\u00f3o set to be the next PM  \u2022  Vox enters national government for the first time since Franco",
           font=font(SERIF_I, 12), fill=GREY)
    y += bar_h + 18
    hrule(d, X0, X1, y, width=2, fill=INK)
    y += 6

    # ---- secondary row: 3 boxes
    sec_y = y
    col_w = (CW - 2 * 12) // 3
    sec_h = 116
    for i, (tag, col, title, fact, src) in enumerate(SECONDARY):
        x = X0 + i * (col_w + 12)
        d.rectangle([x, sec_y, x + col_w, sec_y + sec_h], outline=RULE, width=1)
        d.rectangle([x, sec_y, x + col_w, sec_y + 18], fill=col)
        d.text((x + 7, sec_y + 3), tag, font=font(SANS_B, 10), fill=WHITE)
        ty = sec_y + 24
        ty, _ = draw_wrapped(d, x + 7, ty, title, font(SANS_B, 15), col_w - 14,
                             leading=17)
        ty += 2
        ty, _ = draw_wrapped(d, x + 7, ty, fact, font(SANS, 11), col_w - 14,
                             leading=13)
        d.text((x + 7, sec_y + sec_h - 13), "Source: " + src,
               font=font(SANS, 9), fill=GREY)
    y = sec_y + sec_h + 6
    hrule(d, X0, X1, y, width=1)
    y += 6

    # ---- also today: 5 mini cards
    at_y = y
    at_w = (CW - 4 * 8) // 5
    at_h = 118
    at_f_title = font(SANS_B, 13)
    at_f_fact = font(SANS, 10)
    for i, (tag, col, icon, title, fact, src) in enumerate(ALSO_TODAY):
        x = X0 + i * (at_w + 8)
        d.rectangle([x, at_y, x + at_w, at_y + at_h], outline=RULE, width=1)
        d.rectangle([x, at_y, x + at_w, at_y + 15], fill=col)
        d.text((x + 5, at_y + 2), tag, font=font(SANS_B, 8), fill=WHITE)
        # small icon tucked into the header band, right side
        if icon == "rocket":
            rocket(d, x + at_w - 22, at_y + 1)
        elif icon == "flag":
            checkered_flag(d, x + at_w - 26, at_y + 3, w=20, h=12)
        elif icon == "cross":
            med_cross(d, x + at_w - 20, at_y + 1, s=13)
        elif icon == "quake":
            seismograph(d, x + at_w - 32, at_y + 4, w=26, h=9)
        ty = at_y + 20
        tw = at_w - 42 if icon else at_w - 12
        ty, _ = draw_wrapped(d, x + 5, ty, title, at_f_title, tw, leading=14)
        ty += 1
        ty, nlines = draw_wrapped(d, x + 5, ty, fact, at_f_fact, at_w - 12, leading=11)
        assert nlines <= 4, f"also-today fact too long: {title}"
        d.text((x + 5, at_y + at_h - 12), src, font=font(SANS, 8), fill=GREY)
    y = at_y + at_h + 6
    hrule(d, X0, X1, y, width=2, fill=INK)
    y += 6
    grid_top = y

    # ---- region grid: 4 columns
    grid_bottom = H - 39
    col_w = (CW - 3 * 14) // 4
    t_f = font(SANS_B, 11)
    f_f = font(SANS, 10)
    s_f = font(SANS, 8)
    for ci, sections in enumerate(GRID):
        x = X0 + ci * (col_w + 14)
        cy = grid_top
        for si, (sec_name, items) in enumerate(sections):
            if si > 0:
                cy += 3
            d.rectangle([x, cy, x + col_w, cy + 14], fill=INK)
            d.text((x + 5, cy + 2), sec_name, font=font(SANS_B, 10), fill=WHITE)
            cy += 14 + 3
            for title, fact, src in items:
                # title (1 line, shrink if needed)
                tf = t_f
                while d.textlength(title, font=tf) > col_w - 2 and tf.size > 10:
                    tf = font(SANS_B, tf.size - 1)
                d.text((x, cy), title, font=tf, fill=INK)
                cy += 12
                cy, nlines = draw_wrapped(d, x, cy, fact, f_f, col_w - 2, leading=11)
                assert nlines <= 2, f"fact too long ({nlines} lines): {title}"
                d.text((x, cy), "— " + src, font=s_f, fill=GREY)
                cy += 9
                cy += 1
            # thin divider between sections
            if si < len(sections) - 1:
                hrule(d, x, x + col_w, cy - 2, width=1)
        assert cy <= grid_bottom, f"column {ci} overflows: {cy} > {grid_bottom}"

    # ---- footer
    fy = H - 33
    hrule(d, X0, X1, fy - 4, width=1)
    foot = ("Sources: CNN \u2022 Reuters \u2022 BBC \u2022 The Guardian \u2022 France 24 \u2022 Al Jazeera \u2022 "
            "Euronews \u2022 AP \u2022 AFP \u2022 Xinhua \u2022 WHO \u2022 FIFA \u2014 All stories happened or were "
            "first reported on Sunday 29 November 2026 unless dated otherwise. Drawn in code; no photographs.")
    draw_wrapped(d, X0, fy, foot, font(SANS, 8), CW, fill=GREY, leading=10)

    img.save(OUT, "PNG")
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    main()
