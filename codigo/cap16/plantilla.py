## ---- py-datos ----
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy.interpolate import CubicSpline

{{tasas}} = pd.read_csv("{{csv}}", index_col="{{mes}}")
{{plazos}} = np.array([1, 3, 6, 12, 24, 36, 48, 60, 120])
{{Y}} = {{tasas}}.to_numpy()
print({{tasas}}.loc[[170, 209, 240]].to_string())

## ---- py-crudo ----
fig, ax = plt.subplots(figsize=(7, 3.4))
for i, p in enumerate({{plazos}}):
    ax.plot({{tasas}}.index, {{Y}}[:, i], label=p, linewidth=1.2)
ax.legend(title="{{leyenda}}", loc="center left", bbox_to_anchor=(1, 0.5), frameon=False, fontsize=8)
ax.set_xlabel("{{mes}}")
ax.spines[["top", "right"]].set_visible(False)
ax.set_title("{{t_crudo}}\n", loc="left", fontweight="bold", fontsize=11.5)
ax.text(0, 1.03, "{{s_crudo}}", transform=ax.transAxes, color="#666666", fontsize=9)
ax.text(0, -0.24, "{{n_sim}}", transform=ax.transAxes, color="#666666", fontsize=8)

## ---- py-guardar0 ----
fig.savefig("{{out}}/{{f}}-crudo-py.png", dpi=200, bbox_inches="tight")

## ---- py-eje ----
fig, {{ejes}} = plt.subplots(1, 2, figsize=(7, 3))
{{ejes}}[0].plot([str(p) for p in {{plazos}}], {{Y}}[169], "o-", color="#257de0", markersize=5)
{{ejes}}[1].plot({{plazos}}, {{Y}}[169], "o-", color="#257de0", markersize=5)
for ax, {{titulo}} in zip({{ejes}}, ("{{t_cat}}", "{{t_num}}")):
    ax.set_title({{titulo}}, loc="left", fontsize=9.5)
    ax.set(ylim=(0, 4), xlabel="{{eje_plazo}}")
    ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.suptitle("{{t_eje}}", x=0.02, y=1.09, ha="left", fontweight="bold")
fig.text(0.02, 0.985, "{{s_eje}}", color="#666666", fontsize=9)
fig.text(0.02, -0.04, "{{n_sim}}", color="#666666", fontsize=8)

## ---- py-guardar1 ----
fig.savefig("{{out}}/{{f}}-eje-py.png", dpi=200, bbox_inches="tight")

## ---- py-cargas ----
lam = 0.0609

def {{cargas}}({{plazo}}):
    x = lam * np.asarray({{plazo}})
    s = (1 - np.exp(-x)) / x
    return np.column_stack([np.ones(len(x)), s, s - np.exp(-x)])

print({{cargas}}([1, 30, 120]).round(2))

## ---- py-piezas ----
m = np.arange(1, 121)
fig, ax = plt.subplots(figsize=(7, 3.1))
for {{peso}}, {{pieza}}, c, dy in zip({{cargas}}(m).T, ("{{p1}}", "{{p2}}", "{{p3}}"), ("#191919", "#257de0", "#b84a10"), (0, 0.04, -0.04)):
    ax.plot(m, {{peso}}, color=c, linewidth=2)
    ax.text(122, {{peso}}[-1] + dy, {{pieza}}, color=c, va="center", fontsize=9.5)
ax.set(xlim=(0, 140), ylim=(0, 1.05), xlabel="{{eje_plazo}}")
ax.set_xticks([1, 12, 30, 60, 120])
ax.spines[["top", "right"]].set_visible(False)
ax.set_title("{{t_piezas}}\n", loc="left", fontweight="bold", fontsize=11.5)
ax.text(0, 1.03, "{{s_piezas}}", transform=ax.transAxes, color="#666666", fontsize=9)

## ---- py-guardar2 ----
fig.savefig("{{out}}/{{f}}-piezas-py.png", dpi=200, bbox_inches="tight")

## ---- py-ajuste ----
{{X}} = {{cargas}}({{plazos}})
{{betas}} = np.linalg.lstsq({{X}}, {{Y}}.T, rcond=None)[0].T  # {{c_mco}}
print({{betas}}[[169, 208, 239]].round(2))

{{error}} = {{Y}} - {{betas}} @ {{X}}.T
print(np.abs({{error}}).mean().round(3), np.abs({{error}}).max().round(3))

## ---- py-forward ----
def {{adelante}}(beta, m):  # {{c_fwd}}
    x = lam * m
    return beta[0] + beta[1] * np.exp(-x) + beta[2] * x * np.exp(-x)

{{spline}} = CubicSpline({{plazos}}, {{Y}}[239], bc_type="natural")
{{hoy}} = {
    "{{m1}}": ("#f47230", {{spline}}(m), {{spline}}(m) + m * {{spline}}(m, 1)),
    "{{m2}}": ("#257de0", {{cargas}}(m) @ {{betas}}[239], {{adelante}}({{betas}}[239], m))}

