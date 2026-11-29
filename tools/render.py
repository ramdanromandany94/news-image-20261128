# tools/render.py — draws entry.png for news-image-20261128.
# Written from scratch for this entry (PIL + DejaVu). No network, no copied art.
# Broadsheet: masthead, 3 hero stories, schematic world map, 41 dated stories
# in 10 regions across 4 columns, UTC timeline, editor's date check.
from PIL import Image, ImageDraw, ImageFont
import os

W, H = 1024, 1024
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "entry.png")
FD = "/usr/share/fonts/truetype/dejavu"
F = lambda n, s: ImageFont.truetype(os.path.join(FD, n), s)

INK = (12, 12, 12)
PAPER = (255, 255, 255)
ACCENT = (178, 0, 0)          # one red accent only
GREY = (90, 90, 90)
LGREY = (232, 232, 232)
REGION_COLORS = {
    "SOUTH ASIA": (150, 0, 0), "SOUTHEAST ASIA": (0, 96, 0),
    "EAST ASIA": (0, 60, 140), "MIDDLE EAST": (120, 60, 0),
    "EUROPE": (70, 0, 120), "AFRICA": (140, 90, 0),
    "NORTH AMERICA": (0, 90, 110), "LATIN AMERICA": (0, 110, 60),
    "OCEANIA": (0, 70, 90), "SPORT & TECH": (60, 60, 60),
}

