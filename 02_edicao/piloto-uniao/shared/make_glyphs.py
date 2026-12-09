"""Converte a palavra em contornos SVG locais (mesma geometria nas duas versões).

Uso: python make_glyphs.py
Saídas:
  ../remotion-uniao/src/glyphs.json
  ../hyperframes-uniao/index.html  (trecho entre <!-- GLYPHS:BEGIN --> e <!-- GLYPHS:END -->)

Fonte: Cormorant Garamond Medium (SIL OFL), cópia em shared/fonts/.
O til do "ã" e o pingo do "i" viram peças separadas para animar à parte.
"""
import json
import re
from pathlib import Path

from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import RecordingPen
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen
from fontTools.ttLib import TTFont

HERE = Path(__file__).resolve().parent
FONT = HERE / "fonts" / "CormorantGaramond-Medium.ttf"

WORD = "União"
W, H = 1080, 1920
TARGET_WIDTH = 760  # largura da palavra em px no quadro
BASELINE_Y = 1040  # linha de base em px
TRACKING = 18  # unidades da fonte entre letras

font = TTFont(FONT)
gs = font.getGlyphSet()
cmap = font.getBestCmap()
hmtx = font["hmtx"]


def contours(glyph_name):
    rec = RecordingPen()
    gs[glyph_name].draw(rec)
    out, cur = [], []
    for op, args in rec.value:
        cur.append((op, args))
        if op in ("closePath", "endPath"):
            out.append(cur)
            cur = []
    if cur:
        out.append(cur)
    return out


def replay(ops, pen):
    for op, args in ops:
        getattr(pen, op)(*args)


def ymin(ops):
    b = BoundsPen(gs)
    replay(ops, b)
    return b.bounds[1]


layout = []
x = 0
for i, ch in enumerate(WORD):
    g = cmap[ord(ch)]
    layout.append((ch, g, x))
    x += hmtx[g][0] + (TRACKING if i < len(WORD) - 1 else 0)

b = BoundsPen(gs)
for ch, g, gx in layout:
    gs[g].draw(TransformPen(b, (1, 0, 0, 1, gx, 0)))
ink_x0, ink_y0, ink_x1, ink_y1 = b.bounds
scale = TARGET_WIDTH / (ink_x1 - ink_x0)
tx = (W - (ink_x1 - ink_x0) * scale) / 2 - ink_x0 * scale


def fmt(v):
    s = f"{v:.2f}".rstrip("0").rstrip(".")
    return s if s not in ("-0", "") else "0"


def to_d(ops, gx):
    pen = SVGPathPen(gs, ntos=fmt)
    replay(ops, TransformPen(pen, (scale, 0, 0, -scale, tx + gx * scale, BASELINE_Y)))
    return pen.getCommands()


X_HEIGHT = font["OS/2"].sxHeight
pieces = []
for ch, g, gx in layout:
    body, mark = [], []
    for c in contours(g):
        (mark if ch in "ãi" and ymin(c) > X_HEIGHT * 0.9 else body).append(c)
    base = {"U": "U", "n": "n", "i": "i", "ã": "a", "o": "o"}[ch]
    pieces.append({"id": base, "kind": "letter", "contours": [to_d(c, gx) for c in body]})
    if mark:
        mid = "til" if ch == "ã" else "pingo"
        pieces.append({"id": mid, "kind": "mark", "contours": [to_d(c, gx) for c in mark]})

order = ["U", "n", "i", "a", "o", "pingo", "til"]
pieces.sort(key=lambda p: order.index(p["id"]))

bbox = {
    "x": round(tx + ink_x0 * scale, 1),
    "y": round(BASELINE_Y - ink_y1 * scale, 1),
    "w": round((ink_x1 - ink_x0) * scale, 1),
    "h": round((ink_y1 - ink_y0) * scale, 1),
}
data = {"word": WORD, "font": FONT.name, "width": W, "height": H, "bbox": bbox, "pieces": pieces}
(HERE.parent / "remotion-uniao" / "src" / "glyphs.json").write_text(
    json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8"
)

ind = " " * 8
lines = []
for p in pieces:
    lines.append(f'{ind}<g id="g-{p["id"]}" class="peca {p["kind"]}">')
    for k, d in enumerate(p["contours"]):
        lines.append(f'{ind}  <path class="ct" pathLength="1" d="{d}" />')
    lines.append(f"{ind}</g>")
snippet = "\n".join(lines)

html_path = HERE.parent / "hyperframes-uniao" / "index.html"
html = html_path.read_text(encoding="utf-8")
html, n = re.subn(
    r"<!-- GLYPHS:BEGIN -->.*?<!-- GLYPHS:END -->",
    lambda m: "<!-- GLYPHS:BEGIN -->\n" + snippet + "\n" + ind + "<!-- GLYPHS:END -->",
    html,
    flags=re.S,
)
assert n == 1, "marcadores GLYPHS não encontrados"
html_path.write_text(html, encoding="utf-8")
print("ok", bbox, [(p["id"], len(p["contours"])) for p in pieces])
