## ---- py-datos ----
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

{{precios}} = pd.read_csv("{{csv}}", parse_dates=["{{fecha}}"])
print({{precios}}.tail(3).to_string(index=False))

## ---- py-preparar ----
def {{preparar}}({{precios}}, {{serie}}):
    d = {{precios}}[["{{fecha}}", {{serie}}]].dropna().rename(columns={{abre}}{{serie}}: "p"})
    d["{{anio}}"] = d["{{fecha}}"].dt.year
    {{cierre}} = d.groupby("{{anio}}")["p"].last().shift(1)
    d["{{var}}"] = 100 * (d["p"] / d["{{anio}}"].map({{cierre}}) - 1)
    d = d.dropna().copy()
    d["{{dia}}"] = d.groupby("{{anio}}").cumcount() + 1
    return d

{{brent}} = {{preparar}}({{precios}}, "brent")
{{actual}} = {{brent}}[{{brent}}["{{anio}}"] == 2026]
{{maximo}} = {{actual}}["{{var}}"].idxmax()
print({{actual}}.loc[[{{actual}}.index[0], {{maximo}}, {{actual}}.index[-1]]].to_string(index=False, float_format="%.1f"))

## ---- py-espagueti ----
fig, ax = plt.subplots(figsize=(7, 3.8))
{{color}} = plt.colormaps["hsv"](np.linspace(0, 1, 39))
for c, (a, d) in zip({{color}}, {{brent}}.groupby("{{anio}}")):
    ax.plot(d["{{dia}}"], d["{{var}}"], color=c, linewidth=1, label=a)
ax.legend(ncols=3, fontsize=6, loc="center left", bbox_to_anchor=(1, 0.5), frameon=False)
ax.set_title("{{t_esp}}", loc="left", fontweight="bold")
ax.spines[["top", "right"]].set_visible(False)

## ---- py-guardar0 ----
fig.savefig("{{out}}/{{f}}-espagueti-py.png", dpi=200, bbox_inches="tight", facecolor="white")

## ---- py-lugar ----
for k in (20, 66, 150, 248):
    d = {{brent}}[{{brent}}["{{dia}}"] == k].sort_values("{{var}}", ascending=False).reset_index(drop=True)
    {{lugar}} = d.index[d["{{anio}}"] == 2026][0]
    o = d[d["{{anio}}"] < 2026].iloc[0]
    print(k, {{lugar}} + 1, round(d.loc[{{lugar}}, "{{var}}"], 1), "|", o["{{anio}}"], round(o["{{var}}"], 1))

## ---- py-dibujar ----
{{nombres}} = "{{nombres_t}}".split(",")
{{inicio_mes}} = {{actual}}.groupby({{actual}}["{{fecha}}"].dt.month)["{{dia}}"].min()

def {{dibujar}}(ax, d, {{color}}="#ffb000", {{limites}}=None, {{salto}}=1):
    {{actual}}, {{otros}} = d[d["{{anio}}"] == 2026], d[d["{{anio}}"] < 2026]
    for _, o in {{otros}}.groupby("{{anio}}"):
        ax.plot(o["{{dia}}"], o["{{var}}"], color="white", alpha=0.22, linewidth=0.7)
    ax.axhline(0, color="white", alpha=0.6, linewidth=0.7)
    ax.plot({{actual}}["{{dia}}"], {{actual}}["{{var}}"], color={{color}}, linewidth=2.4, zorder=5)
    ax.scatter({{actual}}["{{dia}}"].iloc[-1], {{actual}}["{{var}}"].iloc[-1], color={{color}}, s=22, zorder=6)
    ax.set_xticks({{inicio_mes}}[::{{salto}}], {{nombres}}[::{{salto}}])
    ax.set(xlim=(0, 262), ylim={{limites}})
    ax.yaxis.set_major_formatter("{x:.0f}%")
    ax.set_facecolor("black")
    ax.grid(axis="y", color="white", alpha=0.09)
    ax.tick_params(colors="#c8c8c8", length=0, labelsize=8)
    ax.spines[:].set_visible(False)

