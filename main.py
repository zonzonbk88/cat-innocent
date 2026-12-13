#!/usr/bin/env python3
"""One Image: The Cat Is Innocent.

A single-frame visual joke, drawn deterministically with Pillow:
an orange tabby sits prim and haloed, eyes averted, front paws neatly
together -- except one paw is dipped in bright turquoise paint. A tipped
paint can and a trail of large turquoise paw prints curve across the floor
and end exactly at that paw. One clue, no caption.

Usage: python3 main.py [output.png]
Default output: /output/entry.png if writable, else entry.png beside main.py.
"""

import math
import os
import sys

from PIL import Image, ImageDraw, ImageFilter

S = 2                      # supersample factor
W = H = 1024               # final size
img = Image.new("RGB", (W * S, H * S), (247, 227, 195))
d = ImageDraw.Draw(img, "RGBA")


def sc(v):
    return v * S


def box(x0, y0, x1, y1):
    return [sc(x0), sc(y0), sc(x1), sc(y1)]


def pts(seq):
    return [(sc(x), sc(y)) for x, y in seq]


def ellipse(b, **kw):
    d.ellipse(box(*b), **kw)


def rrect(b, r, **kw):
    d.rounded_rectangle(box(*b), radius=sc(r), **kw)


def poly(seq, **kw):
    d.polygon(pts(seq), **kw)


def line(seq, fill, width, joint="curve"):
    d.line(pts(seq), fill=fill, width=int(sc(width)), joint=joint)


def arc(b, a0, a1, fill, width):
    d.arc(box(*b), a0, a1, fill=fill, width=int(sc(width)))


def vgrad(y0, y1, top, bottom):
    """Vertical gradient band across the full width."""
    h = max(1, int(sc(y1 - y0)))
    strip = Image.new("RGB", (1, h))
    px = strip.load()
    for i in range(h):
        t = i / max(1, h - 1)
        px[0, i] = tuple(int(top[c] + (bottom[c] - top[c]) * t) for c in range(3))
    img.paste(strip.resize((W * S, h)), (0, int(sc(y0))))


def soft_shadow(cx, cy, rx, ry, alpha=90):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.ellipse(box(cx - rx, cy - ry, cx + rx, cy + ry), fill=(70, 40, 20, alpha))
    img.paste(Image.alpha_composite(
        Image.new("RGBA", img.size, (0, 0, 0, 0)),
        layer.filter(ImageFilter.GaussianBlur(sc(14)))), (0, 0), layer.filter(
        ImageFilter.GaussianBlur(sc(14))))


# ---------------------------------------------------------------- palette
WALL_T, WALL_B = (250, 232, 200), (238, 205, 160)
FLOOR_T, FLOOR_B = (196, 138, 86), (150, 96, 54)
PAINT = (0, 178, 196)          # turquoise -- the one clue
PAINT_D = (0, 138, 158)
PAINT_L = (110, 226, 238)
FUR = (240, 148, 62)           # orange tabby
FUR_D = (205, 108, 38)
FUR_DD = (168, 82, 28)
CREAM = (255, 240, 218)
PINK = (244, 150, 150)

# ---------------------------------------------------------------- room
vgrad(0, 648, WALL_T, WALL_B)
# (wall kept plain so the halo and cat own the upper frame)
# floor
vgrad(648, 1024, FLOOR_T, FLOOR_B)
for i, y in enumerate((700, 762, 838, 928)):
    line([(0, y), (1024, y)], (128, 80, 44, 200), 3)
for x in range(-300, 1400, 170):            # plank seams, perspective-ish
    line([(512 + (x - 512) * 0.55, 648), (x, 1024)], (128, 80, 44, 130), 3)
# baseboard
d.rectangle(box(0, 624, 1024, 652), fill=(252, 244, 226))
line([(0, 624), (1024, 624)], (210, 178, 132), 4)

# window (upper left) with daylight
soft_shadow(215, 300, 150, 215, 40)
rrect((92, 78, 338, 522), 26, fill=(255, 250, 238), outline=(196, 158, 110), width=int(sc(6)))
rrect((112, 98, 318, 502), 18, fill=(168, 216, 240))
vgrad_win = Image.new("RGB", (1, int(sc(404))))
px = vgrad_win.load()
for i in range(vgrad_win.height):
    t = i / max(1, vgrad_win.height - 1)
    px[0, i] = (int(150 + 90 * t), int(205 + 40 * t), int(240 - 20 * t))