# (region, headline, detail, certainty, icon)
STORIES = [
 ("SOUTH ASIA", "School blast in Kunar kills 10, hurts 110",
  "Depot blast beside a school in Asadabad.", "confirmed", "school"),
 ("SOUTH ASIA", "Pakistan and Turkey back Saudi Arabia",
  "Pledge support under a defence pact.", "reported", None),
 ("SOUTHEAST ASIA", "Myanmar jet hits wedding: 21 dead",
  "Wedding in Moe Bye hit; five children dead.", "confirmed", "rings"),
 ("SOUTHEAST ASIA", "Second Myanmar strike hits Rakhine",
  "Evening strike on Mrauk-U homes; ~9 dead.", "reported", None),
 ("EAST ASIA", "Taiwan votes: KMT holds Taipei",
  "Chiang Wan-an re-elected with 53.7%.", "confirmed", "ballot"),
 ("EAST ASIA", "Taiwan also votes on nuclear power",
  "Referendum on dropping nuclear-free policy.", "reported", None),
 ("EAST ASIA", "China jails ex-Guangxi chief for life",
  "Death with reprieve over $88m in bribes.", "reported", None),
 ("MIDDLE EAST", "Israeli strike kills two MSF staff in Gaza",
  "Clinic site was known; Gaza staff toll is 17.", "reported", None),
 ("MIDDLE EAST", "Houthi missile over Riyadh intercepted",
  "Saudi defences stop a missile at the capital.", "reported", "missile"),
 ("MIDDLE EAST", "Lebanon seeks to keep UN peacekeepers",
  "France drafts a plan to extend UNIFIL.", "reported", None),
 ("MIDDLE EAST", "Eight nations urge Palestinian elections",
  "Call for a vote by early 2027.", "reported", None),
 ("MIDDLE EAST", "Netanyahu offers unity government",
  "Plan would put rival Eisenkot in as PM first.", "reported", None),
 ("EUROPE", "Russia claims 1,246 drones downed",
  "Record claim; 400+ at Moscow. [claimed]", "claimed", "drone"),
 ("EUROPE", "Ukraine: 10 killed, Kyiv power hit",
  "Strikes kill 10, wound 55; Kyiv hit.", "confirmed", None),
 ("EUROPE", "Clashes in Tirana as crowds demand PM quits",
  "Thousands protest; police clash.", "confirmed", None),
 ("EUROPE", "Germany passes record €556bn budget",
  "Bundestag approves 2027 budget, 317-260.", "confirmed", None),
 ("EUROPE", "Spain heads to snap election on Sunday",
  "Final polls put the conservative PP ahead.", "reported", None),
 ("EUROPE", "UK's biggest-spending department hacked",
  "Cyberattack confirmed; scope not yet given.", "reported", None),
 ("AFRICA", "Kenya cult leader guilty over 123 deaths",
  "Guilty of manslaughter of 123 followers.", "confirmed", "gavel"),
 ("AFRICA", "UN warns famine risk grows in Sudan",
  "Aid down by two-thirds; 49m face hunger.", "reported", None),
 ("AFRICA", "Uganda starts first Ebola mRNA trial",
  "Africa's first mRNA Ebola vaccine trial.", "reported", "vaccine"),
 ("AFRICA", "WHO keeps Ebola emergency for Congo",
  "Emergency stays in force for the DR Congo.", "reported", None),
 ("AFRICA", "Mashaba returns as Johannesburg mayor",
  "Wins the post back in a council vote.", "reported", None),
 ("AFRICA", "Eight migrants dead off Canary Islands",
  "Bodies found on a boat; about 100 rescued.", "confirmed", None),
 ("NORTH AMERICA", "Black Friday online sales hit $13.1bn",
  "Adobe: US online spend up 11.1%.", "confirmed", "cart"),
 ("NORTH AMERICA", "Canada upholds Quebec symbols ban",
  "Court backs the ban on symbols at work.", "confirmed", None),
 ("NORTH AMERICA", "US bank seized in biggest failure since 2024",
  "Regulators take over United Fidelity Bank.", "confirmed", None),
 ("NORTH AMERICA", "Hackers got into Air Force cloud system",
  "Pentagon: critical parts were not affected.", "reported", None),
 ("NORTH AMERICA", "Magnitude 5 quake shakes Los Angeles",
  "Shaking felt across the LA area; aftershocks.", "reported", None),
 ("NORTH AMERICA", "NY Senate leader Stewart-Cousins dies",
  "Led New York's Senate; she was 76.", "confirmed", None),
 ("NORTH AMERICA", "Mexico slams DEA tip line as meddling",
  "Calls the tip line foreign interference.", "reported", None),
 ("LATIN AMERICA", "Argentina loses Falklands drilling bid",
  "Bid to halt UK-held oil drilling rejected.", "confirmed", None),
 ("LATIN AMERICA", "Peru helicopter crash kills eight",
  "Helicopter down amid El Nino floods.", "confirmed", None),
 ("LATIN AMERICA", "UN expert Albanese barred in Costa Rica",
  "Denied entry, stuck at airport for two days.", "reported", None),
 ("OCEANIA", "Victoria: Liberals end 12 years of Labor",
  "First elected woman premier of the state.", "confirmed", None),
 ("OCEANIA", "New Zealand beat England 26-8",
  "All Blacks close the season with a 26-8 win.", "confirmed", None),
 ("SPORT & TECH", "Palmeiras win Copa Libertadores 1-0",
  "Sosa volley sinks Estudiantes in Montevideo.", "confirmed", None),
 ("SPORT & TECH", "Man Utd humbled 4-0 by Brentford",
  "Debut at Old Trafford ends in a rout.", "confirmed", None),
 ("SPORT & TECH", "Spain face Italy in Davis Cup final",
  "Alcaraz and Jodar sweep Great Britain.", "confirmed", None),
 ("SPORT & TECH", "SpaceX cleared for one million satellites",
  "US approves plan for AI satellites in orbit.", "reported", "satellite"),
 ("SPORT & TECH", "Wall Street posts best week in a year",
  "S&P 500 up 1.6%, Nasdaq up 2.3%.", "confirmed", None),
]

HEROES = [
 ("1  KUNAR, AFGHANISTAN", "School blast kills 10, wounds 110",
  "Mining depot explodes beside a school in Asadabad; most victims are children.", "school"),
 ("2  TAIPEI, TAIWAN", "Taiwan votes: KMT holds Taipei",
  "Chiang Wan-an wins a second term with 53.7%; the DPP flips Taichung. KMT takes 11 of 22 posts.", "ballot"),
 ("3  MOSCOW / KYIV", "Russia claims 1,246 drones downed",
  "Moscow reports a record night of interceptions; Ukraine says 10 were killed. Claim unverified.", "drone"),
]


def wrap(d, text, font, max_w, max_lines=2):
    words = text.split()
    lines, cur = [], ""
    for w in words:
        t = (cur + " " + w).strip()
        if d.textlength(t, font=font) <= max_w or not cur:
            cur = t
        else:
            lines.append(cur); cur = w
            if len(lines) == max_lines:
                break
    if len(lines) < max_lines and cur:
        lines.append(cur)
    elif len(lines) == max_lines and cur and lines[-1] != cur:
        # truncate the last line at a word boundary, then add ellipsis
        last = lines[-1]
        while last and d.textlength(last + " ...", font=font) > max_w:
            last = last.rsplit(" ", 1)[0] if " " in last else last[:-1]
        lines[-1] = last + " ..."
    return lines

