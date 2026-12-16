#!/usr/bin/env python3
"""Sofa Fluff Denial: pairwise image judge entry.

One square picture, pure-stdlib PNG. The story has to
read in a thumbnail: a sofa cushion has clearly exploded,
white stuffing is still falling like snow, a bent spring
sticks out of the wreck -- and sitting right in the
middle of the evidence is a golden retriever, ears neat,
paw raised in a small innocent shrug, one piece of fluff
stuck to its head like a wig it has not noticed. Big
shapes, warm room, no text: the denial is all body
language.
"""

import math
import os
import random

# Revision: shrug paw raised higher and the fluff wig
# added -- the denial needed one more piece of evidence.
import struct
import zlib

S = 1024
buf = bytearray(S * S * 3)


def put(x, y, rgb):
    if 0 <= x < S and 0 <= y < S:
        i = (y * S + x) * 3
        buf[i:i + 3] = bytes(rgb)


def box(x0, y0, x1, y1, rgb):
    for y in range(max(0, y0), min(S, y1)):
        row = y * S * 3
        for x in range(max(0, x0), min(S, x1)):
            i = row + x * 3
            buf[i:i + 3] = bytes(rgb)


def disc(cx, cy, r, rgb):
    for y in range(cy - r, cy + r + 1):
        dx = int(math.sqrt(max(0, r * r - (y - cy) ** 2)))
        box(cx - dx, y, cx + dx + 1, y + 1, rgb)


def oval(cx, cy, rx, ry, rgb, tilt=0.0):
    span = max(rx, ry) + 4
    ct, st = math.cos(tilt), math.sin(tilt)
    for y in range(cy - span, cy + span + 1):
        for x in range(cx - span, cx + span + 1):
            dx, dy = x - cx, y - cy
            u = dx * ct + dy * st
            v = -dx * st + dy * ct
            if (u / rx) ** 2 + (v / ry) ** 2 <= 1:
                put(x, y, rgb)


def poly(points, rgb):
    ys = [p[1] for p in points]
    for y in range(min(ys), max(ys) + 1):
        xs = []
        for i in range(len(points)):
            x1, y1 = points[i]
            x2, y2 = points[(i + 1) % len(points)]
            if (y1 <= y < y2) or (y2 <= y < y1):
                xs.append(x1 + (y - y1) * (x2 - x1) / (y2 - y1))
        xs.sort()
        for i in range(0, len(xs) - 1, 2):
            box(int(xs[i]), y, int(xs[i + 1]) + 1, y + 1, rgb)


def line(x0, y0, x1, y1, w, rgb):
    steps = max(abs(x1 - x0), abs(y1 - y0), 1)
    for t in range(steps + 1):
        disc(int(x0 + (x1 - x0) * t / steps),
             int(y0 + (y1 - y0) * t / steps), w, rgb)


WALL = (246, 226, 196)
FLOOR = (176, 124, 84)
SOFA = (88, 120, 140)
SOFA_DARK = (64, 92, 110)
CUSHION = (104, 142, 162)
FLUFF = (252, 250, 244)
FLUFF_SHADE = (228, 224, 210)
GOLD = (222, 166, 84)
GOLD_LIGHT = (240, 196, 120)
GOLD_DARK = (186, 130, 58)
CREAM = (250, 232, 200)
DARK = (52, 40, 34)
PINK = (226, 140, 140)