img.paste(vgrad_win.resize((int(sc(206)), int(sc(404)))), (int(sc(112)), int(sc(98))))
ellipse((238, 128, 306, 196), fill=(255, 236, 160))          # sun
ellipse((130, 170, 230, 212), fill=(255, 255, 255, 220))     # cloud
ellipse((170, 150, 262, 200), fill=(255, 255, 255, 220))
line([(215, 98), (215, 502)], (255, 250, 238), 12)
line([(112, 300), (318, 300)], (255, 250, 238), 12)
# curtains
poly([(92, 78), (150, 78), (132, 300), (146, 522), (92, 522)], fill=(214, 96, 84))
poly([(338, 78), (280, 78), (298, 300), (284, 522), (338, 522)], fill=(214, 96, 84))
for x in (108, 124, 292, 308):
    line([(x, 92), (x - 6, 500)], (178, 70, 60, 170), 5)
# light shaft across the floor
poly([(130, 520), (330, 520), (760, 1024), (300, 1024)], fill=(255, 240, 190, 52))

# ---------------------------------------------------------------- paint can (tipped, lower left)
soft_shadow(215, 918, 190, 42, 110)
# puddle spilling from the can mouth (kept compact so prints stay distinct)
for (cx, cy, rx, ry) in [(318, 898, 96, 34), (238, 884, 76, 28),
                         (382, 916, 46, 20)]:
    ellipse((cx - rx, cy - ry, cx + rx, cy + ry), fill=PAINT + (255,))
ellipse((232, 882, 392, 920), fill=PAINT_L + (70,))
ellipse((262, 880, 346, 898), fill=(255, 255, 255, 110))     # gloss

can = Image.new("RGBA", (int(sc(340)), int(sc(340))), (0, 0, 0, 0))
cd = ImageDraw.Draw(can)
# cylinder body (drawn upright, rotated when pasted)
cd.rounded_rectangle(box(95, 60, 245, 300), radius=sc(14), fill=(222, 226, 230),
                     outline=(140, 148, 156), width=int(sc(5)))
cd.rectangle(box(95, 130, 245, 238), fill=CREAM)             # label
cd.rectangle(box(95, 130, 245, 158), fill=PAINT)
cd.rectangle(box(95, 214, 245, 238), fill=PAINT)
# little paw emblem on the label (no text)
cd.ellipse(box(150, 176, 190, 206), fill=PAINT)
for (tx, ty) in [(138, 162), (160, 152), (182, 152), (200, 164)]:
    cd.ellipse(box(tx, ty, tx + 20, ty + 26), fill=PAINT)
cd.ellipse(box(95, 38, 245, 84), fill=(196, 204, 212), outline=(140, 148, 156),
           width=int(sc(5)))                                  # rim
cd.ellipse(box(110, 46, 230, 76), fill=PAINT_D)              # paint surface
cd.ellipse(box(128, 50, 185, 66), fill=PAINT_L + (160,))
cd.rectangle(box(95, 60, 118, 300), fill=(255, 255, 255, 70))  # sheen
can = can.rotate(-102, resample=Image.BICUBIC, expand=True)
img.paste(can, (int(sc(28)), int(sc(690))), can)

