#!/usr/bin/env python3
"""Draw the 28 November 2026 world-news front page, 1024x1024.

Hand-written for the news-image-20261128 bounty. Everything here is drawn
with PIL primitives: a newspaper masthead, six story tiles (each with its own
small illustrated scene, a headline and a two-line summary), and a footer
naming the sources. Output is a JPEG saved as entry.png (JPEG bytes under
that name are allowed by the kit's RULES.txt).
"""
import textwrap
from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "entry.png"

BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
REG = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"

INK = (18, 22, 32)
PAPER = (250, 246, 236)
NAVY = (16, 32, 64)
RED = (178, 34, 34)
GOLD = (201, 162, 39)
GREY = (88, 92, 102)
WHITE = (255, 255, 255)
CARD = (255, 255, 255)


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, width):
    """Greedy word wrap returning a list of lines that fit `width` px."""
    lines = []
    for para in text.split("\n"):
        words = para.split()
        cur = ""
        for w in words:
            trial = (cur + " " + w).strip()
            if draw.textlength(trial, font=fnt) <= width:
                cur = trial
            else:
                if cur:
                    lines.append(cur)
                cur = w
        if cur:
            lines.append(cur)
    return lines


def scene_kunar(d, x, y, w, h):
    # Dusk sky, mountain ridge, schoolhouse, smoke plume.
    d.rectangle([x, y, x + w, y + h], fill=(58, 52, 66))
    d.polygon([(x, y + h), (x + w * 0.30, y + h * 0.28), (x + w * 0.55, y + h)],
              fill=(38, 34, 48))
    d.polygon([(x + w * 0.45, y + h), (x + w * 0.72, y + h * 0.18),
               (x + w, y + h)], fill=(30, 27, 40))
    # schoolhouse
    bx, by, bw, bh = x + w * 0.12, y + h * 0.62, w * 0.34, h * 0.38
    d.rectangle([bx, by, bx + bw, by + bh], fill=(214, 196, 160))
    d.polygon([(bx - 8, by), (bx + bw / 2, by - h * 0.16), (bx + bw + 8, by)],
              fill=(150, 52, 44))
    d.rectangle([bx + bw * 0.42, by + bh * 0.55, bx + bw * 0.58, by + bh],
                fill=(70, 48, 36))
    for i in range(3):
        d.rectangle([bx + 8 + i * bw * 0.30, by + 8, bx + 8 + i * bw * 0.30 + 14,
                     by + 24], fill=(240, 220, 120))
    # smoke plume rising from behind the roof: a column of puffs
    cx, cy = x + w * 0.62, y + h * 0.30
    for ox, oy, r, a in [(0, 0, 24, 150), (14, -14, 18, 170),
                         (-12, -22, 14, 185), (4, -34, 11, 200),
                         (-30, 26, 16, 120), (26, 22, 13, 130)]:
        d.ellipse([cx + ox - r, cy + oy - r, cx + ox + r, cy + oy + r],
                  fill=(a, a, a))
    # scattered debris dots
    for dx, dy in [(0.55, 0.85), (0.75, 0.78), (0.85, 0.88), (0.40, 0.92)]:
        d.ellipse([x + w * dx - 3, y + h * dy - 3, x + w * dx + 3,
                   y + h * dy + 3], fill=(230, 200, 140))


def scene_drones(d, x, y, w, h):
    # Night sky, stars, drone silhouettes, searchlights, skyline.
    d.rectangle([x, y, x + w, y + h], fill=(10, 14, 34))
    import random
    rng = random.Random(28)
    for _ in range(40):
        sx, sy = x + rng.random() * w, y + rng.random() * h * 0.55
        r = 1 if rng.random() < 0.8 else 2
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(230, 230, 255))
    # searchlight beams
    for bx0, ang in [(0.15, -0.5), (0.85, 0.5)]:
        px = x + w * bx0
        d.polygon([(px, y + h), (px + w * ang * 0.35, y + h * 0.15),
                   (px + w * ang * 0.35 + 26, y + h * 0.15)],
                  fill=(90, 100, 140))
    # skyline
    for i, bh in enumerate([0.30, 0.45, 0.25, 0.55, 0.35, 0.48]):
        bx0 = x + i * w / 6
        d.rectangle([bx0 + 4, y + h * (1 - bh), bx0 + w / 6 - 4, y + h],
                    fill=(22, 28, 52))
        for wy in range(3):
            d.rectangle([bx0 + 12, y + h * (1 - bh) + 10 + wy * 16,
                         bx0 + 22, y + h * (1 - bh) + 20 + wy * 16],
                        fill=(250, 200, 90))
    # drones: small crosses with red lights
    for dx, dy in [(0.25, 0.25), (0.55, 0.15), (0.78, 0.32), (0.42, 0.38)]:
        cx, cy = x + w * dx, y + h * dy
        d.line([cx - 14, cy, cx + 14, cy], fill=(200, 200, 220), width=3)
        d.line([cx, cy - 8, cx, cy + 8], fill=(200, 200, 220), width=3)
        d.ellipse([cx - 3, cy - 3, cx + 3, cy + 3], fill=(255, 60, 60))


