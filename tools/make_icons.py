"""Draws the app icon for The 3P's Magical Adventure.

Writes apple-touch-icon.png (180x180) and icon-512.png (512x512) into the
project root. Needs Pillow:  python -m pip install pillow
Run from anywhere:            python tools/make_icons.py
"""
import math
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = 1024  # draw large, then downscale for smooth edges


def font(size):
    for name in ("georgiab.ttf", "Georgia Bold.ttf", "DejaVuSerif-Bold.ttf"):
        for folder in ("C:/Windows/Fonts", "/Library/Fonts", "/usr/share/fonts/truetype/dejavu"):
            path = os.path.join(folder, name)
            if os.path.exists(path):
                return ImageFont.truetype(path, size)
    return ImageFont.load_default()


def star_points(cx, cy, r_out, r_in, n=5, rot=-math.pi / 2):
    pts = []
    for i in range(n * 2):
        r = r_out if i % 2 == 0 else r_in
        a = rot + i * math.pi / n
        pts.append((cx + math.cos(a) * r, cy + math.sin(a) * r))
    return pts


def draw_icon():
    # Purple-to-blue diagonal gradient
    grad = Image.new("RGB", (S, S))
    gp = grad.load()
    top, bot = (147, 51, 234), (37, 99, 235)
    for y in range(S):
        for x in range(0, S, 4):
            k = (x + y) / (2 * S)
            c = tuple(int(top[i] + (bot[i] - top[i]) * k) for i in range(3))
            for dx in range(4):
                gp[x + dx, y] = c

    # Rounded-square mask
    mask = Image.new("L", (S, S), 0)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, S - 1, S - 1), radius=int(S * 0.22), fill=255)
    img = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    img.paste(grad, (0, 0), mask)

    # Soft glow behind the star
    glow = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    ImageDraw.Draw(glow).ellipse((S * 0.2, S * 0.08, S * 0.8, S * 0.68), fill=(253, 224, 71, 120))
    glow = glow.filter(ImageFilter.GaussianBlur(S * 0.06))
    img = Image.alpha_composite(img, glow)

    d = ImageDraw.Draw(img)
    # Little sparkles
    for (x, y, r) in [(0.17, 0.2, 0.025), (0.83, 0.16, 0.03), (0.86, 0.5, 0.02), (0.13, 0.55, 0.02)]:
        d.polygon(star_points(S * x, S * y, S * r, S * r * 0.35, 4), fill=(255, 255, 255, 230))

    # Golden star with a darker outline
    cx, cy = S * 0.5, S * 0.4
    d.polygon(star_points(cx, cy + S * 0.012, S * 0.27, S * 0.115), fill=(146, 64, 14))
    d.polygon(star_points(cx, cy, S * 0.26, S * 0.11), fill=(250, 204, 21))
    d.polygon(star_points(cx - S * 0.02, cy - S * 0.03, S * 0.13, S * 0.055), fill=(254, 240, 138))

    # Small crown on top of the star
    crown_y = cy - S * 0.27
    cw, ch = S * 0.16, S * 0.09
    d.polygon([(cx - cw / 2, crown_y), (cx - cw / 2, crown_y - ch), (cx - cw / 4, crown_y - ch * 0.45),
               (cx, crown_y - ch * 1.15), (cx + cw / 4, crown_y - ch * 0.45), (cx + cw / 2, crown_y - ch),
               (cx + cw / 2, crown_y)], fill=(234, 179, 8), outline=(146, 64, 14), width=int(S * 0.008))
    for gx in (-cw / 2, 0, cw / 2):
        gy = crown_y - (ch * 1.15 if gx == 0 else ch)
        d.ellipse((cx + gx - S * 0.014, gy - S * 0.014, cx + gx + S * 0.014, gy + S * 0.014), fill=(244, 114, 182))

    # "3P" text with a dark outline
    f = font(int(S * 0.3))
    text = "3P"
    tb = d.textbbox((0, 0), text, font=f, stroke_width=int(S * 0.022))
    tw, th = tb[2] - tb[0], tb[3] - tb[1]
    tx, ty = (S - tw) / 2 - tb[0], S * 0.69 - th / 2 - tb[1]
    d.text((tx, ty), text, font=f, fill=(255, 251, 235), stroke_width=int(S * 0.022), stroke_fill=(59, 7, 100))
    return img


def main():
    icon = draw_icon()
    for size, name in ((180, "apple-touch-icon.png"), (512, "icon-512.png")):
        out = icon.resize((size, size), Image.LANCZOS)
        if name == "apple-touch-icon.png":   # iOS adds its own rounded corners; keep it opaque
            bg = Image.new("RGB", (size, size), (12, 20, 69))
            bg.paste(out, (0, 0), out)
            out = bg
        out.save(os.path.join(ROOT, name))
        print("wrote", name)


if __name__ == "__main__":
    main()
