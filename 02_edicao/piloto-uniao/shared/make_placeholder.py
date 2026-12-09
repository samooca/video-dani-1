"""Gera o placeholder rotulado do fundo floral (substituir por 01-fundo-floral.png aprovado).

Uso: python make_placeholder.py
Saída: shared/PLACEHOLDER_01-fundo-floral.png (1080x1920), copiada para os dois motores.
Ornamentos simples em dourado envelhecido nas bordas; centro livre para a palavra.
"""
import math
import shutil
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = Path(__file__).resolve().parent
OUT = HERE / "PLACEHOLDER_01-fundo-floral.png"
W, H, SS = 1080, 1920, 2  # supersampling

IVORY = (248, 243, 233)
BEIGE = (232, 217, 196)
GOLD = (196, 163, 109)
BROWN = (50, 37, 30)
WARM = (139, 105, 71)

img = Image.new("RGB", (W * SS, H * SS), IVORY)

# vinheta quente muito leve nas bordas
vig = Image.new("L", (W * SS, H * SS), 0)
vd = ImageDraw.Draw(vig)
for i in range(60):
    k = i / 60
    vd.rectangle([k * 260 * SS, k * 380 * SS, (W - k * 260) * SS, (H - k * 380) * SS], outline=int(70 * (1 - k)), width=8 * SS)
vig = vig.filter(ImageFilter.GaussianBlur(60 * SS))
img = Image.composite(Image.new("RGB", img.size, BEIGE), img, vig)

layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
d = ImageDraw.Draw(layer)


def P(x, y):
    return (x * SS, y * SS)


def spiral(cx, cy, r0, turns, direction, color, width):
    pts = []
    n = int(120 * turns)
    for i in range(n + 1):
        t = i / n
        a = direction * t * turns * 2 * math.pi
        r = r0 * (1 - 0.85 * t)
        pts.append(P(cx + r * math.cos(a), cy + r * math.sin(a)))
    d.line(pts, fill=color, width=width * SS, joint="curve")


def leaf(cx, cy, length, angle, color):
    a = math.radians(angle)
    pts = []
    for i in range(41):
        t = i / 40
        w = math.sin(t * math.pi) * length * 0.28
        x = t * length
        pts.append((x, w))
    for i in range(40, -1, -1):
        t = i / 40
        w = math.sin(t * math.pi) * length * 0.28
        pts.append((t * length, -w))
    poly = [P(cx + x * math.cos(a) - y * math.sin(a), cy + x * math.sin(a) + y * math.cos(a)) for x, y in pts]
    d.polygon(poly, fill=color)


def flower(cx, cy, r, color, center):
    for k in range(6):
        a = k * math.pi / 3
        px, py = cx + r * 0.9 * math.cos(a), cy + r * 0.9 * math.sin(a)
        d.ellipse([P(px - r * 0.6, py - r * 0.6), P(px + r * 0.6, py + r * 0.6)], fill=color)
    d.ellipse([P(cx - r * 0.5, cy - r * 0.5), P(cx + r * 0.5, cy + r * 0.5)], fill=center)


def arc_stem(cx, cy, r, a0, a1, color, width):
    pts = [P(cx + r * math.cos(math.radians(a)), cy + r * math.sin(math.radians(a))) for a in range(a0, a1 + 1, 2)]
    d.line(pts, fill=color, width=width * SS, joint="curve")


def corner(sx, sy):
    """Ramo floral no canto; sx/sy = +1/-1 espelham a partir do canto superior esquerdo."""
    def X(x):
        return x if sx > 0 else W - x

    def Y(y):
        return y if sy > 0 else H - y

    g = GOLD + (235,)
    g2 = GOLD + (150,)
    w = WARM + (170,)
    # hastes curvas
    for (cx, cy, r, a0, a1) in [(40, 40, 300, 0, 90), (40, 40, 420, 10, 80), (40, 40, 200, -5, 95)]:
        pts = [(X(cx + r * math.cos(math.radians(a))), Y(cy + r * math.sin(math.radians(a)))) for a in range(a0, a1 + 1, 2)]
        d.line([P(*p) for p in pts], fill=g, width=3 * SS, joint="curve")
    # espirais nas pontas
    spiral(X(340), Y(60), 46, 1.6, sx * sy, g, 3)
    spiral(X(60), Y(340), 46, 1.6, -sx * sy, g, 3)
    spiral(X(470), Y(110), 30, 1.4, sx * sy, g2, 2)
    spiral(X(110), Y(470), 30, 1.4, -sx * sy, g2, 2)
    # folhas ao longo do arco
    for a in range(12, 90, 13):
        r = 300
        x, y = 40 + r * math.cos(math.radians(a)), 40 + r * math.sin(math.radians(a))
        ang = a + 90 if sx * sy > 0 else -(a + 90)
        base = math.degrees(math.atan2(sy * math.sin(math.radians(a + 60)), sx * math.cos(math.radians(a + 60))))
        leaf(X(x), Y(y), 54, base, g2 if a % 2 else w)
    # flores
    flower(X(150), Y(150), 26, GOLD + (210,), WARM + (220,))
    flower(X(255), Y(95), 15, GOLD + (170,), WARM + (200,))
    flower(X(95), Y(255), 15, GOLD + (170,), WARM + (200,))
    # filete fino
    d.line([P(X(70), Y(560)), P(X(70), Y(760))], fill=g2, width=2 * SS)
    d.line([P(X(560), Y(70)), P(X(760), Y(70))], fill=g2, width=2 * SS)


for sx, sy in [(1, 1), (-1, 1), (1, -1), (-1, -1)]:
    corner(sx, sy)

layer = layer.filter(ImageFilter.GaussianBlur(0.6 * SS))
img = Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB")
img = img.resize((W, H), Image.LANCZOS)

# rótulos de placeholder (fora da área central)
d = ImageDraw.Draw(img)
f = ImageFont.truetype(str(HERE / "fonts" / "CormorantGaramond-Medium.ttf"), 30)
d.rounded_rectangle([W // 2 - 250, 1572, W // 2 + 250, 1672], radius=10, fill=IVORY, outline=WARM, width=2)
for y, txt in [(1600, "PLACEHOLDER  ·  01-fundo-floral"), (1645, "substituir pela arte aprovada")]:
    d.text((W // 2, y), txt, font=f, fill=WARM, anchor="mm")

img.save(OUT)
for dst in [HERE.parent / "remotion-uniao" / "public", HERE.parent / "hyperframes-uniao" / "assets"]:
    shutil.copy(OUT, dst / OUT.name)
print("ok", OUT)