## ---- py-final ----
fig, ax = plt.subplots(figsize=(7, 5), facecolor="black")
{{dibujar}}(ax, {{brent}})
{{ultimo}} = {{brent}}[{{brent}}["{{anio}}"] < 2026].groupby("{{anio}}").last()
for a in (1999, 2009, 2008):
    ax.text({{ultimo}}.loc[a, "{{dia}}"] + 3, {{ultimo}}.loc[a, "{{var}}"], a, color="#c8c8c8", fontsize=8.5, va="center")
{{maximo}} = {{actual}}.loc[{{actual}}["{{var}}"].idxmax()]
ax.text({{maximo}}["{{dia}}"] - 4, {{maximo}}["{{var}}"] + 3, "{{pico}}", color="#ffb000", fontsize=10, fontweight="bold", ha="right")
ax.text(252, {{actual}}["{{var}}"].iloc[-1] - 9, "{{hoy}}", color="#ffb000", fontsize=10, fontweight="bold",
        bbox=dict(facecolor="black", edgecolor="none", pad=1), zorder=7)
ax.set(xlim=(0, 292), ylim=(-92, 158))
fig.subplots_adjust(left=0.075, right=0.985, top=0.87, bottom=0.12)
fig.text(0.02, 0.945, "{{t_final}}", color="#ffb000", fontsize=13, fontweight="bold")
fig.text(0.02, 0.905, "{{s_final}}", color="#b8b8b8", fontsize=8.6)
fig.text(0.02, 0.022, "{{n_final}}", color="#b8b8b8", fontsize=7.8)

## ---- py-guardar1 ----
fig.savefig("{{out}}/{{f}}-final-py.png", dpi=200, facecolor="black")

## ---- py-paneles ----
fig, {{paneles}} = plt.subplots(2, 2, figsize=(7, 5.8), facecolor="black")
for ax, (s, t, c, l) in zip({{paneles}}.flat, [
        ("brent", "{{p_brent}}", "#ffb000", (-100, 155)), ("wti", "{{p_wti}}", "#ff7a3d", (-100, 155)),
        ("real", "{{p_real}}", "#3ddc84", (-40, 85)), ("yen", "{{p_yen}}", "#4cc3ff", (-40, 85))]):
    d = {{preparar}}({{precios}}, s)
    {{dibujar}}(ax, d, c, l, {{salto}}=3)
    v = d[d["{{anio}}"] == 2026]["{{var}}"].iloc[-1]
    ax.set_title(f"{t}: {v:+.0f}%", color=c, fontsize=10, fontweight="bold", loc="left")
fig.subplots_adjust(left=0.075, right=0.985, top=0.86, bottom=0.09, hspace=0.32, wspace=0.18)
fig.text(0.02, 0.95, "{{t_panel}}", color="white", fontsize=12, fontweight="bold")
fig.text(0.02, 0.918, "{{s_panel}}", color="#b8b8b8", fontsize=8.6)
fig.text(0.02, 0.018, "{{n_panel}}", color="#b8b8b8", fontsize=7)

## ---- py-guardar2 ----
fig.savefig("{{out}}/{{f}}-paneles-py.png", dpi=200, facecolor="black")

## ---- py-activos ----
{{activos}} = pd.read_csv("{{csv2}}", parse_dates=["{{fecha}}"])
{{todos}} = {{precios}}[["{{fecha}}", "wti"]].merge({{activos}}, on="{{fecha}}")
{{series}} = {s: {{preparar}}({{todos}}, s) for s in {{todos}}.columns[1:]}
for s, d in {{series}}.items():
    {{fin}} = d.groupby("{{anio}}")["{{var}}"].last()
    print(s, len({{fin}}), d["{{var}}"].min().round(1), d["{{var}}"].max().round(1), "|", {{fin}}[2026].round(1), int(({{fin}} > {{fin}}[2026]).sum()) + 1)

