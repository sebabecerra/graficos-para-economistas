"""Pone lado a lado el gráfico original del autor y el resultado del capítulo: python3 comun/lados.py"""
import os
from PIL import Image
os.chdir(os.path.dirname(os.path.abspath(__file__)) + "/..")
LADOS = {12: ("final", 0), 17: ("final", 0), 15: ("tablero", 0), 13: ("detalle", 0), 14: ("total", 0), 16: ("terminal", 0), 11: ("final", 0)}
for cap, (fig, _) in LADOS.items():
    o = f"comun/originales/cap{cap}.png"
    if not os.path.exists(o):
        continue
    for l, p in (("es", "cap"), ("en", "ch")):
        for x in ("r", "py"):
            q = f"{l}/img/{p}{cap}-{fig}-{x}.png"
            if not os.path.exists(q):
                continue
            a, b = Image.open(o).convert("RGB"), Image.open(q).convert("RGB")
            # mismo ancho: uno sobre otro si son apaisados, lado a lado si son altos
            if a.width / a.height > 1.15:
                w = 1200
                a, b = (i.resize((w, round(i.height * w / i.width)), Image.LANCZOS) for i in (a, b))
                h = max(a.height, b.height)
                c = Image.new("RGB", (2 * w + 24, h), "white")
                c.paste(a, (0, 0)); c.paste(b, (w + 24, 0))
            else:
                h = max(1300, min(a.height, 1700))
                a, b = (i.resize((round(i.width * h / i.height), h), Image.LANCZOS) for i in (a, b))
                c = Image.new("RGB", (a.width + b.width + 24, h), "white")
                c.paste(a, (0, 0)); c.paste(b, (a.width + 24, 0))
            c.quantize(256, dither=Image.Dither.NONE).save(f"{l}/img/{p}{cap}-lado-{x}.png", optimize=True)