def scene_taiwan(d, x, y, w, h):
    # Sky, ballot box, ballot slip, sun emblem, plane silhouette.
    d.rectangle([x, y, x + w, y + h], fill=(176, 208, 232))
    d.ellipse([x + w * 0.72, y + h * 0.10, x + w * 0.72 + 54,
               y + h * 0.10 + 54], fill=(240, 240, 240))
    # sun emblem (white sun on blue disc)
    cx, cy, r = x + w * 0.82, y + h * 0.28, 26
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(0, 44, 120))
    for k in range(12):
        import math
        a = k * math.pi / 6
        d.line([cx + 8 * math.cos(a), cy + 8 * math.sin(a),
                cx + 20 * math.cos(a), cy + 20 * math.sin(a)],
               fill=(255, 255, 255), width=2)
    d.ellipse([cx - 6, cy - 6, cx + 6, cy + 6], fill=(255, 255, 255))
    # plane silhouette
    px, py = x + w * 0.10, y + h * 0.16
    d.polygon([(px, py), (px + 90, py + 10), (px, py + 18), (px + 12, py + 8)],
              fill=(60, 64, 72))
    d.polygon([(px + 30, py + 4), (px + 44, py - 12), (px + 52, py + 4)],
              fill=(60, 64, 72))
    # ballot box
    bx, by, bw, bh = x + w * 0.30, y + h * 0.52, w * 0.40, h * 0.42
    d.rectangle([bx, by, bx + bw, by + bh], fill=(178, 34, 34))
    d.rectangle([bx, by, bx + bw, by + 14], fill=(120, 20, 20))
    d.rectangle([bx + bw * 0.35, by + 3, bx + bw * 0.65, by + 11],
                fill=(40, 40, 40))
    # ballot slip going in
    d.polygon([(bx + bw * 0.42, by - 34), (bx + bw * 0.62, by - 34),
               (bx + bw * 0.58, by + 2), (bx + bw * 0.46, by + 2)],
              fill=(255, 255, 255), outline=(40, 40, 40))
    d.line([bx + bw * 0.47, by - 22, bx + bw * 0.57, by - 22],
           fill=(40, 40, 40), width=2)
    d.line([bx + bw * 0.47, by - 14, bx + bw * 0.55, by - 14],
           fill=(40, 40, 40), width=2)
    # green tick on the box
    d.line([bx + 12, by + bh * 0.55, bx + 26, by + bh * 0.72,
            bx + 52, by + bh * 0.30], fill=(255, 255, 255), width=5)


def scene_victoria(d, x, y, w, h):
    # Parliament building with dome and columns, green lawn, rising sun.
    d.rectangle([x, y, x + w, y + h], fill=(186, 214, 196))
    d.ellipse([x + w * 0.78, y + h * 0.06, x + w * 0.78 + 60,
               y + h * 0.06 + 60], fill=(245, 200, 90))
    # building
    bx, by, bw, bh = x + w * 0.14, y + h * 0.38, w * 0.72, h * 0.50
    d.rectangle([bx, by, bx + bw, by + bh], fill=(240, 234, 220))
    d.rectangle([bx - 10, by + bh, bx + bw + 10, by + bh + 8],
                fill=(200, 190, 170))
    # dome
    d.pieslice([bx + bw * 0.38, by - h * 0.28, bx + bw * 0.62, by + h * 0.10],
               180, 360, fill=(120, 140, 110))
    d.rectangle([bx + bw * 0.48, by - h * 0.34, bx + bw * 0.52, by - h * 0.26],
                fill=(120, 140, 110))
    # columns
    for i in range(5):
        cx0 = bx + 16 + i * (bw - 32) / 5
        d.rectangle([cx0, by + 12, cx0 + 12, by + bh - 8], fill=(210, 200, 180))
    # lawn
    d.rectangle([x, y + h * 0.88, x + w, y + h], fill=(90, 140, 80))
    # ballot tick badge
    cx, cy, r = x + w * 0.86, y + h * 0.72, 24
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(34, 120, 60))
    d.line([cx - 12, cy, cx - 3, cy + 9, cx + 13, cy - 10],
           fill=(255, 255, 255), width=5)


