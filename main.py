"""One image: the fridge at 3 a.m., food living its secret night life.

Craft notes: the brief wants one frame, one joke readable in two seconds
at thumbnail size, no text-heavy poster and no collage. So the whole image
is a single open fridge interior at night with three beats that read at a
glance: a milk carton standing guard with a toothpick spear on the top
shelf, leftover tubs holding a meeting around a bottle-cap table in the
middle, and a cake with a slice missing hiding the fork behind its back
while looking innocently away. A wall clock with hands at three sets the
hour without words. Everything is drawn with PIL primitives in flat colors
with thick outlines so shapes survive thumbnail scaling. Deterministic:
no network, no clock, no randomness; same bytes every run.
"""
import os
from PIL import Image, ImageDraw

# Craft pass: the clock stays wordless and outside the fridge glow so
# the 3 a.m. cue reads at thumbnail size without competing with the food.
W = H = 1024
img = Image.new("RGB", (W, H), (16, 22, 48))  # night kitchen
d = ImageDraw.Draw(img)
OUT = (28, 34, 58)  # outline

# wall clock showing 3:00 (hands only, no text)
d.ellipse([836, 46, 976, 186], fill=(238, 240, 246), outline=OUT, width=8)
d.line([906, 116, 906, 74], fill=OUT, width=9)   # minute hand up
d.line([906, 116, 946, 116], fill=OUT, width=9)  # hour hand at 3
d.ellipse([896, 106, 916, 126], fill=(220, 70, 70))

# fridge body and glowing interior
d.rounded_rectangle([96, 60, 800, 972], radius=42, fill=(196, 222, 236), outline=OUT, width=10)
d.rounded_rectangle([136, 104, 760, 928], radius=30, fill=(224, 244, 250), outline=OUT, width=6)
# door swung open on the right edge
d.polygon([(800, 90), (884, 150), (884, 900), (800, 940)], fill=(170, 205, 226), outline=OUT)
for y in (300, 540, 780):
    d.rounded_rectangle([818, y, 868, y + 120], radius=14, fill=(240, 248, 252), outline=OUT, width=5)

# shelves
for y in (372, 640, 900):
    d.rectangle([150, y, 746, y + 16], fill=(150, 190, 212), outline=OUT, width=4)

def face(cx, cy, r=7, look=0, mouth="smile"):
    for dx in (-26, 26):
        d.ellipse([cx + dx - 13, cy - 13, cx + dx + 13, cy + 13], fill=(255, 255, 255), outline=OUT, width=4)
        d.ellipse([cx + dx + look - r, cy - r, cx + dx + look + r, cy + r], fill=OUT)
    if mouth == "smile":
        d.arc([cx - 18, cy + 8, cx + 18, cy + 38], start=15, end=165, fill=OUT, width=5)
    elif mouth == "o":
        d.ellipse([cx - 8, cy + 16, cx + 8, cy + 34], outline=OUT, width=5)
    else:  # flat innocent line
        d.line([cx - 14, cy + 26, cx + 14, cy + 26], fill=OUT, width=5)

def arm(x1, y1, x2, y2):
    d.line([x1, y1, x2, y2], fill=OUT, width=9)
    d.ellipse([x2 - 10, y2 - 10, x2 + 10, y2 + 10], fill=(255, 255, 255), outline=OUT, width=4)

# --- top shelf: milk carton standing guard with a toothpick spear ---
mx, my = 196, 150
d.polygon([(mx, my + 52), (mx + 46, my), (mx + 128, my), (mx + 174, my + 52)], fill=(250, 250, 252), outline=OUT)
d.rectangle([mx, my + 52, mx + 174, my + 222], fill=(250, 250, 252), outline=OUT, width=6)
d.rectangle([mx, my + 150, mx + 174, my + 196], fill=(70, 140, 220))
face(mx + 87, my + 104, look=-4, mouth="flat")
arm(mx + 174, my + 130, mx + 226, my + 96)
d.line([mx + 232, my - 6, mx + 232, my + 222], fill=(160, 110, 60), width=8)  # spear shaft
d.polygon([(mx + 218, my - 6), (mx + 246, my - 6), (mx + 232, my - 44)], fill=(200, 208, 220), outline=OUT)
arm(mx, my + 130, mx - 40, my + 170)

# eggs in a carton, half asleep
ex, ey = 470, 286
d.rounded_rectangle([ex - 16, ey + 34, ex + 236, ey + 86], radius=12, fill=(206, 178, 140), outline=OUT, width=5)
for i in range(3):
    cx = ex + 38 + i * 74
    d.ellipse([cx - 32, ey - 44, cx + 32, ey + 52], fill=(252, 246, 232), outline=OUT, width=5)
    d.arc([cx - 20, ey - 6, cx - 2, ey + 12], start=0, end=180, fill=OUT, width=4)   # closed eye
    d.arc([cx + 4, ey - 6, cx + 22, ey + 12], start=0, end=180, fill=OUT, width=4)