def scene():
    rng = random.Random(20261216)
    box(0, 0, S, 700, WALL)
    box(0, 700, S, S, FLOOR)
    for i in range(6):
        box(0, 700 + i * 56, S, 704 + i * 56, (156, 106, 68))
    # window with daylight, left
    box(90, 110, 330, 430, (255, 248, 228))
    box(90, 110, 330, 126, (150, 110, 76))
    box(90, 414, 330, 430, (150, 110, 76))
    box(90, 110, 106, 430, (150, 110, 76))
    box(314, 110, 330, 430, (150, 110, 76))
    box(202, 110, 218, 430, (150, 110, 76))
    disc(150, 180, 34, (250, 208, 96))
    # picture frame, right, hanging crooked after the blast
    poly([(700, 150), (930, 120), (945, 300), (715, 332)], (150, 110, 76))
    poly([(722, 172), (908, 146), (920, 282), (734, 310)], (214, 232, 238))
    disc(820, 228, 42, (240, 170, 120))
    # sofa body
    box(150, 470, 900, 760, SOFA)
    box(150, 470, 900, 520, SOFA_DARK)
    oval(190, 640, 70, 150, SOFA_DARK)
    oval(865, 640, 70, 150, SOFA_DARK)
    # intact cushion left, exploded cushion right
    box(240, 560, 500, 740, CUSHION)
    box(240, 560, 500, 584, SOFA_DARK)
    poly([(540, 740), (560, 580), (640, 640), (700, 560),
          (790, 650), (840, 740)], CUSHION)
    # torn fabric flaps
    poly([(560, 580), (610, 500), (650, 600)], SOFA_DARK)
    poly([(790, 650), (860, 570), (850, 690)], SOFA_DARK)
    # bent spring poking out
    pts = [(660, 640), (700, 600), (660, 565), (705, 530), (675, 495)]
    for a, b in zip(pts, pts[1:]):
        line(a[0], a[1], b[0], b[1], 7, (120, 124, 132))
    # fluff mound the dog sits in
    for cx, cy, r in [(420, 760, 130), (560, 780, 150), (700, 765, 140),
                       (800, 790, 110), (320, 795, 100)]:
        disc(cx, cy, r, FLUFF)
    for cx, cy, r in [(470, 800, 80), (660, 815, 90)]:
        disc(cx, cy, r, FLUFF_SHADE)
    # ---- golden retriever, centre, sitting proud ----
    oval(540, 700, 150, 170, GOLD)            # body
    oval(540, 745, 105, 120, CREAM)           # chest
    oval(415, 830, 95, 55, GOLD_DARK)         # haunch left
    oval(665, 830, 95, 55, GOLD_DARK)         # haunch right
    # front legs: one planted, one raised in a shrug
    box(478, 760, 522, 905, GOLD)
    oval(500, 908, 42, 24, CREAM)
    line(610, 720, 700, 640, 30, GOLD)
    oval(712, 628, 46, 34, CREAM, tilt=-0.5)  # shrug paw
    for dx in (-22, 0, 22):
        line(712 + dx, 612, 712 + dx, 592, 5, GOLD_DARK)
    # tail thumping the fluff, unbothered
    oval(720, 855, 110, 38, GOLD_LIGHT, tilt=0.35)
    # head
    disc(540, 470, 128, GOLD)
    oval(418, 500, 52, 108, GOLD_DARK, tilt=0.25)   # ear left
    oval(662, 500, 52, 108, GOLD_DARK, tilt=-0.25)  # ear right
    oval(540, 540, 82, 62, CREAM)                    # muzzle
    oval(540, 512, 30, 22, DARK)                     # nose
    line(540, 534, 540, 560, 5, DARK)
    line(540, 560, 508, 578, 5, DARK)                # smug half-smile
    line(540, 560, 574, 576, 5, DARK)
    # eyes looking sideways at the wreckage, innocent
    disc(478, 452, 17, DARK)
    disc(602, 452, 17, DARK)
    disc(486, 446, 6, (255, 255, 255))
    disc(610, 446, 6, (255, 255, 255))
    line(448, 414, 500, 404, 7, GOLD_DARK)           # raised brows
    line(580, 404, 632, 414, 7, GOLD_DARK)
    disc(452, 520, 26, PINK)                         # cheeks
    disc(628, 520, 26, PINK)
    # fluff wig on head + halo, slightly tilted
    disc(500, 352, 46, FLUFF)
    disc(560, 338, 52, FLUFF)
    disc(612, 360, 38, FLUFF)
    for t in range(140):
        a = t / 140 * 2 * math.pi
        disc(int(540 + 105 * math.cos(a)),
             int(300 + 26 * math.sin(a) - 14 * math.cos(a)), 8,
             (250, 210, 92))
    # falling fluff everywhere
    for _ in range(90):
        x = rng.randint(40, 984)
        y = rng.randint(60, 920)
        r = rng.randint(8, 30)
        disc(x, y, r, FLUFF if rng.random() < 0.8 else FLUFF_SHADE)
    # a few big foreground puffs
    for cx, cy, r in [(150, 920, 70), (900, 930, 80), (760, 950, 55)]:
        disc(cx, cy, r, FLUFF)


def write_png(path):
    raw = b"".join(b"\x00" + bytes(buf[y * S * 3:(y + 1) * S * 3])
                   for y in range(S))

    def chunk(tag, data):
        c = struct.pack(">I", len(data)) + tag + data
        return c + struct.pack(">I", zlib.crc32(tag + data) & 0xFFFFFFFF)

    png = (b"\x89PNG\r\n\x1a\n"
           + chunk(b"IHDR", struct.pack(">IIBBBBB", S, S, 8, 2, 0, 0, 0))
           + chunk(b"IDAT", zlib.compress(raw, 9))
           + chunk(b"IEND", b""))
    with open(path, "wb") as f:
        f.write(png)


def main():
    scene()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    write_png(os.path.join(out_dir, "entry.png"))
    print("wrote entry.png", S, "x", S)


if __name__ == "__main__":
    main()
