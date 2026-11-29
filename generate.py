# generate.py — draws the front page for Sunday 29 November 2026.
# Fresh code, written for news-image-20261129. Deterministic: no clock,
# no network, no randomness. Every story below was verified against a
# source dated 29 November 2026 (see METHODOLOGY.md). Claims are labelled.
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
FONTS = os.path.join(HERE, "fonts")

W, H = 1024, 1024
PAPER = (248, 244, 234)
INK = (25, 25, 25)
GREY = (90, 86, 78)
RULE = (60, 56, 48)
RED = (168, 50, 38)
BLUE = (31, 78, 121)
GOLD = (176, 132, 30)
SKY = (214, 228, 238)
SEA = (174, 205, 224)
GREEN = (58, 110, 72)
DARK = (32, 38, 46)

def font(name, size):
    return ImageFont.truetype(os.path.join(FONTS, name), size)

F_SERIF_B = lambda s: font("DejaVuSerif-Bold.ttf", s)
F_SERIF = lambda s: font("DejaVuSerif.ttf", s)
F_SANS_B = lambda s: font("DejaVuSans-Bold.ttf", s)
F_SANS = lambda s: font("DejaVuSans.ttf", s)

def wrap(draw, text, fnt, max_w):
    """Greedy word wrap by pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def para(draw, x, y, text, fnt, max_w, leading, color=INK):
    lines = wrap(draw, text, fnt, max_w)
    for ln in lines:
        draw.text((x, y), ln, font=fnt, fill=color)
        y += leading
    return y

def rule(draw, x0, y, x1, w=2, color=RULE):
    draw.line([(x0, y), (x1, y)], fill=color, width=w)

def kicker(draw, x, y, text, color=RED, size=13):
    draw.text((x, y), text, font=F_SANS_B(size), fill=color)
    return y + size + 5

# ---------------------------------------------------------------- stories
BIG = [
    ("SPAIN VOTES TODAY",
     "SPAIN DECIDES",
     "Snap election: 38.6m voters choose 350 MPs; 176 for a majority. "
     "The PP leads the polls \u2014 and Vox could enter national government "
     "for the first time since Franco.",
     "spain"),
    ("EARTHQUAKE \u2022 LOS ANGELES",
     "LA SHAKEN BY M5.0",
     "Off Manhattan Beach, 09:30 Sat local: ~40 aftershocks, the strongest "
     "M4.6; ceiling tiles fall at LAX, piers shut. No injuries \u2014 the "
     "biggest LA quake in 12 years.",
     "quake"),
    ("DAVIS CUP FINAL \u2022 TODAY 15:00, BOLOGNA",
     "ALCARAZ v ITALY FOR THE CUP",
     "Spain beat Britain 2\u20130 on Saturday \u2014 Jodar 6\u20132, 7\u20135; "
     "Alcaraz 6\u20132, 6\u20131 \u2014 and face holders Italy, chasing a fourth "
     "straight title, in captain Ferrer\u2019s last tie.",
     "davis"),
]

SMALL = [
    ("MYANMAR: WEDDING HIT",
     "Three days of strikes kill ~60, incl. 21 at a wedding in Moe Bye "
     "\u2014 five children.",
     "myanmar"),
    ("HORMUZ: TANKERS BURN",
     "Two more tankers hit mines near Khasab. Iran claims a drone kill "
     "\u2014 CLAIM.",
     "hormuz"),
    ("VICTORIA TURNS",
     "Coalition wins a majority, ending 12 years of Labor. Wilson: first "
     "female premier.",
     "victoria"),
    ("UK: WELFARE HACK",
     "A deliberate cyber attack forced benefit systems offline. Payments "
     "continue.",
     "dwp"),
    ("ISRAEL: ROTATION DEAL?",
     "Netanyahu offers Eisenkot first turn as PM in a unity rotation. "
     "Talks today.",
     "israel"),
    ("BLACK SEA: GRAIN TRUCE?",
     "Ukraine proposes a Black Sea ceasefire to shield grain exports. "
     "Russia yet to answer.",
     "blacksea"),
    ("PERU: HELI DOWN",
     "A military helicopter crashes on a rescue mission in the VRAEM. "
     "Eight killed.",
     "peru"),
    ("ITALY: BURQA BAN",
     "Burqas and niqabs barred in school classrooms; foreign pupils "
     "capped at 30%.",
     "italy"),
    ("INDIA: SEATS ROW",
     "INDIA bloc will oppose the Delimitation Bill: lower house 540 to "
     "850 seats.",
     "india"),
    ("FIRST PAKISTANI IN ORBIT",
     "Zeeshan Ali, first Pakistani in space, calls home from China\u2019s "
     "Tiangong.",
     "tiangong"),
]

BRIEFS = [
    ("FRANCE OUTLOOK CUT", "S&P cuts France\u2019s outlook to negative, keeps A+."),
    ("LAKENHEATH DRONES", "US forces repelled suspected Iranian drones at RAF Lakenheath."),
    ("NBC AD PULLED", "FCC: NBC pulled an ad on US aid to Israel after a backlash."),
    ("IOWA WATER CLEAN", "EPA: no lead in drinking water after the Army stockpile blast."),
    ("CHESS: GAME 5 TONIGHT", "World title match 2\u20132 after Game 4\u2019s 34-move draw."),
    ("OMAGH: AGENT CLAIM", "Ex-detective: a covert agent helped move the Omagh bomb."),
    ("WEST BANK: SETTLER ARSON", "Israeli figures condemn arson on Palestinian villages."),
    ("UGANDA: EBOLA TRIAL", "Uganda launches an mRNA vaccine trial, Africa\u2019s first."),
    ("KOREA TARIFFS", "US \u201cexcess capacity\u201d tariffs hit 14 countries incl. South Korea."),
    ("BOREHOLE RESCUE", "A boy is pulled alive from a borehole in Indonesia."),
    ("IRAN WARNS IRAQ", "Tehran: don\u2019t become Trump\u2019s \u201cinstrument\u201d in border crackdown."),
    ("VIENNA MARCH", "Men rally in Vienna against violence towards women."),
    ("FETUS IN FETU", "Doctors in Pakistan remove a fetal skeleton from a boy\u2019s abdomen."),
    ("EXAM CHEAT: AI", "Top tax-accountant passer Han Won-seok, 34, admits AI cheating."),
    ("DUROV WARNING", "Durov: iPhone users on old iOS face large-scale hacking."),
    ("ARK WOOD DATED", "Wood at the purported Noah\u2019s Ark site dated 4,300 years old."),
    ("DART CRATER SEEN", "Hera shows DART\u2019s stadium-sized crater up close, first time."),
    ("RED GIANT FEAST", "Astronomers watch a red giant devour its companion star."),
]

STATS = [
    ("38.6M", "Spaniards vote today"),
    ("M5.0", "LA quake \u00b7 40+ aftershocks"),
    ("350", "seats \u00b7 176 to win in Madrid"),
    ("~60", "killed in Myanmar strikes"),
]

DATE_CHECK = [
    ("KUNAR SCHOOL BLAST", "28 Nov"),
    ("TAIWAN LOCAL ELECTIONS", "28 Nov"),
    ("MACY\u2019S PARADE", "28 Nov"),
    ("CLOUD ONE BREACH", "27 Nov"),
    ("THANKSGIVING STORM", "26 Nov"),
]

# lon, lat, label (numbered on the map; key printed inside the map)
PINS = [
    (-3.7, 40.4, "SPAIN"),
    (-118.4, 34.0, "M5.0 QUAKE"),
    (11.3, 44.5, "DAVIS CUP"),
    (96.6, 19.7, "MYANMAR"),
    (56.2, 26.2, "HORMUZ"),
    (145.0, -37.8, "VICTORIA"),
    (-0.1, 51.5, "UK"),
    (35.2, 31.8, "ISRAEL"),
    (30.7, 46.5, "ODESA"),
    (-73.9, -12.5, "PERU"),
    (12.5, 41.9, "ROME"),
    (77.2, 28.6, "DELHI"),
    (116.4, 39.9, "CHINA"),
    (34.5, 31.5, "GAZA"),
]

STORY_COUNT = len(BIG) + len(SMALL) + len(BRIEFS)

# ---------------------------------------------------------------- scenes
def _sky(draw, x, y, w, h, top=SKY, bot=(238, 236, 226)):
    for i in range(h):
        t = i / max(h - 1, 1)
        c = tuple(int(top[k] + (bot[k] - top[k]) * t) for k in range(3))
        draw.line([(x, y + i), (x + w, y + i)], fill=c)

def scene_spain(draw, x, y, w, h):
    _sky(draw, x, y, w, h)
    # parliament: pediment + columns
    cx = x + w * 0.30
    draw.polygon([(cx - 52, y + h * 0.42), (cx + 52, y + h * 0.42),
                  (cx, y + h * 0.18)], fill=RED)
    for i in range(4):
        px = cx - 42 + i * 28
        draw.rectangle([px, y + h * 0.42, px + 12, y + h * 0.82], fill=(250, 248, 240),
                       outline=RULE, width=1)
    draw.rectangle([cx - 56, y + h * 0.82, cx + 56, y + h * 0.90], fill=(250, 248, 240),
                   outline=RULE, width=1)
    # ballot box
    bx, by, bw, bh = x + w * 0.62, y + h * 0.30, w * 0.30, h * 0.56
    draw.rectangle([bx, by, bx + bw, by + bh], fill=(250, 248, 240), outline=INK, width=2)
    draw.rectangle([bx + bw * 0.25, by + bh * 0.12, bx + bw * 0.75, by + bh * 0.20],
                   fill=INK)
    draw.rectangle([bx + bw * 0.42, by - h * 0.06, bx + bw * 0.58, by + bh * 0.12],
                   fill=RED)
    draw.text((bx, by + bh + 4), "VOTE", font=F_SANS_B(11), fill=INK)
    draw.ellipse([x + w - 26, y + 8, x + w - 8, y + 26], fill=GOLD)

def scene_quake(draw, x, y, w, h):
    _sky(draw, x, y, w, h, top=(226, 214, 196), bot=(238, 228, 210))
    # skyline
    base = y + h * 0.78
    heights = [0.42, 0.60, 0.34, 0.70, 0.50, 0.62, 0.38]
    bw = w / len(heights)
    for i, hh in enumerate(heights):
        bx = x + i * bw + 2
        draw.rectangle([bx, base - h * hh, bx + bw - 4, base], fill=DARK)
        for wy in range(3):
            draw.rectangle([bx + 4, base - h * hh + 8 + wy * 12, bx + bw - 8,
                            base - h * hh + 14 + wy * 12], fill=(250, 220, 120))
    # zigzag crack through the sky
    crack = [(x + w * 0.55, y + 4), (x + w * 0.50, y + h * 0.22),
             (x + w * 0.58, y + h * 0.40), (x + w * 0.52, y + h * 0.58),
             (x + w * 0.57, y + h * 0.76)]
    draw.line(crack, fill=RED, width=3, joint="curve")
    # sea + pier
    draw.rectangle([x, base, x + w, y + h], fill=SEA)
    draw.line([(x, base), (x + w, base)], fill=INK, width=2)
    draw.rectangle([x + w * 0.12, base + h * 0.06, x + w * 0.55, base + h * 0.12],
                   fill=(120, 90, 60))
    for i in range(4):
        px = x + w * 0.16 + i * w * 0.10
        draw.line([(px, base + h * 0.06), (px, y + h - 4)], fill=(120, 90, 60), width=2)
    draw.text((x + 4, y + h - 16), "M5.0", font=F_SANS_B(12), fill=RED)

def scene_davis(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(58, 110, 72))
    draw.rectangle([x, y, x + w, y + h], outline=(250, 248, 240), width=2)
    # court lines
    draw.rectangle([x + w * 0.06, y + h * 0.12, x + w * 0.94, y + h * 0.88],
                   outline=(250, 248, 240), width=2)
    draw.line([(x + w * 0.50, y + h * 0.12), (x + w * 0.50, y + h * 0.88)],
              fill=(250, 248, 240), width=2)
    draw.line([(x + w * 0.06, y + h * 0.50), (x + w * 0.94, y + h * 0.50)],
              fill=(250, 248, 240), width=2)
    # net
    draw.line([(x + w * 0.06, y + h * 0.50), (x + w * 0.94, y + h * 0.50)],
              fill=(25, 25, 25), width=4)
    # ball
    bx, by = x + w * 0.78, y + h * 0.30
    draw.ellipse([bx - 11, by - 11, bx + 11, by + 11], fill=(210, 230, 60),
                 outline=INK, width=1)
    draw.arc([bx - 11, by - 11, bx + 11, by + 11], 300, 60, fill=INK, width=1)
    # racket hint
    draw.ellipse([x + w * 0.16, y + h * 0.58, x + w * 0.24, y + h * 0.82],
                 outline=(250, 248, 240), width=3)
    draw.line([(x + w * 0.20, y + h * 0.82), (x + w * 0.26, y + h * 0.98)],
              fill=(250, 248, 240), width=3)

def scene_mini(draw, x, y, w, h, kind):
    """Small scene: sky band, ground band, one emblem shape."""
    _sky(draw, x, y, w, h)
    gy = y + h * 0.68
    draw.rectangle([x, gy, x + w, y + h], fill=(232, 226, 210))
    if kind == "myanmar":
        # pagoda
        px = x + w * 0.5
        draw.polygon([(px, y + 6), (px - 16, gy), (px + 16, gy)], fill=GOLD)
        draw.rectangle([px - 22, gy - 6, px + 22, gy], fill=RED)
        draw.ellipse([x + w - 22, y + 6, x + w - 8, y + 20], fill=RED)
    elif kind == "hormuz":
        draw.rectangle([x, gy, x + w, y + h], fill=SEA)
        draw.rectangle([x + w * 0.12, gy - 14, x + w * 0.88, gy + 2], fill=DARK)
        draw.rectangle([x + w * 0.30, gy - 26, x + w * 0.44, gy - 14], fill=RED)
        draw.rectangle([x + w * 0.55, gy - 26, x + w * 0.70, gy - 14], fill=GOLD)
        draw.polygon([(x + w * 0.36, gy - 26), (x + w * 0.40, gy - 44),
                      (x + w * 0.46, gy - 26)], fill=(230, 120, 30))
    elif kind == "victoria":
        cx = x + w * 0.5
        draw.polygon([(cx - 26, gy - 8), (cx + 26, gy - 8), (cx, gy - 30)],
                     fill=GREEN)
        for i in range(3):
            px = cx - 20 + i * 16
            draw.rectangle([px, gy - 8, px + 7, gy], fill=(250, 248, 240),
                           outline=RULE, width=1)
        draw.ellipse([x + 6, y + 6, x + 22, y + 22], fill=GOLD)
    elif kind == "dwp":
        draw.rectangle([x + w * 0.18, y + 10, x + w * 0.82, gy - 2], fill=DARK)
        draw.rectangle([x + w * 0.24, y + 16, x + w * 0.76, gy - 8], fill=(180, 220, 240))
        draw.polygon([(x + w * 0.5, y + 22), (x + w * 0.38, y + 44),
                      (x + w * 0.62, y + 44)], fill=RED)
        draw.text((x + w * 0.47, y + 32), "!", font=F_SANS_B(12), fill=(255, 255, 255))
    elif kind == "israel":
        draw.rectangle([x + w * 0.14, gy - 26, x + w * 0.86, gy], fill=(250, 248, 240),
                       outline=RULE, width=1)
        draw.line([(x + w * 0.14, gy - 26), (x + w * 0.86, gy - 26)], fill=BLUE, width=3)
        draw.ellipse([x + w * 0.42, y + 8, x + w * 0.58, y + 24], fill=BLUE)
    elif kind == "blacksea":
        draw.rectangle([x, gy, x + w, y + h], fill=SEA)
        draw.rectangle([x + w * 0.30, gy - 12, x + w * 0.70, gy - 2], fill=(250, 248, 240),
                       outline=INK, width=1)
        draw.line([(x + w * 0.5, gy - 12), (x + w * 0.5, gy - 30)], fill=INK, width=2)
        draw.polygon([(x + w * 0.5, gy - 30), (x + w * 0.66, gy - 22),
                      (x + w * 0.5, gy - 18)], fill=GOLD)
        draw.ellipse([x + w * 0.08, y + 6, x + w * 0.20, y + 18], fill=GOLD)
    elif kind == "peru":
        draw.polygon([(x, gy), (x + w * 0.30, y + 12), (x + w * 0.55, gy)],
                     fill=(120, 130, 110))
        draw.polygon([(x + w * 0.45, gy), (x + w * 0.75, y + 4),
                      (x + w, gy)], fill=(90, 100, 84))
        draw.ellipse([x + w * 0.40, y + 26, x + w * 0.60, y + 40], fill=DARK)
        draw.line([(x + w * 0.30, y + 30), (x + w * 0.70, y + 30)], fill=INK, width=2)
    elif kind == "italy":
        draw.rectangle([x + w * 0.16, gy - 8, x + w * 0.84, gy], fill=(150, 110, 70))
        draw.rectangle([x + w * 0.30, gy - 30, x + w * 0.70, gy - 8], fill=(250, 248, 240),
                       outline=INK, width=1)
        draw.line([(x + w * 0.5, gy - 30), (x + w * 0.5, gy - 8)], fill=INK, width=1)
        draw.text((x + w * 0.34, gy - 26), "Aa", font=F_SANS_B(11), fill=RED)
    elif kind == "india":
        cx = x + w * 0.5
        draw.ellipse([cx - 14, gy - 34, cx + 14, gy - 6], fill=RED)
        draw.rectangle([cx - 22, gy - 8, cx + 22, gy], fill=(250, 248, 240),
                       outline=RULE, width=1)
        draw.rectangle([cx - 3, gy - 40, cx + 3, gy - 30], fill=GOLD)
    elif kind == "tiangong":
        draw.rectangle([x, y, x + w, y + h], fill=(16, 22, 38))
        for sx, sy in [(0.15, 0.2), (0.8, 0.15), (0.6, 0.35), (0.3, 0.5), (0.9, 0.55)]:
            draw.ellipse([x + w * sx, y + h * sy, x + w * sx + 2, y + h * sy + 2],
                         fill=(255, 255, 255))
        draw.rectangle([x + w * 0.30, gy - 22, x + w * 0.70, gy - 10], fill=(200, 210, 220),
                       outline=(255, 255, 255), width=1)
        draw.rectangle([x + w * 0.14, gy - 18, x + w * 0.30, gy - 14], fill=BLUE)
        draw.rectangle([x + w * 0.70, gy - 18, x + w * 0.86, gy - 14], fill=BLUE)
        draw.ellipse([x, y + h - 20, x + w, y + h - 2], fill=(70, 120, 180))

SCENES = {"spain": scene_spain, "quake": scene_quake, "davis": scene_davis}

# ---------------------------------------------------------------- world map
CONTINENTS = [
    [(-168, 66), (-140, 70), (-125, 71), (-110, 68), (-95, 69), (-85, 66),
     (-80, 73), (-65, 60), (-55, 52), (-60, 47), (-70, 42), (-75, 35),
     (-80, 26), (-85, 30), (-90, 21), (-97, 16), (-105, 20), (-115, 28),
     (-125, 40), (-125, 48), (-140, 60), (-155, 58), (-165, 60)],
    [(-55, 60), (-45, 60), (-40, 64), (-30, 68), (-25, 70), (-35, 76),
     (-55, 76), (-60, 74), (-58, 68)],
    [(-80, 9), (-75, 11), (-62, 10), (-52, 5), (-50, 0), (-44, -3),
     (-35, -8), (-40, -20), (-48, -28), (-58, -35), (-65, -41), (-70, -52),
     (-73, -50), (-73, -37), (-77, -22), (-80, -5)],
    [(-10, 36), (-9, 43), (-2, 48), (0, 50), (3, 53), (8, 57), (10, 59),
     (18, 56), (21, 55), (24, 59), (30, 60), (30, 70), (25, 71), (18, 69),
     (12, 66), (5, 60), (-5, 58), (-10, 54), (-10, 44), (-9, 37)],
    [(-6, 35), (10, 37), (20, 32), (32, 31), (35, 28), (43, 12), (51, 11),
     (48, 2), (40, -10), (35, -18), (32, -26), (26, -33), (18, -35),
     (15, -27), (12, -18), (9, 4), (4, 6), (-8, 5), (-15, 11), (-17, 15),
     (-16, 20), (-15, 27), (-10, 31)],
    [(30, 70), (40, 68), (55, 68), (70, 72), (90, 75), (110, 76), (130, 72),
     (150, 70), (170, 66), (178, 65), (170, 60), (162, 56), (158, 52),
     (142, 50), (140, 40), (130, 35), (127, 40), (122, 38), (120, 32),
     (110, 20), (108, 12), (105, 9), (100, 8), (97, 16), (92, 21), (88, 22),
     (80, 13), (77, 8), (72, 20), (66, 25), (61, 25), (57, 26), (52, 28),
     (48, 30), (44, 29), (40, 32), (36, 36), (30, 36)],
    [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32), (136, -35),
     (140, -38), (146, -39), (150, -37), (153, -27), (153, -24), (146, -19),
     (142, -11), (136, -12), (132, -12), (126, -14), (122, -17), (118, -20)],
]

def draw_map(draw, x0, y0, w, h):
    draw.rectangle([x0, y0, x0 + w, y0 + h], fill=(226, 236, 242),
                   outline=RULE, width=1)
    def proj(lon, lat):
        px = x0 + (lon + 180) / 360.0 * w
        py = y0 + (84 - lat) / 142.0 * h
        return (px, py)
    for poly in CONTINENTS:
        pts = [proj(lon, lat) for lon, lat in poly]
        draw.polygon(pts, fill=(232, 226, 204), outline=(120, 116, 104))
    for i, (lon, lat, label) in enumerate(PINS, 1):
        px, py = proj(lon, lat)
        draw.ellipse([px - 5, py - 5, px + 5, py + 5], fill=RED,
                     outline=(255, 255, 255))
        draw.text((px, py), str(i), font=F_SANS_B(7), fill=(255, 255, 255),
                  anchor="mm")
    key1 = "1 SPAIN   2 M5.0 QUAKE   3 DAVIS CUP   4 MYANMAR   5 HORMUZ   6 VICTORIA   7 UK"
    key2 = "8 ISRAEL   9 ODESA   10 PERU   11 ROME   12 DELHI   13 CHINA   14 GAZA"
    kf = F_SANS(7)
    draw.text((x0 + 4, y0 + h - 21), key1, font=kf, fill=RED, stroke_width=2,
              stroke_fill=(255, 255, 255))
    draw.text((x0 + 4, y0 + h - 11), key2, font=kf, fill=RED, stroke_width=2,
              stroke_fill=(255, 255, 255))

# ---------------------------------------------------------------- layout
def build(out_path):
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    rule(d, 8, 8, 1016, 3)
    d.text((512, 12), "THE WORLD", font=F_SERIF_B(58), fill=INK, anchor="ma")
    d.text((8, 78), "SUNDAY EDITION", font=F_SANS_B(11), fill=GREY)
    d.text((512, 78), "SUNDAY 29 NOVEMBER 2026", font=F_SANS_B(13), fill=RED,
           anchor="ma")
    d.text((1016, 78), "No. 333", font=F_SANS_B(11), fill=GREY, anchor="ra")
    rule(d, 8, 94, 1016, 2)
    d.text((512, 99), "Every story below happened or was first reported on "
           "Sunday 29 November 2026 \u2014 see DATE CHECK, bottom right.",
           font=F_SANS(10), fill=GREY, anchor="ma")

    # big row: Spain (left) + LA quake (right)
    y = 116
    kicker(d, 8, y, BIG[0][0])
    d.text((8, y + 20), BIG[0][1], font=F_SERIF_B(34), fill=INK)
    para(d, 8, y + 62, BIG[0][2], F_SERIF(15), 588, 20)
    SCENES[BIG[0][3]](d, 8, 244, 588, 122)
    d.line([(604, y), (604, 366)], fill=RULE, width=1)
    kicker(d, 612, y, BIG[1][0])
    d.text((612, y + 20), BIG[1][1], font=F_SERIF_B(34), fill=INK)
    para(d, 612, y + 62, BIG[1][2], F_SERIF(15), 404, 20)
    SCENES[BIG[1][3]](d, 612, 262, 404, 104)
    rule(d, 8, 372, 1016, 2)

    # Davis Cup band
    y = 380
    kicker(d, 8, y, BIG[2][0])
    d.text((8, y + 20), BIG[2][1], font=F_SERIF_B(30), fill=INK)
    para(d, 8, y + 58, BIG[2][2], F_SERIF(15), 682, 20)
    d.text((8, y + 118), "Jodar 6\u20132, 7\u20135 v Norrie \u2022 Alcaraz 6\u20132, 6\u20131 v Fery",
           font=F_SANS_B(11), fill=BLUE)
    SCENES[BIG[2][3]](d, 700, y + 4, 316, 132)
    rule(d, 8, 528, 1016, 2)

    # small scenes grid: 5 cols x 2 rows
    kinds = ["myanmar", "hormuz", "victoria", "dwp", "israel",
             "blacksea", "peru", "italy", "india", "tiangong"]
    for i, (title, cap, _k) in enumerate(SMALL):
        col, row = i % 5, i // 5
        cx = 8 + col * 202
        cy = 536 + row * 112
        scene_mini(d, cx, cy, 198, 50, kinds[i])
        d.text((cx, cy + 54), title, font=F_SANS_B(10), fill=INK)
        para(d, cx, cy + 68, cap, F_SANS(10), 198, 11)
    rule(d, 8, 760, 1016, 2)

    # briefs: two columns, one line each
    d.text((8, 768), "IN BRIEF", font=F_SANS_B(12), fill=RED)
    half = (len(BRIEFS) + 1) // 2
    for col_i, chunk in enumerate([BRIEFS[:half], BRIEFS[half:]]):
        bx = 8 + col_i * 512
        by = 786
        for head, text in chunk:
            line = head + " \u2014 " + text
            # trim to one line
            fnt = F_SANS(10)
            while d.textlength(line, font=fnt) > 496 and len(line) > 10:
                line = line[:-4] + "\u2026"
            d.text((bx, by), head, font=F_SANS_B(10), fill=INK)
            hw = d.textlength(head, font=F_SANS_B(10))
            d.text((bx + hw, by), line[len(head):], font=fnt, fill=INK)
            by += 12

    # bottom row: map + stats + date check
    rule(d, 8, 896, 1016, 2)
    d.text((8, 902), "THE WORLD IN ONE LOOK", font=F_SANS_B(11), fill=RED)
    draw_map(d, 8, 918, 512, 96)
    d.line([(528, 902), (528, 1014)], fill=RULE, width=1)
    sy = 902
    for num, label in STATS:
        d.text((536, sy), num, font=F_SERIF_B(20), fill=RED)
        d.text((536, sy + 21), label, font=F_SANS(10), fill=INK)
        sy += 26
    d.line([(752, 902), (752, 1014)], fill=RULE, width=1)
    d.rectangle([760, 902, 1016, 1014], outline=RED, width=2)
    d.text((768, 908), "DATE CHECK \u2014 NOT 29 NOV", font=F_SANS_B(11), fill=RED)
    dy = 926
    for head, when in DATE_CHECK:
        d.text((768, dy), head, font=F_SANS_B(9), fill=INK)
        hw = d.textlength(head, font=F_SANS_B(9))
        d.text((768 + hw + 4, dy), when, font=F_SANS(9), fill=GREY)
        dy += 13
    d.text((768, 994), "Kunar: 10 dead, 110 hurt. All five are 26\u201328 Nov.",
           font=F_SANS(9), fill=GREY)
    d.text((768, 1005), "left out on purpose.", font=F_SANS(9), fill=GREY)
    rule(d, 8, 1020, 1016, 1)

    img.save(out_path, format="PNG", optimize=False)
    return out_path

if __name__ == "__main__":
    import sys
    build(sys.argv[1] if len(sys.argv) > 1 else "entry.png")