def icon(d, kind, x, y, s, col):
    """Small drawn pictogram inside a s x s box."""
    if kind == "school":
        d.polygon([(x+2, y+s*0.55), (x+s/2, y+2), (x+s-2, y+s*0.55)], fill=col)
        d.rectangle([x+3, y+s*0.55, x+s-3, y+s-2], fill=col)
        d.rectangle([x+s*0.38, y+s*0.7, x+s*0.62, y+s-2], fill=PAPER)
        d.ellipse([x+s*0.62, y+1, x+s-1, y+s*0.35], fill=ACCENT)
    elif kind == "ballot":
        d.rectangle([x+2, y+s*0.35, x+s-2, y+s-2], fill=col)
        d.rectangle([x+s*0.25, y+s*0.25, x+s*0.75, y+s*0.45], fill=col)
        d.line([x+s*0.3, y+s*0.75, x+s*0.45, y+s*0.9, x+s*0.75, y+s*0.5],
               fill=ACCENT, width=2)
    elif kind == "drone":
        for dx, dy in [(0.2, 0.25), (0.8, 0.3), (0.5, 0.65)]:
            cx, cy = x+s*dx, y+s*dy
            d.ellipse([cx-3, cy-2, cx+3, cy+2], fill=col)
            d.line([cx-6, cy-3, cx+6, cy-3], fill=col, width=1)
    elif kind == "rings":
        d.ellipse([x+1, y+s*0.3, x+s*0.55, y+s*0.85], outline=col, width=2)
        d.ellipse([x+s*0.45, y+s*0.3, x+s-1, y+s*0.85], outline=col, width=2)
    elif kind == "missile":
        d.polygon([(x+s*0.7, y+2), (x+s-2, y+s*0.4), (x+s*0.7, y+s*0.6)], fill=col)
        d.line([x+2, y+s*0.5, x+s*0.65, y+s*0.5], fill=ACCENT, width=2)
    elif kind == "gavel":
        d.rectangle([x+2, y+2, x+s-2, y+s*0.35], fill=col)
        d.rectangle([x+s*0.45, y+s*0.35, x+s*0.55, y+s-2], fill=col)
    elif kind == "vaccine":
        d.line([x+2, y+s-2, x+s*0.6, y+s*0.4], fill=col, width=3)
        d.rectangle([x+s*0.55, y+s*0.15, x+s*0.85, y+s*0.45], outline=col, width=2)
    elif kind == "cart":
        d.rectangle([x+2, y+s*0.3, x+s-2, y+s*0.6], outline=col, width=2)
        d.ellipse([x+s*0.25, y+s*0.7, x+s*0.4, y+s*0.85], fill=col)
        d.ellipse([x+s*0.6, y+s*0.7, x+s*0.75, y+s*0.85], fill=col)
    elif kind == "trophy":
        d.polygon([(x+s*0.3, y+2), (x+s*0.7, y+2), (x+s*0.6, y+s*0.6),
                   (x+s*0.4, y+s*0.6)], fill=col)
        d.rectangle([x+s*0.25, y+s*0.65, x+s*0.75, y+s*0.75], fill=col)
        d.rectangle([x+s*0.2, y+s*0.8, x+s*0.8, y+s*0.9], fill=col)
    elif kind == "satellite":
        d.rectangle([x+s*0.35, y+s*0.35, x+s*0.65, y+s*0.65], fill=col)
        d.rectangle([x+1, y+s*0.3, x+s*0.3, y+s*0.7], outline=col, width=2)
        d.rectangle([x+s*0.7, y+s*0.3, x+s-1, y+s*0.7], outline=col, width=2)

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)
    f_mast = F("DejaVuSerif-Bold.ttf", 34)
    f_date = F("DejaVuSans-Bold.ttf", 15)
    f_sub = F("DejaVuSans.ttf", 12)
    f_hero_k = F("DejaVuSans-Bold.ttf", 11)
    f_hero_h = F("DejaVuSerif-Bold.ttf", 17)
    f_hero_t = F("DejaVuSans.ttf", 11)
    f_reg = F("DejaVuSans-Bold.ttf", 11)
    f_head = F("DejaVuSans-Bold.ttf", 12)
    f_det = F("DejaVuSans.ttf", 10)
    f_small = F("DejaVuSans.ttf", 10)
    f_tl = F("DejaVuSans-Bold.ttf", 10)

    # --- masthead ---
    d.rectangle([0, 0, W, 58], fill=INK)
    d.text((16, 12), "THE WORLD IN ONE DAY", font=f_mast, fill=PAPER)
    d.text((16, 46), "", font=f_sub, fill=PAPER)
    dt = "SATURDAY 28 NOVEMBER 2026"
    d.text((W - 16 - d.textlength(dt, font=f_date), 14), dt, font=f_date, fill=PAPER)
    d.text((W - 16 - d.textlength("41 STORIES  \u2022  10 REGIONS  \u2022  12 DRAWN SCENES", font=f_sub), 36),
           "41 STORIES  \u2022  10 REGIONS  \u2022  12 DRAWN SCENES", font=f_sub, fill=(200, 200, 200))

    # --- hero trio ---
    y0 = 66
    hw = (W - 32 - 2 * 10) // 3
    for i, (kick, head, txt, ic) in enumerate(HEROES):
        x = 16 + i * (hw + 10)
        d.rectangle([x, y0, x + hw, y0 + 128], outline=INK, width=2)
        d.rectangle([x, y0, x + hw, y0 + 20], fill=INK)
        d.text((x + 8, y0 + 4), kick, font=f_hero_k, fill=PAPER)
        icon(d, ic, x + 10, y0 + 28, 56, INK)
        tx = x + 74
        yy = y0 + 28
        for ln in wrap(d, head, f_hero_h, hw - 82, 2):
            d.text((tx, yy), ln, font=f_hero_h, fill=INK)
            yy += 20
        yy = y0 + 90
        for ln in wrap(d, txt, f_hero_t, hw - 16, 2):
            d.text((x + 8, yy), ln, font=f_hero_t, fill=(40, 40, 40))
            yy += 14
    # red rule under hero
    d.rectangle([16, 202, W - 16, 205], fill=ACCENT)

    # --- schematic world map (rough continent polygons) ---
    my = 210
    d.text((16, my), "WORLD MAP \u2014 dots mark the day's biggest stories", font=f_reg, fill=INK)
    land = (70, 70, 70)
    polys = [
        [(40, 236), (200, 232), (230, 244), (210, 258), (180, 266),
         (150, 262), (120, 272), (80, 268), (45, 252)],          # N America
        [(250, 234), (275, 232), (280, 242), (255, 246)],        # Greenland
        [(215, 268), (245, 268), (250, 282), (235, 296), (220, 290),
         (212, 278)],                                             # S America
        [(430, 238), (480, 234), (500, 244), (485, 254), (450, 252),
         (435, 246)],                                             # Europe
        [(440, 256), (500, 254), (520, 268), (505, 290), (470, 292),
         (445, 272)],                                             # Africa
        [(510, 236), (700, 232), (760, 244), (740, 262), (680, 268),
         (620, 262), (560, 258), (520, 248)],                     # Asia
        [(700, 270), (730, 268), (735, 276), (705, 278)],         # SE Asia islands
        [(700, 282), (760, 280), (770, 290), (710, 292)],         # Australia
    ]
    for p in polys:
        d.polygon(p, fill=land)
    dots = [(120, 250), (225, 282), (480, 242), (490, 272), (520, 262),
            (640, 250), (690, 262), (745, 258), (745, 288)]
    for px, py in dots:
        d.ellipse([px - 3, py - 3, px + 3, py + 3], fill=ACCENT)

    # --- story columns ---
    cols = [[], [], [], []]
    order = ["SOUTH ASIA", "SOUTHEAST ASIA", "EAST ASIA", "MIDDLE EAST",
             "EUROPE", "AFRICA", "NORTH AMERICA", "LATIN AMERICA",
             "OCEANIA", "SPORT & TECH"]
    # column assignment: keep regions together, balance counts
    assign = {"SOUTH ASIA": 0, "SOUTHEAST ASIA": 0, "EAST ASIA": 0,
              "MIDDLE EAST": 0, "EUROPE": 1, "AFRICA": 1,
              "NORTH AMERICA": 2, "LATIN AMERICA": 2,
              "OCEANIA": 3, "SPORT & TECH": 3}
    for s in STORIES:
        cols[assign[s[0]]].append(s)
    cy0, cy1 = 292, 906
    cw = (W - 32 - 3 * 12) // 4
    for ci, col in enumerate(cols):
        x = 16 + ci * (cw + 12)
        y = cy0
        seen = set()
        for (reg, head, det, cert, ic) in col:
            if reg not in seen:
                seen.add(reg)
                d.rectangle([x, y, x + cw, y + 17], fill=REGION_COLORS[reg])
                d.text((x + 5, y + 2), reg + f"  ({sum(1 for s in STORIES if s[0]==reg)})",
                       font=f_reg, fill=PAPER)
                y += 22
            ix = 0
            if ic:
                icon(d, ic, x + 1, y + 2, 16, REGION_COLORS[reg])
                ix = 20
            hl = wrap(d, head, f_head, cw - ix - 2, 2)
            for ln in hl:
                d.text((x + ix, y), ln, font=f_head, fill=INK)
                y += 15
            dl = wrap(d, det, f_det, cw - 2, 1)
            for ln in dl:
                d.text((x + 2, y), ln, font=f_det, fill=(50, 50, 50))
                y += 13
            y += 4
        if ci == 3:
            # editor's check box fills the short column
            d.rectangle([x, y + 2, x + cw, cy1], outline=ACCENT, width=2)
            d.text((x + 6, y + 8), "EDITOR'S CHECK", font=f_reg, fill=ACCENT)
            chk = ("Every story above happened or was first reported on "
                   "Sat 28 Nov 2026. Claims are marked [claimed].")
            yy = y + 28
            for ln in wrap(d, chk, f_det, cw - 12, 4):
                d.text((x + 6, yy), ln, font=f_det, fill=INK)
                yy += 13
            d.text((x + 6, yy + 4), "Sources: AP, Reuters, AFP,", font=f_small, fill=GREY)
            d.text((x + 6, yy + 17), "BBC, ABC, Adobe Analytics.", font=f_small, fill=GREY)

    # --- UTC timeline ---
    ty = 912
    d.text((16, ty), "UTC TIMELINE — 28 NOV 2026", font=f_tl, fill=INK)
    tl_x0, tl_x1 = 200, W - 16
    ly = ty + 14
    d.rectangle([tl_x0, ly, tl_x1, ly + 2], fill=INK)
    for h in range(0, 25, 4):
        px = tl_x0 + (tl_x1 - tl_x0) * h / 24
        d.line([px, ly, px, ly + 6], fill=INK, width=1)
        d.text((px - 8, ly + 8), f"{h:02d}:00", font=f_small, fill=GREY)
    marks_a = [(5.5, "05:30  Kunar blast"), (15.0, "15:00  Black Friday $13.1bn"),
               (20.9, "20:54  Myanmar wedding strike")]
    marks_b = [(7.6, "07:36  Russia: 1,246 drones"), (16.0, "16:00  Taiwan polls close")]
    for hh, lab in marks_a + marks_b:
        px = tl_x0 + (tl_x1 - tl_x0) * hh / 24
        d.ellipse([px - 3, ly - 2, px + 3, ly + 4], fill=ACCENT)
    for hh, lab in marks_a:
        px = tl_x0 + (tl_x1 - tl_x0) * hh / 24
        d.text((px - d.textlength(lab, font=f_small) / 2, ly + 20), lab,
               font=f_small, fill=INK)
    for hh, lab in marks_b:
        px = tl_x0 + (tl_x1 - tl_x0) * hh / 24
        d.text((px - d.textlength(lab, font=f_small) / 2, ly + 32), lab,
               font=f_small, fill=INK)

    # --- footer ---
    d.rectangle([16, 978, W - 16, 980], fill=INK)
    foot = ("DATE CHECK: dropped after verification — Myanmar school strike (Thu 26 Nov), "
            "NZ coalition result (27 Nov), Thanksgiving storm (27 Nov), Gulf of Oman ship action (Thu 26 Nov). "
            "All 41 stories above are 28 Nov 2026.")
    yy = 986
    for ln in wrap(d, foot, f_det, W - 32, 2):
        d.text((16, yy), ln, font=f_det, fill=(40, 40, 40))
        yy += 14
    d.text((16, 1012), "THE WORLD IN ONE DAY  •  28 NOVEMBER 2026  •  make.fun news-image-20261128",
           font=f_small, fill=GREY)

    img.save(OUT, optimize=True)
    print("saved", OUT, os.path.getsize(OUT), "bytes")

if __name__ == "__main__":
    main()