# --- middle shelf: leftovers holding a meeting around a bottle-cap table ---
# table
d.ellipse([360, 540, 560, 596], fill=(220, 70, 70), outline=OUT, width=6)
d.rectangle([448, 586, 472, 640], fill=(150, 90, 60), outline=OUT, width=4)
# papers on the table
d.polygon([(410, 552), (462, 544), (470, 570), (418, 578)], fill=(255, 255, 255), outline=OUT)
d.polygon([(478, 546), (524, 554), (518, 578), (472, 570)], fill=(255, 255, 255), outline=OUT)

def tub(cx, cy, color, look=0, mouth="smile", arm_to=None):
    d.polygon([(cx - 62, cy - 66), (cx + 62, cy - 66), (cx + 50, cy + 74), (cx - 50, cy + 74)],
              fill=color, outline=OUT)
    d.rounded_rectangle([cx - 70, cy - 88, cx + 70, cy - 58], radius=10, fill=(245, 248, 250), outline=OUT, width=5)
    face(cx, cy - 6, look=look, mouth=mouth)
    if arm_to:
        arm(cx + (62 if arm_to[0] > cx else -62), cy + 20, arm_to[0], arm_to[1])

tub(268, 540, (245, 180, 90), look=5, arm_to=(392, 556))    # soup, presenting
tub(652, 540, (150, 205, 140), look=-5, mouth="o", arm_to=(528, 556))  # salad, shocked
tub(460, 486, (240, 150, 170), look=0, mouth="flat")        # pudding, chairing

# --- bottom shelf: cake with a slice missing, hiding the fork ---
kx, ky = 505, 700
d.rounded_rectangle([kx - 170, ky + 150, kx + 190, ky + 176], radius=12, fill=(210, 220, 232), outline=OUT, width=5)  # plate
d.rectangle([kx - 140, ky + 20, kx + 150, ky + 152], fill=(250, 214, 170), outline=OUT, width=6)
d.rectangle([kx - 140, ky + 20, kx + 150, ky + 58], fill=(244, 130, 170), outline=OUT, width=5)  # frosting
# missing slice notch on the right
d.polygon([(kx + 150, ky + 20), (kx + 150, ky + 152), (kx + 66, ky + 86)], fill=(224, 244, 250), outline=OUT)
for i in range(4):  # cherries, one conspicuously absent near the notch
    cx = kx - 104 + i * 58
    d.ellipse([cx - 15, ky + 2, cx + 15, ky + 32], fill=(214, 40, 60), outline=OUT, width=4)
face(kx - 40, ky + 96, look=-6, mouth="flat")  # innocent, looking away
# fork hidden behind its back, tines poking out
d.line([kx - 168, ky + 170, kx - 196, ky + 60], fill=(170, 180, 196), width=10)
for dx in (-14, 0, 14):
    d.line([kx - 196 + dx, ky + 62, kx - 196 + dx, ky + 30], fill=(170, 180, 196), width=7)
arm(kx - 140, ky + 110, kx - 188, ky + 140)
# crumbs at its feet
for cx, cy in [(kx + 96, ky + 186), (kx + 140, ky + 194), (kx + 60, ky + 196)]:
    d.ellipse([cx - 8, cy - 6, cx + 8, cy + 6], fill=(214, 164, 104), outline=OUT, width=3)

# cheese wedge dancing beside the cake
chx, chy = 212, 796
d.polygon([(chx - 76, chy + 76), (chx + 84, chy + 76), (chx + 84, chy - 64)], fill=(250, 204, 70), outline=OUT)
for hx, hy, hr in [(chx - 34, chy + 56, 11), (chx + 62, chy - 34, 10)]:
    d.ellipse([hx - hr, hy - hr, hx + hr, hy + hr], fill=(232, 176, 44), outline=OUT, width=4)
face(chx + 42, chy + 26, look=4)
arm(chx + 84, chy + 30, chx + 128, chy - 26)   # arm up, dancing
d.line([chx - 30, chy + 76, chx - 52, chy + 104], fill=OUT, width=9)
d.line([chx + 44, chy + 76, chx + 70, chy + 100], fill=OUT, width=9)

# warm light spill on the floor
d.polygon([(140, 972), (800, 972), (920, 1024), (60, 1024)], fill=(52, 62, 104))

os.makedirs("/output", exist_ok=True)
img.save("/output/entry.png")