## ---- py-ficha ----
def {{ficha}}(ax, d, {{nombre}}, {{unidad}}, {{fuente}}, {{limites}}):
    {{dibujar}}(ax, d, "#ffd166", {{limites}}, {{salto}}=2)
    v = d.loc[d["{{anio}}"] == 2026, "{{var}}"].iloc[-1]
    {{pon}} = lambda x, y, t, **k: ax.text(x, y, t{{menos}}, transform=ax.transAxes, va="top", **k)
    {{pon}}(-0.1, 1.33, {{nombre}}, color="white", fontsize=10, fontweight="bold")
    {{pon}}(-0.1, 1.215, {{unidad}}, color="#9aa0aa", fontsize=7.2)
    {{pon}}(0.36, 1.32, "{{este}}", color="#c8c8c8", fontsize=8)
    {{pon}}(0.485, 1.32, f"{v:+.1f}%", color="#7dff9b" if v > 0 else "#ff7070", fontsize=8, fontweight="bold")
    {{pon}}(0.69, 1.32, "{{alfecha}}", color="#c8c8c8", fontsize=8)
    {{pon}}(0.36, 1.21, f"{{minimo_t}} {d['{{var}}'].min():+.1f}%", color="#c8c8c8", fontsize=8)
    {{pon}}(0.69, 1.21, f"{{maximo_t}} {d['{{var}}'].max():+.1f}%", color="#c8c8c8", fontsize=8)
    {{pon}}(-0.1, -0.13, f"{{fuente_t}}: {{{fuente}}}", color="#9aa0aa", fontsize=6.6)
    {{pon}}(1, -0.13, f"{d['{{anio}}'].min()}–2026", color="#9aa0aa", fontsize=6.6, ha="right")

## ---- py-tablero ----
fig, {{ejes}} = plt.subplots(2, 2, figsize=(7, 6.4), facecolor="black")
{{fichas}} = [("wti", "{{p_wti}}", "{{u1}}", "EIA", (-100, 155)), ("metal", "{{a_metal}}", "{{u2}}", "{{sim}}", (-45, 75)),
          ("{{bolsa_1}}", "{{a_b1}}", "{{u3}}", "{{sim}}", (-60, 60)), ("{{bolsa_2}}", "{{a_b2}}", "{{u3}}", "{{sim}}", (-45, 190))]
for ax, (s, {{nombre}}, {{unidad}}, {{fuente}}, {{limites}}) in zip({{ejes}}.flat, {{fichas}}):
    {{ficha}}(ax, {{series}}[s], {{nombre}}, {{unidad}}, {{fuente}}, {{limites}})
fig.subplots_adjust(left=0.07, right=0.985, top=0.8, bottom=0.085, hspace=0.62, wspace=0.2)
fig.text(0.02, 0.955, "{{t_tab}}", color="#ffd166", fontsize=12.5, fontweight="bold")
fig.text(0.02, 0.925, "{{s_tab}}", color="#b8b8b8", fontsize=8.4)
fig.text(0.02, 0.012, "{{n_tab}}", color="#b8b8b8", fontsize=7)

## ---- py-guardar4 ----
fig.savefig("{{out}}/{{f}}-tablero-py.png", dpi=200, facecolor="black")

## ---- py-guardar3 ----
import json
with open("{{out}}/{{f}}-anios.js", "w", encoding="utf8") as o:
    o.write("window.ANIOS=" + json.dumps({int(a): d["{{var}}"].round(1).tolist() for a, d in {{brent}}.groupby("{{anio}}")},
                                         separators=(",", ":")) + ";\n")
    o.write("window.TABLERO=" + json.dumps([[n, u, f, [round(d.min()), round(d.max())],
        {int(a): x["{{var}}"].round().astype(int).tolist() for a, x in {{series}}[s].groupby("{{anio}}")}]
        for s, n, u, f, _ in {{fichas}} for d in [{{series}}[s]["{{var}}"]]], ensure_ascii=False, separators=(",", ":")) + ";\n")
