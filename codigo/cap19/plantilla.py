## ---- py-datos ----
import pandas as pd
import matplotlib.pyplot as plt

{{precios}} = pd.read_csv("{{csv}}", parse_dates=["{{fecha}}"])[["{{fecha}}", "brent"]].dropna()
{{ipc}} = pd.read_csv("{{csv2}}", parse_dates=["{{fecha}}"])
{{pasos}} = pd.read_csv("{{csv3}}")

{{precios}}["{{anio}}"] = {{precios}}["{{fecha}}"].dt.year
{{cierre}} = {{precios}}.groupby("{{anio}}")["brent"].last().shift(1)
{{precios}}["{{var}}"] = 100 * ({{precios}}["brent"] / {{precios}}["{{anio}}"].map({{cierre}}) - 1)
{{precios}}["{{dia}}"] = {{precios}}.groupby("{{anio}}").cumcount() + 1

## ---- py-cifras ----
{{actual}} = {{precios}}[{{precios}}["{{anio}}"] == 2026]
{{ormuz}} = {{pasos}}.loc[{{pasos}}["{{estrecho}}"] == "{{ormuz}}", "{{sem}}"].iloc[0]
{{promedio}} = {{precios}}.groupby("{{anio}}")["brent"].mean()
{{cifras}} = {
    "brent": {{actual}}["{{var}}"].iloc[-1], "brent_max": {{actual}}["{{var}}"].max(),
    "{{ipc}}": {{ipc}}["{{doce}}"].iloc[-1], "{{ipc}}_min": {{ipc}}["{{doce}}"].tail(11).min(),
    "{{ormuz}}": {{ormuz}}, "{{parte}}": 100 * {{ormuz}} / 79.8,  # {{c_total}}
    "{{promedio}}_2025": {{promedio}}[2025], "{{promedio}}_2026": {{promedio}}[2026]}
for k, v in {{cifras}}.items():
    print(f"{k:15} {v:6.1f}")

## ---- py-comprobar ----
{{pico}} = {{actual}}.loc[{{actual}}["{{var}}"].idxmax()]
{{antes}} = {{precios}}[({{precios}}["{{anio}}"] < 2026) & ({{precios}}["{{dia}}"] <= {{pico}}["{{dia}}"])]
print({{pico}}["{{fecha}}"].date(), round({{antes}}["{{var}}"].max(), 1))
{{alta}} = {{ipc}}[({{ipc}}["{{doce}}"] >= {{ipc}}["{{doce}}"].iloc[-1]) & ({{ipc}}["{{fecha}}"] < {{ipc}}["{{fecha}}"].max())]
print({{alta}}["{{fecha}}"].iloc[-1].date(), {{alta}}["{{doce}}"].iloc[-1])

## ---- py-piezas ----
{{azul}}, {{naranjo}}, {{gris}}, {{tinta}} = "#257de0", "#f47230", "#666666", "#191919"

def {{num}}(x, d=0):
    return f"{x:.{d}f}".replace(".", "{{sep}}")

def {{limpio}}(ax, {{titulo}}, {{bajada}}):
    ax.spines[["top", "left", "right"]].set_visible(False)
    ax.spines["bottom"].set_color("#cccccc")
    ax.tick_params(length=0, colors={{gris}}, labelsize=8)
    ax.set_axisbelow(True)
    ax.annotate({{titulo}}, (0, 1), xytext=(0, 18), xycoords="axes fraction", textcoords="offset points",
                fontsize=10, fontweight="bold", color={{tinta}})
    ax.annotate({{bajada}}, (0, 1), xytext=(0, 6), xycoords="axes fraction", textcoords="offset points",
                fontsize=8, color={{gris}})

def {{tarjeta}}(fig, x, {{cifra}}, {{texto}}, {{color}}):
    fig.text(x, 0.868, {{cifra}}, fontsize=25, fontweight="bold", color={{color}}, va="center")
    fig.text(x, 0.838, {{texto}}, fontsize=8, color={{tinta}}, va="top", linespacing=1.35)

## ---- py-pagina ----
import textwrap

