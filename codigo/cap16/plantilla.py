## ---- py-datos ----
import pandas as pd
import matplotlib.pyplot as plt

{{ipc}} = pd.read_csv("{{csv}}", parse_dates=["{{fecha}}"])
{{precios}} = pd.read_csv("{{csv3}}", parse_dates=["{{fecha}}"])
{{precios}} = {{precios}}[{{precios}}["{{fecha}}"] >= "2026-01-01"].dropna(subset=["brent"])

## ---- py-estilo ----
{{azul}} = "#257de0"

def {{estilo}}(ax, {{titulo}}, {{bajada}}, {{nota}}, {{base}}=9):
    ax.spines[["top", "left", "right"]].set_visible(False)
    ax.spines["bottom"].set_color("#cccccc")
    ax.grid(axis="y", color="#e6e6e6", linewidth=0.6)
    ax.set_axisbelow(True)
    ax.tick_params(length=0, colors="#666666", labelsize={{base}})
    ax.annotate({{titulo}}, (0, 1), xytext=(0, 2.1 * {{base}}), xycoords="axes fraction", textcoords="offset points",
                fontsize=1.25 * {{base}}, fontweight="bold", color="#191919")
    ax.annotate({{bajada}}, (0, 1), xytext=(0, 0.7 * {{base}}), xycoords="axes fraction", textcoords="offset points",
                fontsize={{base}}, color="#666666")
    ax.annotate({{nota}}, (0, 0), xytext=(0, -2.9 * {{base}}), xycoords="axes fraction", textcoords="offset points",
                fontsize=0.8 * {{base}}, color="#666666")

## ---- py-comparar ----
fig, axs = plt.subplots(2, 2, figsize=(7, 5.6))
for ax, d, {{col}} in ((axs[0, 0], {{ipc}}, "{{doce}}"), (axs[0, 1], {{precios}}, "brent")):
    ax.plot(d["{{fecha}}"], d[{{col}}])
    ax.tick_params(axis="x", rotation=45)
for ax, d, {{col}}, t, s, n in (
        (axs[1, 0], {{ipc}}, "{{doce}}", "{{t_inf}}", "{{s_inf}}", "{{n_inf}}"),
        (axs[1, 1], {{precios}}, "brent", "{{t_pet}}", "{{s_pet}}", "{{n_pet}}")):
    ax.plot(d["{{fecha}}"], d[{{col}}], color={{azul}}, linewidth=1.8)
    {{estilo}}(ax, t, s, n, {{base}}=7.5)
    ax.set_ylim(0)
axs[1, 0].xaxis.set_major_formatter(plt.matplotlib.dates.DateFormatter("%Y"))
axs[1, 1].xaxis.set_major_formatter(plt.matplotlib.dates.DateFormatter("%m"))
fig.tight_layout(h_pad=2)

## ---- py-guardar1 ----
fig.savefig("{{out}}/{{f}}-estilo-py.png", dpi=200, facecolor="white")

## ---- py-medidas ----
{{medidas}} = {"{{informe}}": (6.5, 3.8, 9), "{{lamina}}": (13.3, 7.5, 24)}  # {{ancho}}, {{alto}}, {{base}}

def {{guardar}}({{grafico}}, {{uso}}, {{nota}}):
    {{ancho}}, {{alto}}, {{base}} = {{medidas}}[{{uso}}]
    fig, ax = plt.subplots(figsize=({{ancho}}, {{alto}}))
    {{grafico}}(ax, {{base}})
    fig.savefig({{nota}} + "-" + {{uso}} + ".png", dpi=200, bbox_inches="tight")
    plt.close(fig)

def {{linea}}(ax, {{base}}):
    ax.plot({{ipc}}["{{fecha}}"], {{ipc}}["{{doce}}"], color={{azul}}, linewidth={{base}} / 5)
    ax.xaxis.set_major_formatter(plt.matplotlib.dates.DateFormatter("%Y"))
    ax.set_ylim(0, 15)
    {{estilo}}(ax, "{{t_inf}}", "{{s_inf}}", "{{n_inf}}", {{base}})

{{guardar}}({{linea}}, "{{informe}}", "{{out}}/{{f}}-{{inflacion}}")
{{guardar}}({{linea}}, "{{lamina}}", "{{out}}/{{f}}-{{inflacion}}")

## ---- py-guardar2 ----
import os
fig, axs = plt.subplots(1, 2, figsize=(7, 2.7))
for ax, b in zip(axs, (3.2, 7.6)):
    {{linea}}(ax, b)
axs[0].text(0, 1.32, "{{lam_mal}}", transform=axs[0].transAxes, fontsize=8, color="#c2410c", fontweight="bold")
axs[1].text(0, 1.32, "{{lam_bien}}", transform=axs[1].transAxes, fontsize=8, color="#c2410c", fontweight="bold")
fig.subplots_adjust(left=0.05, right=0.985, top=0.75, bottom=0.16, wspace=0.16)
fig.savefig("{{out}}/{{f}}-lamina-py.png", dpi=200, facecolor="white")
for u in ("{{informe}}", "{{lamina}}"):
    os.remove(f"{{out}}/{{f}}-{{inflacion}}-{u}.png")

## ---- py-parrafo ----
import textwrap

{{meses}} = "{{meses_t}}".split(",")

def {{num}}(x):
    return f"{x:.1f}".replace(".", "{{sep}}")

