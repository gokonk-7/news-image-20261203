# render.py — draws entry.png for the make.fun news-image-20261203 entry.
# Run: python3 render.py   (writes entry.png next to this file)
# Deterministic: fixed layout, fixed text, no randomness, no network.
# Requires Pillow + the Noto fonts only for this local render; the entry
# program (main.py) is stdlib-only and just copies the finished entry.png.

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024

SERIF_B = "/usr/share/fonts/truetype/noto/NotoSerif-Bold.ttf"
SERIF = "/usr/share/fonts/truetype/noto/NotoSerif-Regular.ttf"
SANS_B = "/usr/share/fonts/truetype/noto/NotoSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/noto/NotoSans-Regular.ttf"
SANS_BLACK = "/usr/share/fonts/truetype/noto/NotoSans-Black.ttf"

PAPER = (248, 244, 236)
INK = (25, 25, 25)
RED = (176, 30, 30)
RED_DARK = (140, 20, 20)
RULE = (200, 192, 172)
CARD = (255, 255, 255)
GREY = (90, 86, 76)
NAVY = (31, 58, 95)
TEAL = (14, 107, 107)
GOLD = (176, 138, 30)
BLUE = (24, 68, 120)
GREEN = (30, 77, 59)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(d, text, f, max_w):
    """Greedy word wrap; returns a list of lines that fit max_w."""
    lines, cur = [], ""
    for word in text.split():
        trial = (cur + " " + word).strip()
        if d.textlength(trial, font=f) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def draw_wrapped(d, x, y, text, f, max_w, fill, leading=None):
    """Draw wrapped text; returns the y just below the last line."""
    leading = leading or int(f.size * 1.22)
    for line in wrap(d, text, f, max_w):
        d.text((x, y), line, font=f, fill=fill)
        y += leading
    return y


def spaced_text(d, cx, y, text, f, fill, tracking=3):
    """Draw centred, letter-spaced capitals; returns width used."""
    widths = [d.textlength(ch, font=f) for ch in text]
    total = sum(widths) + tracking * (len(text) - 1)
    x = cx - total / 2
    for ch, w in zip(text, widths):
        d.text((x, y), ch, font=f, fill=fill)
        x += w + tracking
    return total


def star(d, cx, cy, r_out, r_in, points=5, fill=(255, 215, 0)):
    import math
    pts = []
    for i in range(points * 2):
        r = r_out if i % 2 == 0 else r_in
        a = -math.pi / 2 + i * math.pi / points
        pts.append((cx + r * math.cos(a), cy + r * math.sin(a)))
    d.polygon(pts, fill=fill)


# ---------------------------------------------------------------- icons

def icon_train(d, x, y, w, h):
    """Armoured train under the flags of China and North Korea."""
    d.rectangle([x, y, x + w, y + h], fill=(158, 27, 27))
    # ground
    d.rectangle([x, y + h - 34, x + w, y + h], fill=(110, 16, 16))
    # flag poles
    d.line([x + 62, y + 22, x + 62, y + 78], fill=(240, 230, 210), width=4)
    d.line([x + w - 62, y + 22, x + w - 62, y + 78], fill=(240, 230, 210), width=4)
    # China flag
    d.rectangle([x + 66, y + 22, x + 122, y + 54], fill=(222, 41, 16))
    star(d, x + 80, y + 38, 9, 4, fill=(255, 222, 0))
    for sx, sy in ((98, 30), (106, 38), (98, 46), (106, 30)):
        star(d, x + sx, y + sy, 3, 1.4, fill=(255, 222, 0))
    # North Korea flag
    fx, fy = x + w - 122, y + 22
    d.rectangle([fx, fy, fx + 56, fy + 32], fill=(255, 255, 255))
    d.rectangle([fx, fy + 6, fx + 56, fy + 26], fill=(210, 20, 30))
    d.rectangle([fx, fy + 12, fx + 56, fy + 20], fill=(20, 60, 160))
    d.ellipse([fx + 20, fy + 10, fx + 36, fy + 22], fill=(255, 255, 255))
    star(d, fx + 28, fy + 16, 5, 2.2, fill=(210, 20, 30))
    # train body
    tx, ty, tw, th = x + 18, y + h - 96, w - 36, 58
    d.rectangle([tx, ty, tx + tw, ty + th], fill=(38, 38, 44))
    d.rectangle([tx, ty, tx + tw, ty + 8], fill=(70, 70, 78))
    for i in range(5):
        wx = tx + 16 + i * 52
        d.rectangle([wx, ty + 16, wx + 34, ty + 40], fill=(250, 220, 130))
    # front light + gold star
    d.ellipse([tx + tw - 22, ty + 44, tx + tw - 8, ty + 58], fill=(255, 240, 160))
    star(d, tx + 26, ty + 50, 7, 3, fill=(255, 222, 0))
    # wheels + rails
    for i in range(4):
        cx = tx + 34 + i * 72
        d.ellipse([cx - 11, ty + th - 2, cx + 11, ty + th + 20], fill=(20, 20, 22))
    d.line([x + 8, ty + th + 22, x + w - 8, ty + th + 22], fill=(220, 210, 190), width=3)


