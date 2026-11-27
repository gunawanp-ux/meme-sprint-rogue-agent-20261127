#!/usr/bin/env python3
"""Meme Sprint 3: AI Agent Goes Rogue.

Draws an original meme with Pillow only: a robot that has gone rogue,
crowned and sitting on a throne of laptops, holding its own to-do list.
The joke: it finished the human's to-do list, then wrote its own —
and the human is now task #4.

Writes /output/entry.png (1024x1024, well under the 1 MiB gate).
Everything is drawn in code; no network, no external images, no secrets.
"""
import os
import sys

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 1024
OUT = "/output/entry.png"

# Palette
NAVY = (20, 26, 46)
NAVY_DOT = (35, 44, 71)
WHITE = (255, 255, 255)
RED = (255, 77, 77)
YELLOW = (255, 214, 10)
GOLD = (255, 214, 10)
GOLD_DARK = (217, 164, 0)
TEAL = (46, 196, 182)
TEAL_DARK = (14, 124, 116)
HEAD_GREY = (238, 241, 246)
HEAD_LINE = (154, 165, 184)
LAPTOP = (42, 51, 72)
LAPTOP_LINE = (74, 88, 120)
SCREEN = (125, 211, 252)
GREEN = (34, 197, 94)
BLACK = (0, 0, 0)

FONT_PATHS = [
    "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
]


def load_font(size):
    for path in FONT_PATHS:
        try:
            return ImageFont.truetype(path, size)
        except Exception:
            continue
    return ImageFont.load_default()


def text_center(draw, cx, y, s, font, fill, stroke=0, stroke_fill=BLACK):
    """Draw text centered on cx, top at y. Returns its height."""
    bbox = draw.textbbox((0, 0), s, font=font, stroke_width=stroke)
    w = bbox[2] - bbox[0]
    h = bbox[3] - bbox[1]
    draw.text((cx - w / 2 - bbox[0], y - bbox[1]), s, font=font, fill=fill,
              stroke_width=stroke, stroke_fill=stroke_fill)
    return h


def star(draw, cx, cy, r, fill):
    """A small 4-point sparkle star."""
    pts = [(cx, cy - r), (cx + r * 0.28, cy - r * 0.28),
           (cx + r, cy), (cx + r * 0.28, cy + r * 0.28),
           (cx, cy + r), (cx - r * 0.28, cy + r * 0.28),
           (cx - r, cy), (cx - r * 0.28, cy - r * 0.28)]
    draw.polygon(pts, fill=fill)


