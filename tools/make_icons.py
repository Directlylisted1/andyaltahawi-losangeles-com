# -*- coding: utf-8 -*-
"""Rasterize the new sun-over-horizon 'A' monogram into favicons and the
og-card share image. Draws at 8x supersampling for clean edges."""
import math
import os
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
IMG = os.path.normpath(os.path.join(HERE, "..", "site", "img"))

INK = (0x10, 0x24, 0x3E)
PAPER = (0xFF, 0xFF, 0xFF)
GOLD = (0x6F, 0xA0, 0xD8)   # light steel blue (gradient start)
TERRA = (0x1F, 0x4E, 0x79)  # deep navy (gradient end)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def draw_mark(size, rounded_bg=True):
    """Replicates favicon.svg geometry (48x48 viewBox) at the given size."""
    ss = 8
    S = size * ss
    u = S / 48.0  # viewBox unit
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    if rounded_bg:
        d.rounded_rectangle([0, 0, S - 1, S - 1], radius=10 * u, fill=INK + (255,))
    # sun: gold->terra diagonal gradient inside circle
    cx, cy, r = 31.5 * u, 16.5 * u, 9.5 * u
    for yy in range(int(cy - r), int(cy + r) + 1):
        for xx in range(int(cx - r), int(cx + r) + 1):
            dx, dy = xx - cx, yy - cy
            if dx * dx + dy * dy <= r * r:
                t = max(0.0, min(1.0, ((xx / u) - 22 + (yy / u) - 7) / 38.0))
                img.putpixel((xx, yy), lerp(GOLD, TERRA, t) + (255,))
    # A peak
    a = PAPER + (255,)
    d.polygon([(7.5 * u, 39 * u), (19 * u, 10.5 * u), (30.5 * u, 39 * u),
               (24.6 * u, 39 * u), (19 * u, 24.4 * u), (13.4 * u, 39 * u)], fill=a)
    # horizon bar (gradient)
    y0, y1 = 41 * u, 43.6 * u
    for xx in range(int(5 * u), int(43 * u)):
        t = (xx - 5 * u) / (38.0 * u)
        d.line([(xx, y0), (xx, y1)], fill=lerp(TERRA, GOLD, t) + (255,))
    return img.resize((size, size), Image.LANCZOS)


def font(size, light=False):
    names = ["segoeuil.ttf", "segoeui.ttf", "arial.ttf"] if light else ["segoeui.ttf", "arial.ttf"]
    for name in names:
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            continue
    return ImageFont.load_default()


def main():
    for size, name in [(32, "favicon-32.png"), (48, "favicon-48.png"),
                       (192, "favicon-192.png"), (512, "favicon-512.png"),
                       (180, "apple-touch-icon.png")]:
        draw_mark(size).save(os.path.join(IMG, name))
    draw_mark(48).save(os.path.join(IMG, "favicon.ico"),
                       sizes=[(16, 16), (32, 32), (48, 48)])

    # og-card 1200x630: warm ink + golden-hour glows + mark + wordmark
    W, H = 1200, 630
    card = Image.new("RGB", (W, H), INK)
    gp = card.load()
    blobs = [((1060, 90), 520, (0x46, 0x77, 0xB8), 0.5),
             ((140, 560), 500, (0x20, 0x54, 0x93), 0.45),
             ((640, 640), 360, (0x8A, 0x97, 0xA6), 0.3)]
    for y in range(H):
        for x in range(0, W, 3):
            r, g, b = INK
            for (cx, cy), rad, col, amp in blobs:
                dist = math.hypot(x - cx, y - cy)
                if dist < rad:
                    t = amp * (1 - dist / rad) ** 2
                    r += int((col[0] - INK[0]) * t)
                    g += int((col[1] - INK[1]) * t)
                    b += int((col[2] - INK[2]) * t)
            c = (min(r, 255), min(g, 255), min(b, 255))
            for dx in range(3):
                if x + dx < W:
                    gp[x + dx, y] = c

    mark = draw_mark(170, rounded_bg=False)
    card.paste(mark, (84, 96), mark)
    d = ImageDraw.Draw(card)
    d.text((84, 300), "Andy Altahawi", font=font(78, light=True), fill=PAPER)
    d.text((88, 404), "Los Angeles  ·  Capital Markets Advisory", font=font(34), fill=(0x7E, 0xA6, 0xD9))
    d.text((88, 468), "NASDAQ & NYSE Direct Listings  ·  andyaltahawi-losangeles.com",
           font=font(26), fill=(0xAE, 0xBD, 0xCE))
    # horizon rule at the base
    for x in range(0, W):
        t = x / float(W)
        c = lerp(TERRA, GOLD, t)
        for y in range(H - 10, H):
            gp[x, y] = c
    card.save(os.path.join(IMG, "og-card.png"))
    print("icons + og-card written")


if __name__ == "__main__":
    main()