fig, {{ejes}} = plt.subplots(1, 2, figsize=(7, 3.4), sharey=True)
for {{modelo}}, (c, {{tasa}}, fwd) in {{hoy}}.items():
    print({{modelo}}, {{tasa}}.min().round(2), {{tasa}}.max().round(2), fwd.min().round(2), fwd.max().round(2))
    {{ejes}}[0].plot(m, {{tasa}}, color=c, linewidth=2, label={{modelo}})
    {{ejes}}[1].plot(m, fwd, color=c, linewidth=2)
{{ejes}}[0].scatter({{plazos}}, {{Y}}[239], color="#191919", s=18, zorder=3)
{{ejes}}[0].legend(frameon=False, fontsize=8.5)
for ax, {{titulo}} in zip({{ejes}}, ("{{f1}}", "{{f2}}")):
    ax.set_title({{titulo}}, loc="left", fontsize=9.5)
    ax.set_xlabel("{{eje_plazo}}")
    ax.set_xticks([1, 24, 60, 120])
    ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.suptitle("{{t_fwd}}", x=0.02, y=1.08, ha="left", fontweight="bold")
fig.text(0.02, 0.985, "{{s_fwd}}", color="#666666", fontsize=9)
fig.text(0.02, -0.04, "{{n_sim}}", color="#666666", fontsize=8)

## ---- py-guardar3 ----
fig.savefig("{{out}}/{{f}}-forward-py.png", dpi=200, bbox_inches="tight")

## ---- py-titulo ----
{{diferencia}} = pd.Series({{Y}}[:, 8] - {{Y}}[:, 0], index={{tasas}}.index)  # {{c_dif}}
{{reves}} = {{diferencia}}[{{diferencia}} < 0].index.to_series()
{{tramos}} = {{reves}}.groupby(({{reves}}.diff() != 1).cumsum()).agg(["min", "max", "count"])
print({{tramos}}.to_string(index=False))
print({{diferencia}}.idxmin(), {{diferencia}}.min().round(2), {{diferencia}}[240].round(2))

## ---- py-final ----
from matplotlib.colors import LinearSegmentedColormap

{{ambar}} = LinearSegmentedColormap.from_list("", ["#15171c", "#5c3700", "#a86500", "#ffb000", "#fff3cf"])
fig = plt.figure(figsize=(7, 6.4), facecolor="#0b0d11")
g = fig.add_gridspec(2, 2, left=0.055, right=0.985, top=0.855, bottom=0.115, hspace=0.42, wspace=0.13)
a, b, c = fig.add_subplot(g[0, 0]), fig.add_subplot(g[0, 1]), fig.add_subplot(g[1, :])

for {{mes}}, {{color}} in ((170, "#4fa8ff"), (209, "#f2f2f2"), (240, "#ffb000")):
    beta = {{betas}}[{{mes}} - 1]
    a.plot(m, {{cargas}}(m) @ beta, color={{color}}, linewidth=1.9)
    a.scatter({{plazos}}, {{Y}}[{{mes}} - 1], color={{color}}, s=11, zorder=3)
    b.plot(m, {{adelante}}(beta, m), color={{color}}, linewidth=1.9)
    c.axvline({{mes}}, color={{color}}, linestyle=":", linewidth=1.1)
    c.text({{mes}}, 122, {{mes}}, color={{color}}, fontsize=7.5, ha="center")
a.text(47, 1.9, "{{c170}}", color="#4fa8ff", fontsize=8.2, va="center")
a.text(14, 8.6, "{{c209}}", color="#f2f2f2", fontsize=8.2, va="center")
a.text(121, 6.1, "{{c240}}", color="#ffb000", fontsize=8.2, ha="right", va="center")

{{imagen}} = c.pcolormesh({{tasas}}.index, m, {{cargas}}(m) @ {{betas}}.T, cmap={{ambar}}, shading="nearest", rasterized=True)
c.bar({{reves}}, 8, bottom=-11, width=1, color="#f2f2f2")
c.text(21, -7, "{{al_reves}}", color="#f2f2f2", fontsize=7.5, ha="right", va="center")
c.set(xlim=(0, 243), ylim=(-12, 120), xlabel="{{mes}}", yticks=[1, 24, 60, 120], xticks=range(0, 241, 60))
{{barra}} = fig.colorbar({{imagen}}, ax=c, pad=0.015, fraction=0.025)
{{barra}}.ax.set_title("%", color="#b8b8b8", fontsize=8)
{{barra}}.outline.set_visible(False)

for ax, {{titulo}} in ((a, "{{h1}}"), (b, "{{h2}}"), (c, "{{h3}}")):
    ax.set_title({{titulo}}, loc="left", color="#f2f2f2", fontsize=9.5, pad=12 if ax is c else 6)
for ax, {{titulo}} in ((a, "{{eje_plazo}}"), (b, "{{eje_plazo_f}}")):
    ax.set(ylim=(0, 9.6), xticks=[1, 24, 60, 120], xlabel={{titulo}})
    ax.grid(color="#22262e", linewidth=0.6)
for ax in (a, b, c, {{barra}}.ax):
    ax.set_facecolor("#0b0d11")
    ax.tick_params(colors="#b8b8b8", length=0, labelsize=8)
    ax.xaxis.label.set(color="#b8b8b8", fontsize=8)
    ax.spines[:].set_visible(False)
fig.text(0.02, 0.955, "{{t_final}}", color="#ffb000", fontsize=12.5, fontweight="bold")
fig.text(0.02, 0.92, "{{s_final}}", color="#b8b8b8", fontsize=8.6)
fig.text(0.02, 0.02, "{{n_final}}", color="#b8b8b8", fontsize=7.6)

## ---- py-guardar4 ----
fig.savefig("{{out}}/{{f}}-final-py.png", dpi=200, facecolor=fig.get_facecolor())
with open("{{out}}/{{f}}-curva.js", "w") as {{archivo}}:  # {{c_js}}
    {{archivo}}.write(f"var CURVA={{L}}'y':{{{Y}}.tolist()},'b':{{{betas}}.round(3).tolist()}{{R}};")
