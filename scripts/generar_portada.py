"""Compone la portada de documentación a partir de capturas reales."""
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter

ROOT = Path(__file__).resolve().parents[1]
SHOTS = ROOT / "assets/screenshots"
OUTPUT = ROOT / "assets/branding/atlas-electoral.png"
SIZE = (1600, 900)


def blend(a, b, t):
    return tuple(round(x + (y - x) * t) for x, y in zip(a, b))


def place(canvas, path, x, y, width, radius):
    with Image.open(SHOTS / path) as src:
        height = round(width * src.height / src.width)
        shot = src.convert("RGB").resize((width, height), Image.Resampling.LANCZOS)
    shadow = Image.new("RGBA", canvas.size)
    draw = ImageDraw.Draw(shadow)
    draw.rounded_rectangle((x-2, y+9, x+width+2, y+height+13), radius, fill=(11, 45, 67, 86))
    canvas.alpha_composite(shadow.filter(ImageFilter.GaussianBlur(20)))
    mask = Image.new("L", shot.size)
    ImageDraw.Draw(mask).rounded_rectangle((0, 0, width-1, height-1), radius, fill=255)
    canvas.paste(shot, (x, y), mask)
    ImageDraw.Draw(canvas).rounded_rectangle((x, y, x+width-1, y+height-1), radius, outline="#a7c6d8", width=2)


def main():
    canvas = Image.new("RGBA", SIZE)
    draw = ImageDraw.Draw(canvas)
    for y in range(SIZE[1]):
        draw.line((0, y, SIZE[0], y), fill=blend((235, 248, 255), (192, 221, 238), y/(SIZE[1]-1)))
    draw.rounded_rectangle((36, 30, 1564, 870), radius=30, outline="#f8feff", width=2)
    place(canvas, "01-00-inicio-del-atlas.webp", 65, 57, 1350, 21)
    place(canvas, "35-UX-vista-dividida-entre-competencia-y-partidos-y-territorio.webp", 1000, 526, 530, 15)
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    canvas.convert("RGB").save(OUTPUT, optimize=True)


if __name__ == "__main__":
    main()
