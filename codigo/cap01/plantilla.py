## ---- py-datos ----
import pandas as pd
import matplotlib.pyplot as plt

{{liga}} = pd.read_csv("{{csv}}")
print({{liga}}.head(4))

## ---- py-primero ----
{{alfabetico}} = {{liga}}.sort_values("{{equipo}}")

fig, ax = plt.subplots(figsize=(7, 3.8))
ax.bar({{alfabetico}}["{{equipo}}"], {{alfabetico}}["{{puntos}}"])

## ---- py-guardar1 ----
fig.savefig("img/{{f}}-primero-py.png", dpi=200, bbox_inches="tight")

## ---- py-neutro ----
def {{ranking}}({{colores}}, {{titulo}}, {{bajada}}="", {{negrita}}="normal"):
    fig, ax = plt.subplots(figsize=(7, 5))
    fig.subplots_adjust(left=0.29, right=0.98, top=0.88, bottom=0.07)
    {{barras}} = ax.barh({{liga}}["{{equipo}}"], {{liga}}["{{puntos}}"], color={{colores}}, height=0.72)
    ax.bar_label({{barras}}, padding=4, fontsize=9)
    ax.invert_yaxis()  # {{c_orden_py}}
    ax.set_xlim(0, 70)
    ax.set_xticks([])
    ax.tick_params(length=0)
    ax.spines[:].set_visible(False)
    fig.suptitle({{titulo}}, x=0.02, ha="left", fontweight={{negrita}})
    fig.text(0.02, 0.905, {{bajada}}, color="#666666", fontsize=9.5)
    fig.text(0.02, 0.02, "{{n}}", color="#666666", fontsize=7.5)
    return fig, ax

fig, ax = {{ranking}}("#8fa3b8", "{{t2}}")

## ---- py-guardar2 ----
fig.savefig("img/{{f}}-neutro-py.png", dpi=200, bbox_inches="tight")

## ---- py-funcion ----
def {{resaltar}}({{destacados}}, {{titulo}}, {{bajada}}):
    {{colores}} = [{{destacados}}.get(e, "#d5d9de") for e in {{liga}}["{{equipo}}"]]
    return {{ranking}}({{colores}}, {{titulo}}, {{bajada}}, {{negrita}}="bold")

## ---- py-lideres ----
{{lideres}} = ["Colo Colo", "Universidad de Chile", "Universidad Católica"]

fig, ax = {{resaltar}}(
    dict.fromkeys({{lideres}}, "#257de0"),
    "{{t3}}",
    "{{s3}}",
)

## ---- py-guardar3 ----
fig.savefig("img/{{f}}-lideres-py.png", dpi=200, bbox_inches="tight")

## ---- py-final ----
fig, ax = {{resaltar}}(
    {"Cobresal": "#257de0", "Unión La Calera": "#f47230"},
    "{{t4}}",
    "{{s4}}",
)
ax.text(38, "Cobresal", "{{a_cob}}", va="center", fontsize=9.5)
ax.text(38, "Unión La Calera", "{{a_cal}}", va="center", fontsize=9.5, fontweight="bold")

## ---- py-guardar4 ----
fig.savefig("img/{{f}}-final-py.png", dpi=200, bbox_inches="tight")

## ---- py-eje ----
{{extremos}} = {{liga}}.iloc[[0, -1]]
fig, axs = plt.subplots(1, 2, figsize=(7.6, 1.9), sharey=True)
for ax, {{desde}} in zip(axs, [0, 25]):
    {{barras}} = ax.barh({{extremos}}["{{equipo}}"], {{extremos}}["{{puntos}}"], color="#257de0", height=0.55)
    ax.bar_label({{barras}}, padding=4)
    ax.set_xlim({{desde}}, {{desde}} + (65 - {{desde}}) * 1.2)
    ax.set_xticks([{{desde}}, 65])
    ax.set_title(f"{{t_eje}} {{{desde}}}", loc="left", fontsize=11, fontweight="bold")
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(length=0)
axs[0].invert_yaxis()

## ---- py-guardar5 ----
fig.savefig("img/{{f}}-eje-py.png", dpi=200, bbox_inches="tight")