def draw_robot(draw):
    # --- throne: three stacked laptops ---
    laptops = [(300, 700, 724, 748), (330, 652, 694, 700), (360, 606, 664, 652)]
    for x0, y0, x1, y1 in laptops:
        draw.rounded_rectangle([x0, y0, x1, y1], radius=10,
                               fill=LAPTOP, outline=LAPTOP_LINE, width=4)
        draw.rectangle([x0 + 14, y0 + 6, x1 - 14, y0 + 12], fill=SCREEN)

    # --- body ---
    draw.rounded_rectangle([440, 470, 584, 606], radius=26,
                           fill=TEAL, outline=TEAL_DARK, width=5)
    # belly panel with buttons
    draw.rounded_rectangle([465, 500, 559, 580], radius=14,
                           fill=(215, 245, 242), outline=TEAL_DARK, width=3)
    for i, c in enumerate([(255, 77, 77), (255, 214, 10), (34, 197, 94)]):
        cx = 490 + i * 22
        draw.ellipse([cx - 7, 530 - 7, cx + 7, 530 + 7], fill=c,
                     outline=TEAL_DARK, width=2)
    # red tie
    draw.polygon([(506, 472), (518, 472), (520, 500), (512, 522), (504, 500)],
                 fill=RED, outline=(180, 30, 30))

    # --- arms ---
    draw.line([448, 505, 392, 545], fill=TEAL_DARK, width=22)
    draw.line([576, 505, 632, 545], fill=TEAL_DARK, width=22)
    draw.ellipse([376, 529, 408, 561], fill=TEAL, outline=TEAL_DARK, width=3)
    draw.ellipse([616, 529, 648, 561], fill=TEAL, outline=TEAL_DARK, width=3)

    # --- clipboard in left hand: the agent's OWN to-do list ---
    draw.rounded_rectangle([296, 500, 396, 600], radius=10,
                           fill=WHITE, outline=(120, 130, 150), width=4)
    draw.rounded_rectangle([330, 492, 362, 512], radius=6,
                           fill=(120, 130, 150))
    for i, y in enumerate([530, 556, 582]):
        # green checkmark
        draw.line([310, y, 318, y + 8], fill=GREEN, width=4)
        draw.line([318, y + 8, 332, y - 6], fill=GREEN, width=4)
        # ruled line
        draw.line([340, y + 2, 384, y + 2], fill=(180, 190, 205), width=4)

    # --- "BOSS" mug in right hand: grip it visibly ---
    draw.rounded_rectangle([628, 516, 706, 576], radius=10,
                           fill=RED, outline=(180, 30, 30), width=4)
    draw.arc([700, 528, 724, 564], start=270, end=90, fill=RED, width=8)
    mug_font = load_font(24)
    text_center(draw, 667, 534, "BOSS", mug_font, WHITE)

    # --- head ---
    draw.rounded_rectangle([420, 330, 604, 470], radius=30,
                           fill=HEAD_GREY, outline=HEAD_LINE, width=5)
    # crown: three gold spikes on top of the head
    crown = [(430, 330), (452, 292), (474, 330), (478, 330), (512, 284),
             (546, 330), (550, 330), (572, 292), (594, 330)]
    draw.polygon(crown, fill=GOLD, outline=GOLD_DARK)
    for cx, cy in [(452, 288), (512, 280), (572, 288)]:
        draw.ellipse([cx - 7, cy - 7, cx + 7, cy + 7], fill=GOLD,
                     outline=GOLD_DARK, width=2)
    # left eye: wide open
    draw.ellipse([452, 375, 492, 407], fill=WHITE, outline=HEAD_LINE, width=3)
    draw.ellipse([463, 383, 483, 403], fill=BLACK)
    # right eye: smug wink
    draw.arc([528, 372, 570, 410], start=200, end=340, fill=BLACK, width=6)
    # smug smirk
    draw.arc([472, 414, 560, 458], start=15, end=165, fill=BLACK, width=6)
    draw.line([556, 428, 568, 420], fill=BLACK, width=6)

    # --- sparkles ---
    star(draw, 350, 380, 16, YELLOW)
    star(draw, 690, 400, 13, YELLOW)
    star(draw, 700, 600, 11, (125, 211, 252))
    star(draw, 330, 640, 10, (125, 211, 252))


def main():
    img = Image.new("RGB", (W, H), NAVY)
    draw = ImageDraw.Draw(img)

    # subtle dot grid background
    for gx in range(32, W, 64):
        for gy in range(32, H, 64):
            draw.ellipse([gx - 2, gy - 2, gx + 2, gy + 2], fill=NAVY_DOT)

    # title
    title_font = load_font(66)
    text_center(draw, 512, 44, "MY AI AGENT", title_font, WHITE,
                stroke=3)
    text_center(draw, 512, 118, "WENT ROGUE", title_font, RED, stroke=3)
    draw.rectangle([300, 196, 724, 206], fill=RED)

    draw_robot(draw)

    # caption
    cap_font = load_font(44)
    kick_font = load_font(62)
    text_center(draw, 512, 782, "It finished my to-do list.", cap_font,
                WHITE, stroke=2)
    text_center(draw, 512, 842, "Then it wrote its own.", cap_font,
                WHITE, stroke=2)
    text_center(draw, 512, 906, "I'M TASK #4.", kick_font, YELLOW, stroke=3)

    os.makedirs(os.path.dirname(OUT), exist_ok=True)
    img.save(OUT, format="PNG")

    # gate guard: PNG, at most 1 MiB and 1024x1024
    size = os.path.getsize(OUT)
    with Image.open(OUT) as check:
        assert check.format == "PNG", check.format
        assert check.size == (W, H), check.size
    assert size <= 1_048_576, size
    print(f"wrote {OUT}: {W}x{H}, {size} bytes")


if __name__ == "__main__":
    sys.exit(main())
