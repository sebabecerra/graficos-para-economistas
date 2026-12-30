## ---- py-datos ----
import textwrap
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

{{flujos}} = pd.read_csv("{{csv}}")
{{ormuz}} = {{flujos}}[{{flujos}}["{{estrecho}}"] == "{{ormuz}}"].copy()
{{ormuz}}["{{parte}}"] = 100 * {{ormuz}}["mbd"] / {{ormuz}}.groupby("{{lado}}")["mbd"].transform("sum")
print({{ormuz}}[["{{lado}}", "{{lugar}}", "mbd", "{{parte}}"]].round({"{{parte}}": 1}).to_string(index=False))
print({{ormuz}}.groupby("{{lado}}")["mbd"].sum())

## ---- py-repartir ----
def {{repartir}}({{valores}}, {{ancho}}, {{separacion}}):
    {{valores}} = np.asarray({{valores}}, float)
    {{usable}} = {{ancho}} - {{separacion}} * (len({{valores}}) - 1)
    w = {{usable}} * {{valores}} / {{valores}}.sum()
    {{inicio}} = np.concatenate([[0], np.cumsum(w + {{separacion}})[:-1]]) - {{ancho}} / 2
    return {{inicio}}, {{inicio}} + w

{{origen}} = {{ormuz}}[{{ormuz}}["{{lado}}"] == "{{origen}}"]
print(np.round({{repartir}}({{origen}}["mbd"], 720, 18), 0))
print(np.round({{repartir}}({{origen}}["mbd"], 302, 0), 0))

## ---- py-bezier ----
def {{bezier}}(p0, p1, p2, p3, n=60):
    t = np.linspace(0, 1, n)
    return (1 - t)**3 * p0 + 3 * (1 - t)**2 * t * p1 + 3 * (1 - t) * t**2 * p2 + t**3 * p3

def {{cinta}}(a, b, y0, y1):
    """{{cinta_doc}}"""
    y = {{bezier}}(y0, y0 + 0.42 * (y1 - y0), y0 + 0.74 * (y1 - y0), y1)
    {{izq}} = {{bezier}}(a[0], a[0], b[0], b[0])
    {{der}} = {{bezier}}(a[1], a[1], b[1], b[1])
    return np.concatenate([{{izq}}, {{der}}[::-1]]), np.concatenate([y, y[::-1]])

## ---- py-curva ----
fig, {{ejes}} = plt.subplots(1, 2, figsize=(7, 3.9), facecolor="#050505")
a, b, y0, y1 = (-360, -110), (-150, -40), 310, 0
{{ejes}}[0].fill([a[0], a[1], b[1], b[0]], [y0, y0, y1, y1], color="#16a34a")
{{ejes}}[1].fill(*{{cinta}}(a, b, y0, y1), color="#16a34a")
for i, (x, y, txt) in enumerate([(a[0], y0, "{{c_1}}"), (a[0], y0 - 0.42 * 310, "{{c_2}}"),
                                 (b[0], y0 - 0.74 * 310, "{{c_3}}"), (b[0], y1, "{{c_4}}")]):
    {{ejes}}[1].plot(x, y, "o", color="#ffd166", zorder=3)
    {{ejes}}[1].text(x - 14, y, txt, color="#ffd166", ha="right", va="center", fontsize=9)
{{ejes}}[1].plot([a[0], a[0]], [y0, y0 - 0.42 * 310], ":", color="#ffd166")
{{ejes}}[1].plot([b[0], b[0]], [y1, y0 - 0.74 * 310], ":", color="#ffd166")
for ax, t in zip({{ejes}}, ["{{t_recto}}", "{{t_curvo}}"]):
    ax.set(xlim=(-580, -30), ylim=(-15, 325))
    ax.axis("off")
    ax.set_title(t, color="white", fontsize=10, fontweight="bold", loc="left")
fig.tight_layout()

## ---- py-guardar0 ----
fig.savefig("{{out}}/{{f}}-curva-py.png", dpi=200, bbox_inches="tight", facecolor=fig.get_facecolor())

## ---- py-separar ----
def {{separar}}({{centros}}, {{minimo}}):
    x = np.array({{centros}}, float)
    for _ in range(200):
        for i in range(len(x) - 1):
            {{media}} = ({{minimo}} - (x[i + 1] - x[i])) / 2
            if {{media}} > 0:
                x[i] -= {{media}}
                x[i + 1] += {{media}}
    return x