def {{mes_f}}(f):
    return {{meses}}[f.month - 1] + " {{de}}" + str(f.year)

def {{parrafo}}({{ipc}}):
    f, v = {{ipc}}["{{fecha}}"].iloc[-1], {{ipc}}["{{doce}}"].iloc[-1]
    d = round(v - 3, 1)
    {{compara}} = "{{igual}}" if d == 0 else ("{{sobre}}" if d > 0 else "{{bajo}}").format(d={{num}}(abs(d)))
    {{antes}} = {{ipc}}.iloc[:-1]
    {{altos}} = {{antes}}[{{antes}}["{{doce}}"] >= v]
    c = round(v - {{antes}}["{{doce}}"].iloc[-1], 1)
    if c > 0 and len({{altos}}) and {{altos}}.index[-1] < {{ipc}}.index[-1] - 6:
        {{lugar}} = "{{desde}}".format(m={{mes_f}}({{altos}}["{{fecha}}"].iloc[-1]))
    elif c == 0:
        {{lugar}} = "{{queda}}"
    else:
        {{lugar}} = ("{{sube}}" if c > 0 else "{{baja}}").format(d={{num}}(abs(c)))
    return "{{frase}}".format({{mes}}={{mes_f}}(f), v={{num}}(v), {{compara}}={{compara}}, {{lugar}}={{lugar}})

print(textwrap.fill({{parrafo}}({{ipc}}), 76))

## ---- py-cambio ----
{{ensayo}} = {{ipc}}.copy()
{{ensayo}}.loc[{{ensayo}}.index[-1], "{{doce}}"] = 2.7
print(textwrap.fill({{parrafo}}({{ensayo}}), 76))
print(textwrap.fill({{parrafo}}({{ipc}}.iloc[:-4]), 76))

## ---- py-revisar ----
def {{revisar}}({{ipc}}, {{cierre}}):
    {{problemas}} = []
    {{todos}} = pd.date_range({{ipc}}["{{fecha}}"].min(), {{ipc}}["{{fecha}}"].max(), freq="MS")
    if len({{todos}}) != len({{ipc}}):
        {{problemas}}.append("{{p1}}")
    if {{ipc}}["{{doce}}"].isna().any():
        {{problemas}}.append("{{p2}}")
    if not {{ipc}}["{{doce}}"].dropna().between(-5, 30).all():
        {{problemas}}.append("{{p3}}")
    if {{ipc}}["{{fecha}}"].max() != pd.Timestamp({{cierre}}):
        {{problemas}}.append("{{p4}}")
    return "{{ok}}" if not {{problemas}} else "; ".join({{problemas}})

print({{revisar}}({{ipc}}, "2026-11-01"))
{{ensayo}}.loc[3, "{{doce}}"] = 48
print({{revisar}}({{ensayo}}.drop(index=10), "2026-12-01"))

## ---- py-secreto ----
{{empresas}} = pd.read_csv("{{csv2}}")

def {{peligro}}({{empresas}}):
    g = {{empresas}}.groupby("{{sector}}")["{{ventas}}"]
    r = pd.DataFrame({"{{n}}": g.size(), "{{total}}": g.sum(), "{{mayor}}": g.max(),
                      "{{segunda}}": g.apply(lambda v: v.nlargest(2).iloc[-1])})
    r["{{error}}"] = (100 * (r["{{total}}"] - r["{{segunda}}"] - r["{{mayor}}"]) / r["{{mayor}}"]).round(1)
    r["{{sale}}"] = (r["{{n}}"] >= 4) & (r["{{error}}"] >= 20)
    return r

print({{peligro}}({{empresas}}))

## ---- py-agrupar ----
{{grupos}} = {{empresas}}.copy()
{{grupos}}["{{sector}}"] = {{grupos}}["{{sector}}"].replace({"{{energia}}": "{{fusion}}", "{{puertos}}": "{{fusion}}"})
print({{peligro}}({{grupos}}))

## ---- py-barras ----
fig, axs = plt.subplots(2, 1, figsize=(7, 4.6), height_ratios=[6, 5])
for ax, r, t in ((axs[0], {{peligro}}({{empresas}}), "{{t_sec1}}"), (axs[1], {{peligro}}({{grupos}}), "{{t_sec2}}")):
    r = r.sort_values("{{total}}")
    ax.barh(r.index, r["{{total}}"], color=[{{azul}} if s else "#f47230" for s in r["{{sale}}"]], height=0.72)
    for i, (v, s) in enumerate(zip(r["{{total}}"], r["{{sale}}"])):
        ax.text(v + 18, i, f"{v:,}".replace(",", "{{miles}}"), va="center", fontsize=8.5, color="#191919")
    ax.set_title(t, loc="left", fontsize=9.5, fontweight="bold", color="#191919")
    ax.set(xlim=(0, 2100), xticks=[])
    ax.spines[:].set_visible(False)
    ax.tick_params(length=0, labelsize=8.5)
fig.text(0.02, 0.955, "{{t_sec}}", fontsize=12, fontweight="bold", color="#191919")
fig.text(0.02, 0.912, "{{s_sec}}", fontsize=9, color="#666666")
fig.subplots_adjust(left=0.18, right=0.98, top=0.83, bottom=0.03, hspace=0.24)

## ---- py-guardar3 ----
fig.savefig("{{out}}/{{f}}-secreto-py.png", dpi=200, facecolor="white")