def scene_israel(d, x, y, w, h):
    # Knesset dome, two flags, handshake arcs.
    d.rectangle([x, y, x + w, y + h], fill=(214, 226, 240))
    # dome building
    bx, by, bw, bh = x + w * 0.28, y + h * 0.42, w * 0.44, h * 0.46
    d.rectangle([bx, by, bx + bw, by + bh], fill=(236, 230, 214))
    d.pieslice([bx + bw * 0.30, by - h * 0.26, bx + bw * 0.70, by + h * 0.12],
               180, 360, fill=(150, 160, 180))
    for i in range(4):
        cx0 = bx + 14 + i * (bw - 28) / 4
        d.rectangle([cx0, by + 10, cx0 + 10, by + bh - 6], fill=(210, 200, 180))
    # flag poles with blue-white flags
    for fx in (0.10, 0.82):
        px = x + w * fx
        d.line([px, y + h * 0.18, px, y + h * 0.88], fill=(80, 80, 80), width=3)
        d.rectangle([px, y + h * 0.18, px + 52, y + h * 0.42],
                    fill=(255, 255, 255), outline=(0, 44, 120))
        d.rectangle([px, y + h * 0.18, px + 52, y + h * 0.24],
                    fill=(0, 44, 120))
        d.rectangle([px, y + h * 0.36, px + 52, y + h * 0.42],
                    fill=(0, 44, 120))
        # star of david (two triangles)
        sx, sy = px + 26, y + h * 0.30
        d.polygon([(sx, sy - 7), (sx - 6, sy + 5), (sx + 6, sy + 5)],
                  outline=(0, 44, 120))
        d.polygon([(sx, sy + 7), (sx - 6, sy - 5), (sx + 6, sy - 5)],
                  outline=(0, 44, 120))
    # handshake: two sleeves meeting in the middle, a white star between
    d.rectangle([x + w * 0.30, y + h * 0.72, x + w * 0.47, y + h * 0.88],
                fill=(16, 32, 64))
    d.rectangle([x + w * 0.53, y + h * 0.72, x + w * 0.70, y + h * 0.88],
                fill=(178, 34, 34))
    cx, cy, r = x + w * 0.50, y + h * 0.80, 12
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 255, 255),
              outline=(0, 44, 120), width=2)


def scene_blackfriday(d, x, y, w, h):
    # Shopping cart, price tag with the record figure, rising arrow chart.
    d.rectangle([x, y, x + w, y + h], fill=(32, 44, 74))
    # cart (smaller, fully inside the scene)
    cx, cy = x + w * 0.10, y + h * 0.22
    d.polygon([(cx, cy), (cx + 120, cy), (cx + 106, cy + 46), (cx + 14, cy + 46)],
              outline=(255, 200, 60), width=4)
    for i in range(4):
        d.line([cx + 20 + i * 26, cy + 4, cx + 24 + i * 26, cy + 42],
               fill=(255, 200, 60), width=3)
    d.line([cx + 4, cy + 58, cx + 118, cy + 58], fill=(255, 200, 60), width=3)
    d.ellipse([cx + 24, cy + 64, cx + 38, cy + 78], fill=(255, 255, 255))
    d.ellipse([cx + 86, cy + 64, cx + 100, cy + 78], fill=(255, 255, 255))
    # price tag with the figure
    tx, ty = x + w * 0.56, y + h * 0.10
    d.polygon([(tx, ty), (tx + 150, ty), (tx + 168, ty + 24),
               (tx + 150, ty + 48), (tx, ty + 48)], fill=(255, 200, 60))
    d.ellipse([tx + 10, ty + 18, tx + 22, ty + 30], fill=(32, 44, 74))
    d.text((tx + 34, ty + 12), "$13.1B", font=font(BOLD, 24),
           fill=(32, 44, 74))
    # rising arrow chart along the bottom
    pts = [(x + w * 0.42, y + h * 0.88), (x + w * 0.58, y + h * 0.74),
           (x + w * 0.72, y + h * 0.78), (x + w * 0.88, y + h * 0.60)]
    d.line(pts, fill=(120, 220, 140), width=5, joint="curve")
    ax, ay = pts[-1]
    d.polygon([(ax, ay - 14), (ax + 16, ay + 4), (ax - 5, ay + 9)],
              fill=(120, 220, 140))