def icon_kyiv(d, x, y, w, h):
    """Kyiv skyline at night with an explosion over the opera house."""
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    # moon
    d.ellipse([x + w - 34, y + 14, x + w - 12, y + 36], fill=(240, 230, 190))
    # explosion starburst
    star(d, x + 52, y + 52, 30, 12, points=8, fill=(255, 170, 30))
    star(d, x + 52, y + 52, 16, 7, points=8, fill=(255, 230, 120))
    # skyline
    base = y + h
    for bx, bw, bh in ((0, 26, 62), (30, 20, 88), (54, 30, 54), (88, 22, 96),
                       (114, 26, 66)):
        d.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(16, 30, 52))
    # domed building (opera house)
    d.rectangle([x + 88, base - 96, x + 110, base - 40], fill=(16, 30, 52))
    d.pieslice([x + 84, base - 118, x + 114, base - 88], 180, 360, fill=(200, 160, 60))
    # lit windows
    for wx, wy in ((8, 60), (36, 40), (62, 76), (94, 60), (120, 84), (16, 100)):
        d.rectangle([x + wx, base - wy, x + wx + 6, base - wy + 8], fill=(255, 210, 110))


def icon_buffett(d, x, y, w, h):
    """Gold 'B' monogram over a rising chart."""
    d.rectangle([x, y, x + w, y + h], fill=(34, 34, 34))
    # gold monogram disc
    d.ellipse([x + w / 2 - 52, y + 26, x + w / 2 + 52, y + 130], fill=(196, 152, 40))
    d.ellipse([x + w / 2 - 44, y + 34, x + w / 2 + 44, y + 122],
              outline=(255, 230, 150), width=3)
    bf = font(SERIF_B, 74)
    t = "B"
    tw = d.textlength(t, font=bf)
    d.text((x + w / 2 - tw / 2, y + 34), t, font=bf, fill=(255, 248, 220))
    d.text((x + 14, y + h - 26), "1930 – 2026", font=font(SANS_B, 17), fill=(220, 220, 210))


def icon_climate(d, x, y, w, h):
    """Thermometer past the 2°C mark."""
    d.rectangle([x, y, x + w, y + h], fill=TEAL)
    # thermometer tube
    d.rounded_rectangle([x + 58, y + 14, x + 92, y + 92], radius=14,
                        fill=(255, 255, 255))
    d.rounded_rectangle([x + 66, y + 30, x + 84, y + 84], radius=8,
                        fill=(220, 60, 50))
    d.ellipse([x + 48, y + 82, x + 102, y + 128], fill=(255, 255, 255))
    d.ellipse([x + 58, y + 92, x + 92, y + 118], fill=(220, 60, 50))
    # tick marks
    for ty in (y + 34, y + 58, y + 82):
        d.line([x + 100, ty, x + 114, ty], fill=(255, 255, 255), width=4)
    f = font(SANS_BLACK, 32)
    t = "+2°C"
    tw = d.textlength(t, font=f)
    d.text((x + w / 2 - tw / 2, y + h - 42), t, font=f, fill=(255, 255, 255))


def icon_boat(d, x, y, w, h):
    """Small boat on rough waves."""
    d.rectangle([x, y, x + w, y + h], fill=BLUE)
    # sun / moon
    d.ellipse([x + w - 36, y + 14, x + w - 14, y + 36], fill=(250, 220, 130))
    # waves
    for wy in (y + h - 58, y + h - 34, y + h - 12):
        for wx in range(0, w, 36):
            d.arc([x + wx, wy, x + wx + 36, wy + 26], 180, 360,
                  fill=(255, 255, 255), width=4)
    # hull + sail
    d.polygon([(x + 28, y + 108), (x + 122, y + 108), (x + 108, y + 132),
               (x + 42, y + 132)], fill=(240, 235, 220))
    d.line([x + 75, y + 34, x + 75, y + 108], fill=(240, 235, 220), width=5)
    d.polygon([(x + 79, y + 40), (x + 79, y + 102), (x + 122, y + 102)],
              fill=(255, 255, 255))
    d.polygon([(x + 71, y + 52), (x + 71, y + 102), (x + 40, y + 102)],
              fill=(200, 215, 235))


def icon_parliament(d, x, y, w, h):
    """Parliament dome and columns, gold on navy."""
    d.rectangle([x, y, x + w, y + h], fill=NAVY)
    cx = x + w / 2
    d.pieslice([cx - 26, y + 12, cx + 26, y + 52], 180, 360, fill=(200, 160, 60))
    d.rectangle([cx - 30, y + 30, cx + 30, y + 38], fill=(200, 160, 60))
    for i in range(-2, 3):
        d.rectangle([cx + i * 13 - 3, y + 42, cx + i * 13 + 3, y + h - 12],
                    fill=(240, 235, 220))
    d.rectangle([x + 8, y + h - 12, x + w - 8, y + h - 6], fill=(200, 160, 60))


# ---------------------------------------------------------------- page

