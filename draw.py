"""Render the retro-futuristic night-shift mission patch (entry.png)."""

import math

from PIL import Image, ImageDraw, ImageFont

S = 1024
NAVY = (10, 18, 48)
CREAM = (244, 231, 199)
ORANGE = (238, 111, 47)
TEAL = (45, 196, 182)
RED = (214, 64, 64)


def font(size, bold=True):
    name = "DejaVuSans-Bold.ttf" if bold else "DejaVuSans.ttf"
    return ImageFont.truetype(f"/usr/share/fonts/truetype/dejavu/{name}", size)


img = Image.new("RGB", (S, S), NAVY)
d = ImageDraw.Draw(img)
cx = cy = S // 2

# Patch rings
d.ellipse([32, 32, S - 32, S - 32], fill=NAVY, outline=CREAM, width=14)
d.ellipse([78, 78, S - 78, S - 78], outline=ORANGE, width=6)
d.ellipse([196, 196, S - 196, S - 196], fill=(16, 32, 78), outline=TEAL, width=5)

# Stars inside the inner field
for i in range(46):
    ang = i * 2.39996
    rad = 60 + (i * 53) % 225
    x, y = cx + rad * math.cos(ang), cy - 40 + rad * math.sin(ang) * 0.82
    r = 3 + (i % 3) * 2
    d.ellipse([x - r, y - r, x + r, y + r], fill=CREAM)

# Crescent moon, upper right of the field
d.ellipse([cx + 118, cy - 268, cx + 238, cy - 148], fill=CREAM)
d.ellipse([cx + 158, cy - 282, cx + 262, cy - 160], fill=(16, 32, 78))

# Orbit ring sweeping behind the robot
d.arc([cx - 252, cy - 150, cx + 252, cy + 130], start=195, end=345,
      fill=ORANGE, width=10)
d.ellipse([cx + 228, cy - 96, cx + 262, cy - 62], fill=RED, outline=CREAM, width=4)

# Robot head: rounded dome, antenna, visor eyes, grille mouth
d.line([cx, cy - 196, cx, cy - 146], fill=CREAM, width=10)
d.ellipse([cx - 20, cy - 232, cx + 20, cy - 192], fill=RED, outline=CREAM, width=5)
d.rounded_rectangle([cx - 158, cy - 150, cx + 158, cy + 118], radius=64,
                    fill=CREAM, outline=NAVY, width=8)
d.rounded_rectangle([cx - 196, cy - 58, cx - 152, cy + 30], radius=18,
                    fill=ORANGE, outline=NAVY, width=6)
d.rounded_rectangle([cx + 152, cy - 58, cx + 196, cy + 30], radius=18,
                    fill=ORANGE, outline=NAVY, width=6)
d.rounded_rectangle([cx - 122, cy - 104, cx + 122, cy - 6], radius=44, fill=NAVY)
for ex in (cx - 58, cx + 58):
    d.ellipse([ex - 24, cy - 82, ex + 24, cy - 34], fill=TEAL)
    d.ellipse([ex - 8, cy - 72, ex + 8, cy - 56], fill=CREAM)
for i in range(5):
    x = cx - 64 + i * 32
    d.line([x, cy + 42, x, cy + 84], fill=NAVY, width=9)
# Chest plate with a status light
d.rounded_rectangle([cx - 96, cy + 132, cx + 96, cy + 196], radius=22,
                    fill=ORANGE, outline=NAVY, width=6)
d.ellipse([cx - 16, cy + 148, cx + 16, cy + 180], fill=TEAL, outline=NAVY, width=4)

# Curved banner text along the ring
def arc_text(text, radius, center_angle, fnt, fill, flip=False):
    widths = [d.textlength(ch, font=fnt) for ch in text]
    total = sum(widths) / radius
    ang = center_angle + (total / 2 if flip else -total / 2)
    for ch, w in zip(text, widths):
        step = w / radius
        a = ang + (-step / 2 if flip else step / 2)
        x, y = cx + radius * math.cos(a), cy + radius * math.sin(a)
        glyph = Image.new("RGBA", (90, 90), (0, 0, 0, 0))
        gd = ImageDraw.Draw(glyph)
        gd.text((45, 45), ch, font=fnt, fill=fill, anchor="mm")
        rot = (90 - math.degrees(a)) if flip else -(math.degrees(a) + 90)
        img.paste(glyph.rotate(rot, resample=Image.BICUBIC, center=(45, 45)),
                  (int(x - 45), int(y - 45)), glyph.rotate(rot, resample=Image.BICUBIC, center=(45, 45)))
        ang += -step if flip else step


arc_text("NIGHT SHIFT OPERATOR", 392, -math.pi / 2, font(56), CREAM)
arc_text("AUTONOMOUS UNIT - EST. 03:00", 392, math.pi / 2, font(40), TEAL, flip=True)

img.save("entry.png")
print("entry.png written")