STORIES = [
    dict(tag="AFGHANISTAN", color=(150, 52, 44), scene=scene_kunar,
         head="Blast by Afghan school kills 10",
         body="A mining-explosives depot blew up beside a school in Kunar, "
              "wounding 110 children. Officials blame negligence."),
    dict(tag="UKRAINE WAR", color=(16, 32, 64), scene=scene_drones,
         head="Record drone night over Russia",
         body="Moscow says it downed 1,246 Ukrainian drones overnight. Kyiv "
              "offers a Black Sea ceasefire for food exports."),
    dict(tag="TAIWAN", color=(0, 44, 120), scene=scene_taiwan,
         head="Taiwan votes, backs nuclear return",
         body="Local elections across 22 cities and counties, and a referendum "
              "ends the nuclear-free policy as China flies 33 warplanes by."),
    dict(tag="AUSTRALIA", color=(34, 120, 60), scene=scene_victoria,
         head="Victoria sweeps Labor from power",
         body="The Liberal-National coalition wins a landslide, taking at least "
              "49 of 88 seats and ending 12 years of Labor rule."),
    dict(tag="ISRAEL", color=(0, 44, 120), scene=scene_israel,
         head="Netanyahu offers rival the top job",
         body="Facing defeat, Netanyahu says Eisenkot can serve first as PM in "
              "a rotating unity government. Talks open at once."),
    dict(tag="BLACK FRIDAY", color=(178, 34, 34), scene=scene_blackfriday,
         head="Black Friday: $13.1bn spent online",
         body="US online sales hit a record $13.1 billion, up 11% on last "
              "year, as AI tools helped shoppers hunt for deals."),
]


def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # --- masthead ---
    d.rectangle([0, 0, W, 112], fill=NAVY)
    d.text((28, 12), "THE WORLD IN ONE DAY",
           font=font(BOLD, 44), fill=WHITE)
    d.text((28, 66), "SATURDAY, 28 NOVEMBER 2026",
           font=font(BOLD, 30), fill=(255, 214, 90))
    d.rectangle([0, 112, W, 118], fill=RED)
    d.text((W - 28, 20), "6 STORIES", font=font(BOLD, 26), fill=WHITE,
           anchor="ra")
    d.text((W - 28, 58), "ONE DAY", font=font(REG, 24), fill=(200, 210, 230),
           anchor="ra")

    # --- six tiles: 2 columns x 3 rows ---
    margin, gap = 24, 16
    tile_w = (W - 2 * margin - gap) // 2
    tile_h = 272
    top = 130
    scene_h = 100
    for i, s in enumerate(STORIES):
        col, row = i % 2, i // 2
        x = margin + col * (tile_w + gap)
        y = top + row * (tile_h + gap)
        d.rectangle([x, y, x + tile_w, y + tile_h], fill=CARD,
                    outline=(200, 196, 186), width=2)
        # scene strip
        s["scene"](d, x + 2, y + 2, tile_w - 4, scene_h)
        # tag
        tx, ty = x + 16, y + scene_h + 10
        d.rectangle([tx - 6, ty - 4, tx + 6 + d.textlength(s["tag"],
                    font=font(BOLD, 17)), ty + 20], fill=s["color"])
        d.text((tx, ty), s["tag"], font=font(BOLD, 17), fill=WHITE)
        # headline
        hy = ty + 30
        for line in wrap(d, s["head"], font(BOLD, 24), tile_w - 32):
            d.text((x + 16, hy), line, font=font(BOLD, 24), fill=INK)
            hy += 29
        # body
        by = hy + 4
        for line in wrap(d, s["body"], font(REG, 17), tile_w - 32):
            d.text((x + 16, by), line, font=font(REG, 17), fill=GREY)
            by += 22

    # --- footer ---
    fy = top + 3 * tile_h + 2 * gap + 10
    d.rectangle([0, fy - 6, W, fy - 2], fill=RED)
    d.text((28, fy + 6),
           "Sources: AP · Reuters · CNN · Bloomberg · ABC · Adobe Analytics",
           font=font(REG, 18), fill=GREY)
    d.text((W - 28, fy + 6), "28 NOV 2026", font=font(BOLD, 18), fill=INK,
           anchor="ra")

    img.save(OUT, "JPEG", quality=85, optimize=True)
    print("saved", OUT)


if __name__ == "__main__":
    main()
