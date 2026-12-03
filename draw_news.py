#!/usr/bin/env python3
"""Draw the news-image-20261203 front-page collage (1024x1024 PNG).

Editorial front page, 6 verified panels (see brief + verification-20261203-1330):
  1. Kyiv (hero)   2. Kim-Xi Beijing   3. Buffett 96
  4. Epstein bill   5. Mauritania boat  6. Estonia border
Run: python3 draw_news.py  -> writes entry.png next to this file.
Deterministic: pure PIL vector drawing, no randomness, no timestamps.
"""
from PIL import Image, ImageDraw, ImageFont
import os

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W, H = 1024, 1024
PAPER = (247, 243, 234)      # off-white newsprint
INK = (20, 20, 24)           # near-black
GREY = (70, 70, 78)
RULE = (20, 20, 24)

SERIF_B = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS_B = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

def font(path, size):
    return ImageFont.truetype(path, size)

def text_w(draw, xy, s, fnt, fill):
    draw.text(xy, s, font=fnt, fill=fill)

def tw(draw, s, fnt):
    """Width of s in fnt."""
    return draw.textlength(s, font=fnt)

def wrap(draw, text, fnt, max_w):
    """Greedy wrap into lines fitting max_w."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if tw(draw, trial, fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines

def center(draw, cx, y, s, fnt, fill):
    draw.text((cx - tw(draw, s, fnt) / 2, y), s, font=fnt, fill=fill)

def star(draw, cx, cy, r, fill, rot=-90):
    """5-point star as polygon."""
    import math
    pts = []
    for i in range(10):
        ang = math.radians(rot + i * 36)
        rr = r if i % 2 == 0 else r * 0.42
        pts.append((cx + rr * math.cos(ang), cy + rr * math.sin(ang)))
    draw.polygon(pts, fill=fill)

# ---------------------------------------------------------------- panels
def panel_frame(draw, x, y, w, h):
    draw.rectangle([x, y, x + w - 1, y + h - 1], outline=INK, width=2)

def kicker(draw, x, y, s, bg):
    """Small coloured region tag, white bold text."""
    f = font(SANS_B, 15)
    pad = 7
    w = int(tw(draw, s, f)) + pad * 2
    h = 22
    draw.rectangle([x, y, x + w, y + h], fill=bg)
    draw.text((x + pad, y + 3), s, font=f, fill=(255, 255, 255))

def headline_block(draw, x, y, w, text, size, color=INK, max_lines=3):
    """Bold wrapped headline; returns y after the last line."""
    f = font(SANS_B, size)
    lines = wrap(draw, text, f, w)[:max_lines]
    lh = int(size * 1.12)
    for ln in lines:
        draw.text((x, y), ln, font=f, fill=color)
        y += lh
    return y

def caption_line(draw, x, y, w, text, size=18, color=GREY):
    f = font(SANS, size)
    lines = wrap(draw, text, f, w)
    lh = int(size * 1.25)
    for ln in lines[:2]:
        draw.text((x, y), ln, font=f, fill=color)
        y += lh
    return y

# ------------------------------------------------------------- illustrations
def ill_kyiv(draw, x, y, w, h):
    """Night city under attack: dark sky, explosion, silhouettes, embassy."""
    draw.rectangle([x, y, x + w, y + h], fill=(26, 32, 56))
    # distant glow band
    draw.rectangle([x, y + h - 90, x + w, y + h], fill=(44, 34, 64))
    # explosion: jagged rays + concentric glow
    ex, ey = x + w * 0.62, y + h * 0.34
    import math
    for i in range(12):
        a = math.radians(i * 30)
        r1, r2 = 34, 62
        p = [(ex, ey),
             (ex + r1 * math.cos(a - 0.12), ey + r1 * math.sin(a - 0.12)),
             (ex + r2 * math.cos(a), ey + r2 * math.sin(a)),
             (ex + r1 * math.cos(a + 0.12), ey + r1 * math.sin(a + 0.12))]
        draw.polygon(p, fill=(255, 107, 53))
    draw.ellipse([ex - 52, ey - 52, ex + 52, ey + 52], fill=(255, 107, 53))
    draw.ellipse([ex - 36, ey - 36, ex + 36, ey + 36], fill=(255, 166, 43))
    draw.ellipse([ex - 20, ey - 20, ex + 20, ey + 20], fill=(255, 230, 109))
    # smoke puffs (kept inside the panel)
    for (sx, sy, sr, col) in [
            (ex - 78, ey - 46, 26, (90, 92, 110)),
            (ex - 52, ey - 62, 20, (110, 112, 130)),
            (ex + 70, ey - 50, 22, (90, 92, 110)),
            (ex + 96, ey - 28, 16, (110, 112, 130))]:
        draw.ellipse([sx - sr, sy - sr, sx + sr, sy + sr], fill=col)
    # building silhouettes with lit windows
    base = y + h
    spans = [(0, 90, 120), (96, 60, 150), (150, 110, 96), (262, 70, 168),
             (336, 120, 110), (458, 84, 150), (546, 60, 120)]
    for (bx, bw, bh) in spans:
        draw.rectangle([x + bx, base - bh, x + bx + bw, base], fill=(16, 19, 34))
        for wy in range(base - bh + 12, base - 12, 22):
            for wx in range(x + bx + 10, x + bx + bw - 8, 24):
                if (wx * 7 + wy * 13) % 5 < 2:
                    draw.rectangle([wx, wy, wx + 5, wy + 7], fill=(255, 209, 102))
    # embassy: lighter building + German flag (black-red-gold)
    fx, fy = x + w - 118, base - 132
    draw.rectangle([fx, fy, fx + 96, base], fill=(38, 44, 72))
    draw.rectangle([fx + 44, fy - 34, fx + 48, fy], fill=(200, 200, 200))
    for i, c in enumerate([(0, 0, 0), (221, 0, 0), (255, 206, 0)]):
        draw.rectangle([fx + 48, fy - 34 + i * 8, fx + 86, fy - 26 + i * 8], fill=c)

def ill_kimxi(draw, x, y, w, h):
    """Two flags + two leader silhouettes facing each other on red."""
    draw.rectangle([x, y, x + w, y + h], fill=(222, 41, 16))
    # gold star top-centre
    star(draw, x + w // 2, y + 16, 12, (255, 222, 0))
    # two leader heads facing inward (simple silhouettes)
    for (hx, skin, hair) in [(x + 96, (255, 235, 200), (20, 20, 24)),
                             (x + w - 96, (230, 210, 180), (20, 20, 24))]:
        draw.ellipse([hx - 20, y + 22, hx + 20, y + 60], fill=skin)
        draw.pieslice([hx - 20, y + 22, hx + 20, y + 60], start=180, end=360,
                      fill=hair)
        draw.polygon([(hx - 26, y + 62), (hx - 14, y + 52), (hx + 14, y + 52),
                      (hx + 26, y + 62)], fill=(245, 245, 240))
    # small handshake mark between them
    cx = x + w // 2
    draw.ellipse([cx - 12, y + 44, cx + 12, y + 66], fill=(255, 222, 0))
    draw.line([(cx - 12, y + 55), (cx + 12, y + 55)], fill=(222, 41, 16), width=3)
    # China flag
    fx, fy, fw, fh = x + 28, y + h - 74, 120, 66
    draw.rectangle([fx, fy, fx + fw, fy + fh], fill=(222, 41, 16), outline=(255, 255, 255), width=2)
    star(draw, fx + 24, fy + 22, 13, (255, 222, 0))
    for (sx, sy) in [(52, 14), (62, 26), (52, 40), (40, 32)]:
        star(draw, fx + sx, fy + sy, 6, (255, 222, 0))
    # North Korea flag
    gx, gy, gw, gh = x + w - 148, y + h - 74, 120, 66
    draw.rectangle([gx, gy, gx + gw, gy + 10], fill=(0, 60, 140))
    draw.rectangle([gx, gy + 10, gx + gw, gy + 16], fill=(255, 255, 255))
    draw.rectangle([gx, gy + 16, gx + gw, gy + 50], fill=(220, 20, 30))
    draw.rectangle([gx, gy + 50, gx + gw, gy + 56], fill=(255, 255, 255))
    draw.rectangle([gx, gy + 56, gx + gw, gy + 66], fill=(0, 60, 140))
    draw.ellipse([gx + 44, gy + 18, gx + 76, gy + 48], fill=(255, 255, 255))
    star(draw, gx + 60, gy + 33, 11, (220, 20, 30))

def ill_buffett(draw, x, y, w, h):
    """Portrait silhouette + rising chart on deep green (fits a short panel)."""
    draw.rectangle([x, y, x + w, y + h], fill=(18, 66, 38))
    # rising chart line (behind the head, near the top)
    pts = [(x + 14, y + 26), (x + 90, y + 16), (x + 160, y + 22),
           (x + 240, y + 10), (x + w - 14, y + 18)]
    draw.line(pts, fill=(255, 209, 102), width=4)
    for (px, py) in pts:
        draw.ellipse([px - 4, py - 4, px + 4, py + 4], fill=(255, 209, 102))
    # suit (short, bottom of the illustration)
    cx = x + w // 2
    draw.polygon([(cx - 62, y + h), (cx - 44, y + 62), (cx + 44, y + 62),
                  (cx + 62, y + h)], fill=(24, 32, 48))
    draw.polygon([(cx - 11, y + 62), (cx, y + 76), (cx + 11, y + 62),
                  (cx, y + 54)], fill=(255, 255, 255))
    # head (compact: fits above the suit)
    draw.ellipse([cx - 26, y + 12, cx + 26, y + 60], fill=(232, 185, 138))
    # glasses
    draw.ellipse([cx - 22, y + 32, cx - 5, y + 48], outline=(20, 20, 24), width=2)
    draw.ellipse([cx + 5, y + 32, cx + 22, y + 48], outline=(20, 20, 24), width=2)
    draw.line([(cx - 5, y + 40), (cx + 5, y + 40)], fill=(20, 20, 24), width=2)
    # grey hair at the sides
    draw.arc([cx - 26, y + 12, cx + 26, y + 60], start=200, end=340,
             fill=(200, 200, 200), width=4)
    # "BRK" tag
    f = font(SANS_B, 16)
    draw.rectangle([x + w - 62, y + 10, x + w - 10, y + 34], fill=(255, 209, 102))
    draw.text((x + w - 54, y + 13), "BRK", font=f, fill=(18, 66, 38))

def ill_epstein(draw, x, y, w, h):
    """US Capitol dome + sealed document on pale blue (dome joined to base)."""
    draw.rectangle([x, y, x + w, y + h], fill=(219, 234, 254))
    cx = x + w // 2
    base = y + h
    # dome: top half of an ellipse; its flat base sits at dome_base_y
    dome_top = y + 12
    dome_base_y = y + 118
    draw.pieslice([cx - 62, dome_top, cx + 62, dome_base_y * 2 - dome_top],
                  start=180, end=360, fill=(250, 250, 246))
    # drum directly under the dome (no gap)
    draw.rectangle([cx - 62, dome_base_y, cx + 62, dome_base_y + 12],
                   fill=(245, 245, 240))
    draw.line([(cx, dome_top), (cx, dome_top - 12)], fill=(180, 180, 170), width=4)
    draw.ellipse([cx - 5, dome_top - 18, cx + 5, dome_top - 8], fill=(180, 180, 170))
    # entablature + columns + base (anchored to the bottom)
    draw.rectangle([cx - 118, dome_base_y + 12, cx + 118, dome_base_y + 24],
                   fill=(245, 245, 240))
    for i in range(6):
        colx = cx - 100 + i * 40
        draw.rectangle([colx, dome_base_y + 24, colx + 14, base - 96],
                       fill=(250, 250, 246))
    draw.rectangle([cx - 120, base - 96, cx + 120, base - 60], fill=(245, 245, 240))
    draw.rectangle([cx - 132, base - 60, cx + 132, base - 44], fill=(230, 230, 224))
    # document strip with seal (bottom)
    dx, dy = x + 22, base - 40
    draw.rectangle([dx, dy, dx + w - 44, dy + 30], fill=(255, 255, 255), outline=(150, 150, 150), width=1)
    for i in range(3):
        draw.line([(dx + 12, dy + 9 + i * 8), (dx + w - 96, dy + 9 + i * 8)],
                  fill=(150, 150, 150), width=2)
    draw.ellipse([dx + w - 74, dy + 4, dx + w - 50, dy + 26], fill=(178, 34, 34))
    draw.ellipse([dx + w - 68, dy + 10, dx + w - 56, dy + 20], outline=(255, 255, 255), width=2)

def ill_mauritania(draw, x, y, w, h):
    """Small boat on a dark sea at night."""
    draw.rectangle([x, y, x + w, y + h], fill=(10, 30, 66))
    # stars
    for (sx, sy) in [(30, 26), (90, 14), (150, 34), (210, 18), (270, 30),
                     (60, 52), (180, 58), (240, 48), (300, 20)]:
        draw.ellipse([x + sx - 2, y + sy - 2, x + sx + 2, y + sy + 2], fill=(255, 255, 255))
    # moon
    draw.ellipse([x + w - 58, y + 16, x + w - 22, y + 52], fill=(240, 230, 190))
    # sea: layered waves
    sea_y = y + h * 0.52
    draw.rectangle([x, sea_y, x + w, y + h], fill=(14, 58, 110))
    for k, (wy, col) in enumerate([(0.60, (90, 140, 200)), (0.72, (70, 120, 185)),
                                   (0.84, (50, 100, 165)), (0.94, (36, 84, 148))]):
        yy = y + h * wy
        pts = []
        for px in range(0, w + 16, 16):
            import math
            pts.append((x + px, yy + 7 * math.sin((px + k * 40) * 0.045)))
        draw.line(pts, fill=col, width=4)
    # boat (tilted hull + mast + small sail)
    bx, by = x + w * 0.42, y + h * 0.56
    draw.polygon([(bx - 78, by + 6), (bx + 84, by - 8), (bx + 62, by + 30),
                  (bx - 52, by + 38)], fill=(122, 74, 38))
    draw.polygon([(bx - 78, by + 6), (bx + 84, by - 8), (bx + 84, by + 2),
                  (bx - 78, by + 16)], fill=(146, 94, 52))
    draw.line([(bx + 6, by - 6), (bx - 6, by - 92)], fill=(90, 56, 28), width=5)
    draw.polygon([(bx - 2, by - 88), (bx + 52, by - 30), (bx - 2, by - 26)],
                 fill=(240, 235, 220))
    # life ring
    rx, ry = x + w - 66, y + h - 62
    draw.ellipse([rx - 24, ry - 24, rx + 24, ry + 24], fill=(255, 107, 53))
    draw.ellipse([rx - 12, ry - 12, rx + 12, ry + 12], fill=(14, 58, 110))
    draw.rectangle([rx - 24, ry - 5, rx - 12, ry + 5], fill=(255, 255, 255))
    draw.rectangle([rx + 12, ry - 5, rx + 24, ry + 5], fill=(255, 255, 255))

def ill_estonia(draw, x, y, w, h):
    """Border barrier: concrete blocks + barbed wire + flag."""
    draw.rectangle([x, y, x + w, y + h], fill=(232, 232, 224))
    # sky band
    draw.rectangle([x, y, x + w, y + 70], fill=(186, 214, 235))
    # Estonian flag on a pole, left
    px, py = x + 30, y + 26
    draw.line([(px, py), (px, py + 96)], fill=(60, 60, 60), width=4)
    for i, c in enumerate([(0, 114, 206), (0, 0, 0), (255, 255, 255)]):
        draw.rectangle([px + 4, py + i * 13, px + 76, py + 13 + i * 13], fill=c)
    # barbed-wire fence: two posts + zigzag
    fx0, fx1, fy0, fy1 = x + 20, x + w - 20, y + 96, y + h - 118
    for postx in (fx0 + 8, x + w // 2, fx1 - 8):
        draw.rectangle([postx - 4, fy0, postx + 4, fy1], fill=(70, 70, 70))
    draw.line([(fx0, fy0 + 8), (fx1, fy0 + 8)], fill=(70, 70, 70), width=3)
    draw.line([(fx0, fy1 - 8), (fx1, fy1 - 8)], fill=(70, 70, 70), width=3)
    zig = []
    for i in range(13):
        zx = fx0 + i * (w - 40) / 12
        zy = fy0 + 26 if i % 2 == 0 else fy1 - 26
        zig.append((zx, zy))
    draw.line(zig, fill=(90, 90, 90), width=3)
    # prohibition sign
    sx, sy = x + w - 62, y + 22
    draw.ellipse([sx - 26, sy - 26, sx + 26, sy + 26], fill=(200, 30, 30))
    draw.ellipse([sx - 18, sy - 18, sx + 18, sy + 18], fill=(255, 255, 255))
    draw.rectangle([sx - 18, sy - 4, sx + 18, sy + 4], fill=(200, 30, 30))
    # concrete blocks row
    by = y + h - 96
    for i in range(4):
        bx = x + 16 + i * (w - 32) // 4
        bw = (w - 32) // 4 - 8
        draw.rectangle([bx, by, bx + bw, by + 62], fill=(156, 163, 175))
        draw.rectangle([bx, by, bx + bw, by + 10], fill=(180, 186, 196))
        draw.rectangle([bx + 8, by + 26, bx + bw - 8, by + 32], fill=(120, 126, 138))
    # ground shadow
    draw.rectangle([x, y + h - 34, x + w, y + h], fill=(120, 124, 110))

# ------------------------------------------------------------------- build
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # ---- masthead
    d.line([(0, 0), (W, 0)], fill=RULE, width=6)
    center(d, W // 2, 10, "THE WORLD", font(SERIF_B, 66), INK)
    d.line([(24, 86), (W - 24, 86)], fill=RULE, width=2)
    center(d, W // 2, 92, "T H U R S D A Y   3   D E C E M B E R   2 0 2 6",
           font(SANS_B, 22), INK)
    d.line([(0, 122), (W, 122)], fill=RULE, width=4)

    # ---- layout constants
    # hero Kyiv
    K = (8, 132, 632, 396)
    # right column
    KX = (648, 132, 368, 192)
    BF = (648, 332, 368, 196)
    # bottom row
    EP = (8, 536, 328, 480)
    MR = (344, 536, 328, 480)
    ES = (680, 536, 336, 480)

    def panel(box, ill, ill_h, kicker_text, kicker_col, headline, headline_size,
              caption, caption_size=18, caption2=None):
        x, y, w, h = box
        panel_frame(d, x, y, w, h)
        ill(d, x + 2, y + 2, w - 4, ill_h)
        kicker(d, x + 10, y + 10, kicker_text, kicker_col)
        ty = y + ill_h + 14
        ty = headline_block(d, x + 12, ty, w - 24, headline, headline_size)
        ty = caption_line(d, x + 12, ty + 6, w - 24, caption, caption_size)
        if caption2:
            caption_line(d, x + 12, ty + 2, w - 24, caption2, caption_size)

    panel(K, ill_kyiv, 216, "UKRAINE", (192, 57, 43),
          "KYIV STRUCK AGAIN — 25+ KILLED ACROSS UKRAINE", 33,
          "German embassy damaged in overnight strikes", 19)
    panel(KX, ill_kimxi, 96, "ASIA", (176, 58, 46),
          "KIM ENDS BEIJING VISIT", 25,
          "Meets Xi, then heads home", 17)
    panel(BF, ill_buffett, 96, "BUSINESS", (18, 66, 38),
          "BUFFETT DIES, 96", 27,
          "Berkshire Hathaway founder", 17)
    panel(EP, ill_epstein, 310, "USA", (31, 58, 95),
          "EPSTEIN FILES BILL TO TRUMP", 27,
          "Senate unanimous; House 419-4", 18,
          "Now awaits Trump's signature")
    panel(MR, ill_mauritania, 310, "AFRICA", (30, 132, 73),
          "BOAT SINKS OFF MAURITANIA", 27,
          "100+ feared dead; ~300 aboard", 18,
          "Boat ran out of food and water")
    panel(ES, ill_estonia, 310, "EUROPE", (36, 113, 163),
          "ESTONIA SEALS BORDER", 27,
          "All crossings shut vs Russia", 18,
          "Concrete blocks and barbed wire")

    # ---- footer strip
    d.line([(0, H - 2), (W, H - 2)], fill=RULE, width=4)
    img.save(OUT, "PNG", optimize=True)
    print("wrote", OUT, os.path.getsize(OUT), "bytes")

if __name__ == "__main__":
    main()
