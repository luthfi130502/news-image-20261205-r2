#!/usr/bin/env python3
"""Render 'ONE DAY ON EARTH' — an atlas plate summing up Saturday 5 December 2026.
Hand-drawn with PIL: dark navy atlas plate, gold rules, a world map with numbered
pins, 12 featured stories, 19 more in brief, and a date-check footer.
Deterministic: fixed text, fixed geometry, no randomness, no network.
Run:  python3 render_atlas.py  ->  entry.png  (1024x1024, < 1 MiB)
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

# ---- palette: deep-navy atlas plate, gold, cream ----
NAVY    = (11, 28, 48)
PANEL   = (14, 36, 58)
PANEL2  = (17, 42, 66)
GOLD    = (217, 164, 65)
GOLD_LT = (232, 184, 75)
CREAM   = (242, 234, 216)
MUTED   = (185, 196, 206)
FAINT   = (120, 140, 158)
LAND    = (110, 143, 134)
LAND_DK = (88, 120, 112)
GRID    = (42, 74, 102)
OCEAN_L = (94, 122, 148)
WHITE   = (255, 255, 255)

F = "/usr/share/fonts/truetype/liberation/"
def font(name, size):
    return ImageFont.truetype(F + name, size)

SERIF_B  = lambda s: font("LiberationSerif-Bold.ttf", s)
SERIF_I  = lambda s: font("LiberationSerif-Italic.ttf", s)
SANS     = lambda s: font("LiberationSans-Regular.ttf", s)
SANS_B   = lambda s: font("LiberationSans-Bold.ttf", s)
SANS_I   = lambda s: font("LiberationSans-Italic.ttf", s)

img = Image.new("RGB", (W, H), NAVY)
d = ImageDraw.Draw(img)

def text(x, y, s, f, fill, anchor="la"):
    d.text((x, y), s, font=f, fill=fill, anchor=anchor)

def spaced(x, y, s, f, fill, tracking=2, anchor="la"):
    """Draw text with manual letter tracking (PIL has no tracking)."""
    widths = [d.textlength(ch, font=f) for ch in s]
    total = sum(widths) + tracking * (len(s) - 1)
    if anchor in ("ma", "mm", "mt"):
        x -= total / 2
    elif anchor in ("ra", "rm", "rb"):
        x -= total
    cx = x
    for ch, w in zip(s, widths):
        d.text((cx, y), ch, font=f, fill=fill)
        cx += w + tracking
    return total

def wrap(s, f, max_w):
    """Greedy word wrap to pixel width; returns list of lines."""
    lines, cur = [], ""
    for word in s.split(" "):
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines

# ---- gold double frame ----
d.rectangle([8, 8, W - 9, H - 9], outline=GOLD, width=2)
d.rectangle([14, 14, W - 15, H - 15], outline=(120, 90, 40), width=1)

# ================= HEADER =================
spaced(28, 26, "THE WORLD IN ONE DAY", SANS_B(15), GOLD, tracking=4)
spaced(996, 26, "AN ATLAS OF SATURDAY", SANS_B(15), GOLD, tracking=4, anchor="ra")
text(28, 46, "5 DECEMBER 2026", SERIF_B(56), CREAM)
text(996, 58, "31 STORIES  ·  6 CONTINENTS", SANS_B(13), GOLD_LT, anchor="ra")
text(996, 76, "ALL DATED 5 DEC 2026", SANS_B(13), GOLD_LT, anchor="ra")
d.line([28, 106, 996, 106], fill=GOLD, width=2)
text(512, 112, "Gambia votes   ·   Fort Hood execution   ·   Kyiv & Kaniv hit   ·   Reko Diq siege   ·   Fujian tunnel fire kills 26   ·   Bitcoin $42,000",
     SANS(13), MUTED, anchor="ma")

# ================= STAT STRIP =================
stats = [
    ("1.15M", "Gambia voters\n7 on the ballot"),
    ("148", "drones & missiles\nfired at Ukraine"),
    ("26", "killed in Fujian\ntunnel fire"),
    ("950", "rescued at the\nReko Diq mine"),
    ("40°C", "Sydney heat;\ntotal fire bans"),
    ("$42k", "Bitcoin low,\nworst week since 2024"),
]
sy0, sy1 = 132, 188
d.rectangle([20, sy0, 1004, sy1], fill=PANEL, outline=(60, 88, 120), width=1)
cw = (1004 - 20) / 6
for i, (num, lab) in enumerate(stats):
    cx = 20 + cw * i + cw / 2
    if i:
        d.line([20 + cw * i, sy0 + 8, 20 + cw * i, sy1 - 8], fill=(60, 88, 120), width=1)
    text(cx, sy0 + 4, num, SERIF_B(23), GOLD_LT, anchor="ma")
    for j, ln in enumerate(lab.split("\n")):
        text(cx, sy0 + 30 + j * 11, ln, SANS(10), MUTED, anchor="ma")

# ================= WORLD MAP =================
MAP = (20, 196, 1004, 514)  # x0, y0, x1, y1
mx0, my0, mx1, my1 = MAP
d.rectangle([mx0, my0, mx1, my1], fill=PANEL2, outline=GOLD, width=1)

def project(lon, lat):
    x = mx0 + 4 + (lon + 180.0) / 360.0 * (mx1 - mx0 - 8)
    y = my0 + 4 + (84.0 - lat) / 130.0 * (my1 - my0 - 8)
    return (x, y)

# graticule every 30 degrees
for lon in range(-180, 181, 30):
    x, _ = project(lon, 0)
    d.line([(x, my0 + 4), (x, my1 - 4)], fill=GRID, width=1)
for lat in range(-30, 91, 30):
    _, y = project(0, lat)
    d.line([(mx0 + 4, y), (mx1 - 4, y)], fill=GRID, width=1)
# equator, dashed gold-ish
_, eq = project(0, 0)
for x in range(mx0 + 4, mx1 - 4, 10):
    d.line([(x, eq), (x + 5, eq)], fill=(150, 120, 60), width=1)

NA = [(-168,66),(-162,60),(-158,58),(-152,60),(-145,60),(-137,58),(-132,54),(-127,50),(-124,44),(-121,37),(-117,32),(-112,29),(-108,25),(-105,20),(-100,18),(-96,16),(-92,15),(-88,13),(-84,12),(-81,9),(-79,9),(-82,13),(-85,16),(-88,18),(-90,21),(-91,19),(-95,19),(-97,22),(-97,26),(-94,29),(-90,29),(-86,30),(-83,30),(-81,25),(-80,31),(-77,34),(-76,36),(-74,39),(-71,41),(-69,44),(-66,45),(-61,46),(-56,48),(-59,50),(-61,53),(-64,58),(-68,58),(-73,61),(-78,62),(-83,65),(-88,66),(-93,67),(-97,68),(-105,68),(-115,68),(-125,70),(-135,69),(-145,70),(-155,71),(-163,70),(-168,66)]
GREENLAND = [(-55,60),(-48,60),(-42,61),(-38,64),(-32,68),(-24,70),(-20,73),(-24,76),(-32,77),(-42,77),(-52,76),(-58,74),(-58,69),(-56,64),(-55,60)]
SA = [(-79,9),(-77,5),(-80,-2),(-81,-5),(-78,-10),(-75,-15),(-71,-18),(-70,-23),(-70,-28),(-72,-33),(-73,-38),(-73,-44),(-74,-49),(-71,-54),(-67,-55),(-65,-50),(-64,-45),(-61,-40),(-58,-35),(-54,-34),(-50,-30),(-46,-26),(-42,-23),(-39,-18),(-36,-13),(-35,-8),(-36,-5),(-40,-3),(-44,-2),(-48,0),(-51,3),(-55,5),(-59,8),(-63,10),(-67,11),(-71,12),(-75,10),(-79,9)]
AFRICA = [(-17,15),(-16,20),(-14,26),(-10,30),(-6,34),(-1,35),(4,37),(9,37),(11,34),(14,32),(19,32),(24,32),(29,31),(32,31),(34,27),(36,23),(38,20),(40,16),(43,12),(47,11),(51,11),(49,6),(46,2),(42,-1),(40,-5),(39,-9),(37,-14),(35,-19),(33,-24),(30,-29),(27,-33),(22,-34),(18,-33),(16,-29),(14,-24),(13,-19),(12,-14),(13,-9),(12,-5),(9,1),(8,4),(4,6),(-1,5),(-6,5),(-11,6),(-14,9),(-17,12),(-17,15)]
EURASIA = [(-10,37),(-9,39),(-9,43),(-4,44),(-2,46),(-4,48),(-1,49),(2,51),(4,52),(7,54),(8,56),(7,58),(10,59),(6,60),(5,62),(9,64),(13,66),(18,69),(23,70),(28,71),(32,70),(36,68),(41,68),(45,68),(49,69),(54,69),(59,69),(64,69),(68,71),(73,72),(78,72),(83,73),(88,74),(93,75),(98,76),(103,77),(108,77),(113,74),(118,73),(123,73),(128,72),(133,72),(138,72),(143,72),(148,71),(153,70),(158,70),(163,69),(168,68),(173,67),(178,65),(178,63),(172,62),(166,60),(161,57),(157,52),(153,49),(149,46),(144,44),(141,40),(138,36),(135,34),(131,33),(127,35),(124,38),(121,35),(120,31),(122,28),(119,25),(114,22),(110,20),(108,16),(106,10),(104,8),(101,7),(98,9),(95,14),(93,18),(91,22),(89,22),(87,21),(85,19),(82,17),(80,14),(78,9),(76,10),(74,14),(72,19),(70,21),(67,23),(64,25),(61,25),(58,26),(56,27),(54,27),(52,25),(50,27),(49,30),(48,29),(50,26),(53,24),(55,24),(57,22),(59,21),(58,19),(55,17),(52,15),(49,14),(46,13),(43,12),(41,14),(39,19),(38,23),(36,27),(35,30),(34,31),(36,36),(33,36),(30,36),(27,37),(23,36),(20,39),(18,40),(16,40),(14,42),(12,44),(10,44),(8,44),(6,43),(3,42),(0,39),(-1,37),(-4,37),(-7,37),(-10,37)]
UK = [(-5,50),(-4,53),(-6,55),(-4,57),(-2,58),(-1,57),(0,54),(1,51),(-2,50),(-5,50)]
JAPAN = [(130,31),(132,33),(135,34),(137,35),(139,36),(140,38),(141,40),(142,42),(144,44),(145,43),(143,41),(141,39),(139,37),(136,35),(133,34),(130,32)]
AUSTRALIA = [(113,-22),(114,-28),(115,-33),(118,-35),(122,-34),(126,-32),(129,-32),(132,-32),(135,-35),(138,-35),(140,-38),(144,-38),(147,-39),(150,-37),(153,-32),(153,-27),(151,-24),(148,-20),(146,-19),(143,-15),(142,-11),(139,-14),(137,-12),(135,-15),(133,-12),(131,-13),(128,-14),(125,-15),(122,-17),(119,-20),(115,-21),(113,-22)]
MADAGASCAR = [(44,-16),(47,-15),(50,-16),(50,-19),(48,-22),(46,-25),(44,-25),(43,-22),(43,-19),(44,-16)]
NZ = [(167,-45),(169,-43),(172,-41),(174,-40),(176,-38),(178,-37),(176,-39),(174,-41),(171,-43),(168,-46),(167,-45)]
SUMATRA = [(95,5),(98,3),(101,0),(104,-3),(106,-6),(104,-6),(100,-2),(97,2),(95,5)]
BORNEO = [(109,1),(112,3),(116,5),(118,2),(117,-2),(114,-4),(110,-3),(109,1)]
JAVA = [(105,-6),(110,-7),(114,-8),(114,-9),(108,-8),(105,-7)]
NEWGUINEA = [(131,-1),(136,-2),(141,-3),(141,-8),(137,-8),(132,-6),(131,-2)]
SULAWESI = [(119,0),(121,1),(123,0),(121,-2),(120,-4),(119,-2)]

for poly in (NA, GREENLAND, SA, AFRICA, EURASIA, UK, JAPAN, AUSTRALIA,
             MADAGASCAR, NZ, SUMATRA, BORNEO, JAVA, NEWGUINEA, SULAWESI):
    pts = [project(lon, lat) for lon, lat in poly]
    d.polygon(pts, fill=LAND, outline=(201, 164, 90), width=1)

# ocean + continent labels
text(*project(-150, 28), "PACIFIC OCEAN", SERIF_I(13), OCEAN_L, anchor="ma")
text(*project(-45, -28), "ATLANTIC OCEAN", SERIF_I(13), OCEAN_L, anchor="ma")
text(*project(85, -38), "INDIAN OCEAN", SERIF_I(13), OCEAN_L, anchor="ma")
text(*project(-100, 55), "NORTH AMERICA", SANS_B(9), CREAM, anchor="ma")
text(*project(-60, -18), "SOUTH AMERICA", SANS_B(9), CREAM, anchor="ma")
text(*project(20, -2), "AFRICA", SANS_B(9), CREAM, anchor="ma")
text(*project(15, 55), "EUROPE", SANS_B(9), CREAM, anchor="ma")
text(*project(95, 52), "ASIA", SANS_B(9), CREAM, anchor="ma")
text(*project(134, -27), "AUSTRALIA", SANS_B(9), CREAM, anchor="ma")

# ================= PINS 1-12 =================
# (lon, lat, badge offset dx, dy in px; 0,0 = badge on the true point)
PINS = [
    (1,  -17, 13,   0, -14),   # Gambia
    (2,   30, 50,   0,   0),   # Kyiv
    (3,  -99, 31,   0,   0),   # Texas / Fort Hood
    (4,   62, 29,   0,   0),   # Reko Diq
    (5,  118, 26,   0,   0),   # Fujian
    (6,   47, 25,   0, -13),   # Riyadh
    (7,  110, 19,  14,  12),   # Wenchang / Tianwen-2
    (8,   77, 28,   0,   0),   # Delhi / SpiceJet
    (9,   51, 25,  16,  10),   # Doha
    (10,  34, 31,   0, -13),   # Gaza
    (11, 151, -34,  0,   0),   # Sydney
    (12, -74, 41,   0,   0),   # New York / markets
]
for n, lon, lat, dx, dy in PINS:
    px, py = project(lon, lat)
    bx, by = px + dx, py + dy
    if dx or dy:
        d.line([(px, py), (bx, by)], fill=GOLD, width=1)
        d.ellipse([px - 2, py - 2, px + 2, py + 2], fill=GOLD)
    d.ellipse([bx - 9, by - 9, bx + 9, by + 9], fill=GOLD, outline=NAVY, width=1)
    text(bx, by - 8, str(n), SANS_B(11), NAVY, anchor="ma")

# ================= 12 FEATURED STORIES =================
FEATURED = [
    ("THE GAMBIA · ELECTION", "Gambians vote as Barrow seeks a third term",
     "1.15M voters drop marbles into drums for 7 candidates; polls 08:00–17:00 GMT, result due Sunday.", "IEC · AFP"),
    ("UKRAINE · WAR", "Strikes kill 12; Kaniv dam hit as power cuts bite",
     "148 drones & missiles fired; all-day outages; truce lets crews fix Zaporizhzhia's 330 kV line.", "Reuters · IAEA"),
    ("UNITED STATES · JUSTICE", "Fort Hood shooter executed by firing squad",
     "Nidal Hasan, who killed 13 in 2009, shot at 1:17 p.m. CT — first US military execution since 1961.", "US Army · AP"),
    ("PAKISTAN · ATTACK", "Gunmen storm Reko Diq mine; 5 killed, dozens held",
     "BLF separatists seize copper-gold camp; 950 rescued, about two dozen hostages still held.", "Xinhua · BBC"),
    ("CHINA · DISASTER", "Truck fire in Fujian tunnel kills 26",
     "A tyre fire traps a bus in the 2.4 km Jikeng tunnel; driver detained; worst tunnel fire in years.", "CCTV · Reuters"),
    ("SAUDI ARABIA · DEFENCE", "Houthi missile downed over Riyadh",
     "Coalition intercepts ballistic missile and drone; Houthis also hit a pier at Farasan Port.", "Reuters"),
    ("CHINA · SPACE", "Tianwen-2 grabs rock from asteroid Kamo'oalewa",
     "Probe collects samples at 03:59 UTC — China's first asteroid sample, due home in 2027.", "CNSA"),
    ("INDIA · AVIATION", "SpiceJet halts all scheduled flights for six days",
     "Cash-strapped carrier grounds flights 5–10 Dec as fuel costs double; charters keep flying.", "PTI"),
    ("QATAR · DIPLOMACY", "24th Doha Forum opens on “Global Trust”",
     "6,750 delegates from 126 nations; Guterres, World Bank chief Banga and Gulf leaders attend.", "QNA"),
    ("GAZA · HEALTH", "Storms flood Gaza tent camps; disease spreads",
     "22,000 tents flooded; 1.4M still in tents; WHO counts 570 suspected meningitis cases.", "UN · WHO"),
    ("AUSTRALIA · WEATHER", "40°C heat brings total fire bans to Sydney",
     "El Niño heatwave grips NSW; Blue Mountains on extreme alert as the city cools to 27°C.", "BoM"),
    ("WORLD · MARKETS", "Bitcoin crashes to $42,000",
     "Lowest since 2024 as $3.8B in positions liquidate in a quantum-crypto scare.", "CoinDesk"),
]
COL_X = [20, 352, 684]
COL_W = 320
ROW_Y = [526, 602, 678, 754]
for i, (kicker, head, body, src) in enumerate(FEATURED):
    col, row = divmod(i, 4)
    x = COL_X[col]
    y = ROW_Y[row]
    n = i + 1
    d.ellipse([x, y + 1, x + 16, y + 17], fill=GOLD)
    text(x + 8, y + 2, str(n), SANS_B(11), NAVY, anchor="ma")
    text(x + 22, y + 1, kicker, SANS_B(10), GOLD)
    hl = wrap(head, SANS_B(13), COL_W - 22)
    for j, ln in enumerate(hl[:2]):
        text(x + 22, y + 14 + j * 15, ln, SANS_B(13), WHITE)
    bl = wrap(body, SANS(10.5), COL_W - 22)
    by = y + 14 + len(hl[:2]) * 15 + 2
    for j, ln in enumerate(bl[:2]):
        text(x + 22, by + j * 12, ln, SANS(10.5), CREAM)
    text(x + 22, y + 64, src, SANS_I(9), FAINT)

# ================= ALSO ON — 19 MORE =================
d.line([20, 836, 1004, 836], fill=GOLD, width=1)
spaced(20, 844, "ALSO ON SATURDAY 5 DECEMBER — 19 MORE", SANS_B(12), GOLD_LT, tracking=2)
ALSO = [
    (13, "NIGERIA", "Gunmen kill 62 in Plateau State village attacks."),
    (14, "SOUTH KOREA", "Rare winter downpour: 120 mm rain, thunder, gusts."),
    (15, "INDONESIA", "Papua riot toll 62; bodies flown home."),
    (16, "PHILIPPINES", "Senate sets 17 Dec vote on Sara Duterte."),
    (17, "VIETNAM", "Foreign investment hits $28bn, up 13.6%."),
    (18, "ARGENTINA", "Record power demand raises blackout fears."),
    (19, "BOLIVIA", "Diesel-subsidy strike hits day six nationwide."),
    (20, "VENEZUELA", "González & Machado rally at Coromoto."),
    (21, "ITALY", "Meloni keynotes Rome Atreju rally at Circus Maximus."),
    (22, "EUROPE", "16 sides play 2027 Women's World Cup deciders."),
    (23, "SPORT", "Chelsea host Liverpool; NBA Cup quarter-finals."),
    (24, "SOUTH CHINA SEA", "China fires water cannon at Philippine ship."),
    (25, "ETHIOPIA", "Abiy set to become president; term to 2039."),
    (26, "MADAGASCAR", "Court issues global warrant for ex-president."),
    (27, "USA", "Ex-Trump aide John Bolton jailed for six months."),
    (28, "UNITED KINGDOM", "King & tech chiefs set out AI principles."),
    (29, "THAILAND", "National Day honours King Bhumibol; Hanukkah night two."),
    (30, "SPACE", "SpaceX Falcon 9 NROL-132 launches from Vandenberg."),
    (31, "UNITED NATIONS", "World Soil Day; $2.8bn sought for Horn famine."),
]
for i, (n, region, line) in enumerate(ALSO):
    col = 0 if i < 10 else 1
    row = i if i < 10 else i - 10
    x = 20 if col == 0 else 524
    y = 862 + row * 10.5
    text(x, y, f"{n}", SANS_B(10), GOLD)
    text(x + 24, y, region + " — " + line, SANS(10), CREAM)

# ================= FOOTER: DATE CHECK =================
d.line([20, 966, 1004, 966], fill=GOLD, width=1)
text(20, 972, "DATE CHECK — NOT 5 DECEMBER, SO LEFT OUT:", SANS_B(11), GOLD)
dc = "F-16 lost off Hormuz (4 Dec)  ·  Sarov nuclear-site blast (4 Dec)  ·  US payrolls −6,000 (4 Dec)  ·  RBI repo 6.00% (4 Dec)  ·  Michael Caine dies (1 Dec)  ·  Kyiv mall strike (3 Dec)"
text(20, 984, dc, SANS(10), MUTED)
text(512, 997, "Every story above happened or was first reported on Saturday 5 December 2026 (any time zone). Original editorial illustration, not photographs.",
     SANS_I(9), FAINT, anchor="ma")

img.save("entry.png", optimize=True)
print("saved entry.png")
import os
print("bytes:", os.path.getsize("entry.png"), "| size:", img.size)