# ---------------------------------------------------------------- paw-print trail
def paw_print(cx, cy, size, angle, alpha=255):
    """One glossy turquoise paw print, toes pointing along `angle` degrees."""
    layer = Image.new("RGBA", (int(sc(size * 2.4)), int(sc(size * 2.4))), (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    c = size * 1.2
    # main pad: wide, close under the toes so the print reads as one stamp
    ld.ellipse(box(c - size * 0.58, c - size * 0.22, c + size * 0.58, c + size * 0.72),
               fill=PAINT + (alpha,))
    # four toes in a tight arc just above the pad
    for dx, dy, r in [(-0.66, -0.42, 0.25), (-0.23, -0.62, 0.28),
                      (0.23, -0.62, 0.28), (0.66, -0.42, 0.25)]:
        ld.ellipse(box(c + size * (dx - r), c + size * (dy - r * 1.3),
                       c + size * (dx + r), c + size * (dy + r * 1.3)),
                   fill=PAINT + (alpha,))
    layer = layer.rotate(angle, resample=Image.BICUBIC, expand=True)
    img.paste(layer, (int(sc(cx) - layer.width / 2), int(sc(cy) - layer.height / 2)), layer)


# S-curve from the puddle toward the cat (alternating feet, well separated
# so each print reads on its own; the last two are stamped in the foreground
# after the cat is drawn, ending at the painted paw)
trail = [(408, 828, 42, -68), (458, 908, 46, -78)]
for (x, y, s, a) in trail:
    paw_print(x, y, s, a)

# ---------------------------------------------------------------- the cat
CX = 700                     # cat centre x
soft_shadow(CX, 962, 265, 46, 120)

# tail: curled tidily around the right side to the front, cream tip
tail = [(CX + 140, 872), (CX + 222, 898), (CX + 240, 944), (CX + 176, 972),
        (CX + 92, 978)]
line(tail, FUR_D, 60)
line(tail, FUR, 48)
ellipse((CX + 60, 948, CX + 124, 1004), fill=FUR, outline=FUR_D, width=int(sc(4)))
for (x, y) in [(CX + 228, 928), (CX + 202, 960)]:   # rings across the tail
    line([(x - 20, y - 14), (x + 8, y + 20)], FUR_DD + (190,), 12)

# haunches + body (sitting, front facing)
ellipse((CX - 215, 700, CX + 215, 985), fill=FUR)            # wide base
poly([(CX - 168, 940), (CX - 138, 600), (CX - 70, 520), (CX + 70, 520),
      (CX + 138, 600), (CX + 168, 940)], fill=FUR)           # torso
ellipse((CX - 150, 520, CX + 150, 760), fill=FUR)            # shoulders
# side shading + tabby stripes on the flanks
ellipse((CX - 215, 700, CX - 95, 985), fill=FUR_D + (55,))
ellipse((CX + 95, 700, CX + 215, 985), fill=FUR_D + (55,))
for side in (-1, 1):
    for k, yy in enumerate((760, 820, 880)):
        arc((CX + side * 120 - 70, yy - 46, CX + side * 120 + 70, yy + 46),
            300 if side < 0 else 120, 60 if side < 0 else 240, FUR_DD + (170,), 11)
# cream chest bib
ellipse((CX - 92, 560, CX + 92, 880), fill=CREAM)
poly([(CX - 92, 700), (CX + 92, 700), (CX + 40, 905), (CX - 40, 905)], fill=CREAM)

# front legs pressed neatly together; viewer's-left paw is PAINTED
for side, painted in ((-1, True), (1, False)):
    lx = CX + side * 46
    rrect((lx - 38, 748, lx + 38, 942), 36, fill=FUR, outline=FUR_D, width=int(sc(4)))
    if painted:  # paint only on the paw and ankle, flat wavy top edge
        rrect((lx - 38, 890, lx + 38, 942), 26, fill=PAINT)
        for dx in (-24, 0, 24):
            ellipse((lx + dx - 15, 878, lx + dx + 15, 904), fill=PAINT)
    ellipse((lx - 44, 916, lx + 44, 972), fill=PAINT if painted else CREAM,
            outline=PAINT_D if painted else FUR_D, width=int(sc(4)))
    if painted:
        ellipse((lx - 28, 926, lx + 4, 946), fill=(255, 255, 255, 130))
    for tx in (-18, 0, 18):  # toe separations
        line([(lx + tx, 936), (lx + tx, 958)],
             PAINT_D if painted else FUR_D, 4)
# last print in the foreground, just short of the painted paw -- case closed
paw_print(552, 956, 48, -72)

# head
HY = 428
# ears
for side in (-1, 1):
    ex = CX + side * 128
    poly([(ex - side * 78, HY - 78), (ex + side * 26, HY - 212),
          (ex + side * 88, HY - 52)], fill=FUR)
    poly([(ex - side * 40, HY - 92), (ex + side * 22, HY - 176),
          (ex + side * 58, HY - 72)], fill=PINK)
ellipse((CX - 178, HY - 168, CX + 178, HY + 178), fill=FUR)  # skull
ellipse((CX - 178, HY - 60, CX - 60, HY + 178), fill=FUR_D + (80,))
ellipse((CX + 60, HY - 60, CX + 178, HY + 178), fill=FUR_D + (80,))
# forehead tabby stripes
for dx, ln in [(-64, 62), (-22, 78), (22, 78), (64, 62)]:
    line([(CX + dx, HY - 162), (CX + dx * 0.82, HY - 162 + ln)], FUR_DD + (200,), 13)
# cheek stripes
for side in (-1, 1):
    for k, yy in enumerate((HY + 30, HY + 72)):
        line([(CX + side * 168, yy), (CX + side * 108, yy + 14)], FUR_DD + (170,), 11)
# cream muzzle
ellipse((CX - 104, HY + 42, CX + 104, HY + 172), fill=CREAM)
ellipse((CX - 60, HY + 96, CX + 60, HY + 186), fill=CREAM)

# eyes: big, round, looking up and AWAY from the evidence; calm lids
for side in (-1, 1):
    ex, ey = CX + side * 78, HY - 18
    ellipse((ex - 44, ey - 48, ex + 44, ey + 48), fill=(255, 255, 255))
    ellipse((ex - 36, ey - 44, ex + 30, ey + 30), fill=(74, 160, 92))   # iris
    ellipse((ex - 20, ey - 42, ex + 8, ey + 6), fill=(28, 34, 30))      # pupil, up-left
    ellipse((ex - 16, ey - 40, ex - 2, ey - 26), fill=(255, 255, 255))  # sparkle
    arc((ex - 46, ey - 52, ex + 46, ey + 52), 180, 360, FUR_DD, 9)      # upper lid
    # raised innocent brow
    arc((ex - 40, ey - 96, ex + 40, ey - 44), 200, 340, FUR_DD + (220,), 8)

# nose + tiny flat mouth (too calm)
poly([(CX - 24, HY + 72), (CX + 24, HY + 72), (CX, HY + 98)], fill=(232, 110, 120))
line([(CX, HY + 98), (CX, HY + 112)], (150, 80, 70), 5)
arc((CX - 34, HY + 100, CX, HY + 132), 20, 160, (150, 80, 70), 5)
arc((CX, HY + 100, CX + 34, HY + 132), 20, 160, (150, 80, 70), 5)
# blush
ellipse((CX - 152, HY + 66, CX - 96, HY + 102), fill=PINK + (90,))
ellipse((CX + 96, HY + 66, CX + 152, HY + 102), fill=PINK + (90,))
# whiskers
for side in (-1, 1):
    for dy, tilt in ((-6, -16), (16, 0), (38, 18)):
        line([(CX + side * 62, HY + 92 + dy), (CX + side * 208, HY + 92 + dy + tilt)],
             (255, 255, 255, 230), 5)

# halo: gold ring, slightly tilted, hovering -- innocence, overdone
halo = Image.new("RGBA", (int(sc(330)), int(sc(150))), (0, 0, 0, 0))
hd = ImageDraw.Draw(halo)
hd.ellipse(box(18, 34, 312, 116), outline=(255, 196, 64, 255), width=int(sc(17)))
hd.ellipse(box(18, 34, 312, 116), outline=(255, 232, 150, 255), width=int(sc(7)))
halo = halo.rotate(9, resample=Image.BICUBIC, expand=True)
glow = halo.filter(ImageFilter.GaussianBlur(sc(10)))
img.paste(glow, (int(sc(CX) - glow.width / 2), int(sc(HY - 300))), glow)
img.paste(halo, (int(sc(CX) - halo.width / 2), int(sc(HY - 300))), halo)
# two tiny sparkles by the halo
for (sx, sy, r) in [(CX - 205, HY - 238, 16), (CX + 198, HY - 268, 12)]:
    poly([(sx, sy - r), (sx + r * 0.28, sy - r * 0.28), (sx + r, sy),
          (sx + r * 0.28, sy + r * 0.28), (sx, sy + r), (sx - r * 0.28, sy + r * 0.28),
          (sx - r, sy), (sx - r * 0.28, sy - r * 0.28)], fill=(255, 214, 90))

# gentle vignette to seat the scene
vig = Image.new("L", (W * S, H * S), 0)
vd = ImageDraw.Draw(vig)
vd.ellipse(box(-260, -200, 1284, 1180), fill=255)
vig = vig.filter(ImageFilter.GaussianBlur(sc(120)))
dark = Image.new("RGB", img.size, (96, 58, 30))
img = Image.composite(img, Image.blend(img, dark, 0.35), vig)

out = img.resize((W, H), Image.LANCZOS)


def main():
    if len(sys.argv) > 1:
        path = sys.argv[1]
    elif os.path.isdir("/output") and os.access("/output", os.W_OK):
        path = "/output/entry.png"
    else:
        path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    out.save(path, optimize=True)
    print(path, os.path.getsize(path), "bytes")


if __name__ == "__main__":
    main()
