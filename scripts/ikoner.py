"""Ritar appikonerna icon-192.png och icon-512.png (kör: python scripts/ikoner.py)."""
from pathlib import Path
from PIL import Image, ImageDraw

MAPP = Path(__file__).resolve().parent.parent

# Femman på tärningen: hörnen svarta, mitten röd (positioner i en 3x3-rutnät)
PRICKAR = {(0, 0): "#151515", (0, 2): "#151515", (1, 1): "#c8392d", (2, 0): "#151515", (2, 2): "#151515"}


def rita(storlek):
    k = 4  # rita större och skala ned för mjuka kanter
    S = storlek * k
    s = S / 512
    img = Image.new("RGB", (S, S), "#1f5e3b")
    d = ImageDraw.Draw(img)
    # ljusare filt i mitten
    for r in range(260, 0, -4):
        t = r / 260
        farg = tuple(int(a + (b - a) * t) for a, b in zip((46, 123, 78), (31, 94, 59)))
        d.ellipse([256 * s - r * s * 1.3, 256 * s - r * s * 1.3, 256 * s + r * s * 1.3, 256 * s + r * s * 1.3], fill=farg)
    x0, y0, sida = 126 * s, 126 * s, 260 * s
    d.rounded_rectangle([x0 + 10 * s, y0 + 16 * s, x0 + sida + 10 * s, y0 + sida + 16 * s], radius=50 * s, fill="#123b25")
    d.rounded_rectangle([x0, y0, x0 + sida, y0 + sida], radius=50 * s, fill="#f4efe4", outline="#d9a441", width=int(8 * s))
    cell = sida / 3
    for (r, c), farg in PRICKAR.items():
        cx, cy, rad = x0 + (c + 0.5) * cell, y0 + (r + 0.5) * cell, 27 * s
        d.ellipse([cx - rad, cy - rad, cx + rad, cy + rad], fill=farg)
    img.resize((storlek, storlek), Image.LANCZOS).save(MAPP / f"icon-{storlek}.png")


for st in (192, 512):
    rita(st)