## ---- py-embudo ----
def {{embudo}}(ax, d, {{paso_v}}, {{minimo}}=74, {{desde}}=0, {{letra}}=8.5, {{salto}}=32):
    for {{lado}}, color, {{borde}}, y0, y1 in [("{{origen}}", "#16a34a", "#4ade80", 330, 20),
                                      ("{{destino}}", "#dc2626", "#fca5a5", -330, -20)]:
        z = d[d["{{lado}}"] == {{lado}}]
        w0, w1 = {{repartir}}(z["mbd"], 720, 18), {{repartir}}(z["mbd"], 302, 0)
        {{parte}} = 100 * z["mbd"].to_numpy() / z["mbd"].sum()
        for a0, a1, b0, b1 in zip(*w0, *w1):
            ax.fill(*{{cinta}}((a0, a1), (b0, b1), y0, y1), facecolor=color, edgecolor={{borde}}, linewidth=0.5)
        {{ver}} = {{parte}} >= {{desde}}
        x = {{separar}}(((w0[0] + w0[1]) / 2)[{{ver}}], {{minimo}})
        s = np.sign(y0)
        for xi, {{nombre}}, p in zip(x, z["{{lugar}}"][{{ver}}], {{parte}}[{{ver}}]):
            ax.text(xi, y0 + s * 12, f"{p:.0f}%", color="white", fontsize={{letra}} + 1.5,
                    fontweight="bold", ha="center", va="bottom" if s > 0 else "top")
            ax.text(xi, y0 + s * (12 + {{salto}}), textwrap.fill({{nombre}}, {{largo}}), color="#f2f2f2", fontsize={{letra}},
                    ha="center", va="bottom" if s > 0 else "top", linespacing=1.05)
    ax.text(0, 0, {{paso_v}}, color="white", fontsize={{letra}} + 2, fontweight="bold", ha="center", va="center")
    ax.set(xlim=(-420, 420), ylim=(-480, 480))
    ax.axis("off")

## ---- py-final ----
fig, ax = plt.subplots(figsize=(7, 7.6), facecolor="#050505")
{{embudo}}(ax, {{ormuz}}, "{{paso}}")
ax.text(0, 455, "{{Origen}}", color="#ffd166", fontsize=9, fontweight="bold", ha="center")
ax.text(0, -465, "{{Destino}}", color="#ffd166", fontsize=9, fontweight="bold", ha="center")
fig.subplots_adjust(left=0.02, right=0.98, top=0.9, bottom=0.05)
fig.text(0.03, 0.955, "{{t_final}}", color="#ffd166", fontsize=12.3, fontweight="bold")
fig.text(0.03, 0.927, "{{s_final}}", color="#b8b8b8", fontsize=9)
fig.text(0.03, 0.02, "{{n_eia}}", color="#b8b8b8", fontsize=8)

## ---- py-guardar1 ----
fig.savefig("{{out}}/{{f}}-final-py.png", dpi=200, facecolor=fig.get_facecolor())

## ---- py-todos ----
fig, {{ejes}} = plt.subplots(3, 2, figsize=(7, 9.6), facecolor="#050505")
for ax, {{paso_v}} in zip({{ejes}}.flat, {{flujos}}["{{estrecho}}"].unique()):
    d = {{flujos}}[{{flujos}}["{{estrecho}}"] == {{paso_v}}]
    {{embudo}}(ax, d, {{paso_v}}, {{minimo}}=125, {{desde}}=8, {{letra}}=6.5, {{salto}}=60)
    total = d.loc[d["{{lado}}"] == "{{origen}}", "mbd"].sum()
    ax.text(0, -55, format(total, ".1f"){{pycoma}} + " {{unidad}}", color="white", fontsize=7, ha="center", va="center")
fig.subplots_adjust(left=0.01, right=0.99, top=0.93, bottom=0.03, wspace=0.03, hspace=0.05)
fig.text(0.02, 0.972, "{{t_todos}}", color="#ffd166", fontsize=12.3, fontweight="bold")
fig.text(0.02, 0.95, "{{s_todos}}", color="#b8b8b8", fontsize=9)
fig.text(0.02, 0.012, "{{n_todos}}", color="#b8b8b8", fontsize=7.5)

## ---- py-guardar2 ----
fig.savefig("{{out}}/{{f}}-todos-py.png", dpi=200, facecolor=fig.get_facecolor())