fig = plt.figure(figsize=(7, 8.8), facecolor="white")
fig.text(0.05, 0.965, "{{titular}}", fontsize=14.5, fontweight="bold", color={{tinta}})
fig.text(0.05, 0.94, "{{sub}}", fontsize=9, color={{gris}})
fig.add_artist(plt.Line2D([0.05, 0.965], [0.925, 0.925], color={{tinta}}, linewidth=1))

for x, c, t, {{color}} in (
        (0.05, "+" + {{num}}({{cifras}}["brent"]) + "%", "{{m1}}".format(x={{num}}({{cifras}}["brent_max"])), {{naranjo}}),
        (0.37, {{num}}({{cifras}}["{{ipc}}"], 1) + "%", "{{m2}}".format(x={{num}}({{cifras}}["{{ipc}}_min"], 1)), {{azul}}),
        (0.69, {{num}}({{cifras}}["{{parte}}"]) + "%", "{{m3}}".format(x={{num}}({{cifras}}["{{ormuz}}"], 1)), {{tinta}})):
    {{tarjeta}}(fig, x, c, textwrap.fill(t, 34), {{color}})

a = fig.add_axes([0.09, 0.4, 0.875, 0.295])
for {{anio}}, d in {{precios}}[{{precios}}["{{anio}}"].between(1988, 2025)].groupby("{{anio}}"):
    a.plot(d["{{dia}}"], d["{{var}}"], color="#8a8a8a", alpha=0.3, linewidth=0.6)
a.plot({{actual}}["{{dia}}"], {{actual}}["{{var}}"], color={{naranjo}}, linewidth=2.2)
a.axhline(0, color={{tinta}}, linewidth=0.7)
{{limpio}}(a, "{{ta}}", "{{sa}}")
{{inicio}} = {{actual}}.groupby({{actual}}["{{fecha}}"].dt.month)["{{dia}}"].min()
a.set_xticks({{inicio}}[::2], "{{nombres_t}}".split(","))
a.set_xlim(0, 262)
a.yaxis.set_major_formatter("{x:.0f}%")
a.text({{pico}}["{{dia}}"] + 4, {{pico}}["{{var}}"] - 2, "2026", color={{naranjo}}, fontweight="bold", fontsize=10)

b = fig.add_axes([0.07, 0.08, 0.4, 0.22])
b.axhspan(2, 4, color="#eeeeee")
b.plot({{ipc}}["{{fecha}}"], {{ipc}}["{{doce}}"], color={{azul}}, linewidth=1.8)
b.scatter({{ipc}}["{{fecha}}"].iloc[-1], {{ipc}}["{{doce}}"].iloc[-1], color={{azul}}, s=18, zorder=3)
b.text(pd.Timestamp("2021-06-15"), 2.3, "{{rango}}", color={{gris}}, fontsize=7.5)
b.set_ylim(0, 15)
b.xaxis.set_major_formatter(plt.matplotlib.dates.DateFormatter("%Y"))
{{limpio}}(b, "{{tb}}", "{{sb}}")

c = fig.add_axes([0.69, 0.08, 0.275, 0.22])
o = {{pasos}}.sort_values("{{sem}}")
c.barh(o["{{estrecho}}"], o["{{sem}}"], color=[{{tinta}} if e == "{{ormuz}}" else "#c9cdd2" for e in o["{{estrecho}}"]], height=0.7)
for i, v in enumerate(o["{{sem}}"]):
    c.text(v + 0.5, i, {{num}}(v, 1), va="center", fontsize=7.5, color={{tinta}})
{{limpio}}(c, "", "")
c.spines["bottom"].set_visible(False)
c.set(xticks=[], xlim=(0, 27))
fig.text(0.53, 0.3 + 18 / 633, "{{tc}}", fontsize=10, fontweight="bold", color={{tinta}})
fig.text(0.53, 0.3 + 6 / 633, "{{sc}}", fontsize=8, color={{gris}})
fig.text(0.05, 0.022, "{{fuente}}", fontsize=6.6, color={{gris}})

## ---- py-guardar1 ----
fig.savefig("{{out}}/{{f}}-pagina-py.png", dpi=200, facecolor="white")