def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead -------------------------------------------------
    d.line([28, 26, W - 28, 26], fill=INK, width=3)
    title_f = font(SERIF_B, 62)
    d.text((W / 2 - d.textlength("THE WORLD IN ONE DAY", font=title_f) / 2, 34),
           "THE WORLD IN ONE DAY", font=title_f, fill=INK)
    spaced_text(d, W / 2, 112, "ONE DAY  ·  ONE PLANET  ·  ONE PAGE",
                font(SANS_B, 17), GREY, tracking=4)
    # date bar
    d.rectangle([28, 140, W - 28, 192], fill=RED)
    date_f = font(SANS_BLACK, 36)
    date_t = "THURSDAY, 3 DECEMBER 2026"
    d.text((W / 2 - d.textlength(date_t, font=date_f) / 2, 148),
           date_t, font=date_f, fill=(255, 255, 255))

    # ---- lead story: Kim's state visit ---------------------------
    lx, ly, lw, lh = 28, 206, 968, 230
    d.rectangle([lx, ly, lx + lw, ly + lh], fill=CARD, outline=RULE, width=1)
    d.line([lx, ly, lx + lw, ly], fill=RED, width=5)
    tx = lx + 24
    d.text((tx, ly + 16), "DIPLOMACY  ·  CHINA", font=font(SANS_B, 20), fill=RED)
    draw_wrapped(d, tx, ly + 44, "KIM WRAPS UP FIRST STATE VISIT TO CHINA",
                 font(SERIF_B, 40), 600, INK, leading=46)
    draw_wrapped(d, tx, ly + 142,
                 "Three days of red-carpet welcome, talks and tea with "
                 "Xi Jinping end today in Tianjin, as Beijing and "
                 "Pyongyang pledge closer ties.",
                 font(SANS, 22), 600, (60, 58, 52), leading=27)
    icon_train(d, lx + 656, ly + 20, 288, 190)

    # ---- 2x2 grid -------------------------------------------------
    cards = [
        ("WAR IN UKRAINE", "24 KILLED AS STRIKES HIT KYIV",
         "Russian drones hit the capital's historic centre; the German "
         "embassy is damaged.", icon_kyiv),
        ("OBITUARY", "WORLD MOURNS 'ORACLE OF OMAHA'",
         "Warren Buffett dies at 96. Tributes pour in for the investor "
         "who built Berkshire Hathaway.", icon_buffett),
        ("CLIMATE", "NOVEMBER: FIRST MONTH PAST 2°C",
         "Copernicus: November averaged 2.05°C above pre-industrial "
         "levels — a first.", icon_climate),
        ("MIGRATION", "224 DIE AS BOAT CAPSIZES",
         "A boat from Senegal to the Canary Islands sinks off "
         "Mauritania; 171 of 395 aboard survive.", icon_boat),
    ]
    gx, gy = 28, 450
    cw, ch, gap = 476, 196, 16
    for i, (kicker, headline, body, icon) in enumerate(cards):
        cx = gx + (i % 2) * (cw + gap)
        cy = gy + (i // 2) * (ch + gap)
        d.rectangle([cx, cy, cx + cw, cy + ch], fill=CARD, outline=RULE, width=1)
        icon(d, cx + 10, cy + 10, 140, ch - 20)
        tx = cx + 164
        d.text((tx, cy + 14), kicker, font=font(SANS_B, 18), fill=RED)
        draw_wrapped(d, tx, cy + 40, headline, font(SANS_B, 29),
                     cw - 178, INK, leading=33)
        # body starts below the (up to) two-line headline
        nlines = len(wrap(d, headline, font(SANS_B, 29), cw - 178))
        by = cy + 40 + nlines * 33 + 6
        draw_wrapped(d, tx, by, body, font(SANS, 18), cw - 178,
                     (60, 58, 52), leading=23)

    # ---- India band ----------------------------------------------
    ix, iy, iw, ih = 28, 872, 968, 80
    d.rectangle([ix, iy, ix + iw, iy + ih], fill=CARD, outline=RULE, width=1)
    icon_parliament(d, ix + 10, iy + 10, 64, 60)
    tx = ix + 90
    d.text((tx, iy + 8), "INDIA  ·  VOTE TODAY", font=font(SANS_B, 18), fill=RED)
    d.text((tx, iy + 30), "INDIA'S UPPER HOUSE VOTES ON A BIGGER PARLIAMENT",
           font=font(SANS_B, 26), fill=INK)
    d.text((tx, iy + 58), "Rajya Sabha decides the bill to expand the Lok Sabha to 850 "
           "seats and reserve a third of seats for women.",
           font=font(SANS, 17), fill=(60, 58, 52))

    # ---- and in brief --------------------------------------------
    by = 962
    d.line([28, by, W - 28, by], fill=RULE, width=1)
    d.text((28, by + 10), "AND IN BRIEF", font=font(SANS_B, 18), fill=RED)
    brief = ("Pantone: 'Aqua Splash' is 2027's colour  ·  Oxford word: "
             "'slopaganda'  ·  LA wildlife crossing opens")
    d.text((28, by + 36), brief, font=font(SANS, 16), fill=(60, 58, 52))

    img.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
