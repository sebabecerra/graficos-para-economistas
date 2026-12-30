## ---- py-datos ----
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap, to_hex, to_rgb

{{bancos}} = pd.DataFrame({"{{banco}}": [f"{{Banco}} {i}" for i in range(1, 6)], "{{cuota}}": [20, 23, 17, 21, 19]})
print({{bancos}})

## ---- py-primero ----
fig, ax = plt.subplots(figsize=(6, 3.6))
ax.pie({{bancos}}["{{cuota}}"])
ax.legend({{bancos}}["{{banco}}"], loc="center left", bbox_to_anchor=(1, 0.5))

## ---- py-guardar1 ----
fig.savefig("img/{{f}}-primero-py.png", dpi=200, bbox_inches="tight")

## ---- py-cortado ----
{{bancos}} = {{bancos}}.sort_values("{{cuota}}", ascending=False)  # {{c_orden}}

def {{barras}}(ax, {{titulo}}):
    ax.bar({{bancos}}["{{banco}}"], {{bancos}}["{{cuota}}"], color="#257de0", width=0.7)
    ax.set_title({{titulo}}, fontsize=11)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(length=0, labelsize=7.5)

fig, ({{izq}}, {{der}}) = plt.subplots(1, 2, figsize=(7, 3.4))
{{barras}}({{izq}}, "{{t_corte}}")
{{izq}}.set_ylim(16, 24)
{{barras}}({{der}}, "{{t_cero}}")

## ---- py-guardar2 ----
fig.savefig("img/{{f}}-cortado-py.png", dpi=200, bbox_inches="tight")

## ---- py-colores ----
def {{lineal}}(x):
    return np.where(x <= 0.04045, x / 12.92, ((x + 0.055) / 1.055) ** 2.4)

def {{pantalla}}(x):
    x = np.clip(x, 0, 1)
    return np.where(x <= 0.0031308, 12.92 * x, 1.055 * x ** (1 / 2.4) - 0.055)

def {{aplicar}}({{colores}}, {{matriz}}):  # {{c_forma}}
    return {{pantalla}}({{lineal}}(np.asarray({{colores}})) @ {{matriz}}.T)

{{a_gris}} = np.tile([0.2126, 0.7152, 0.0722], (3, 1))
{{deutan}} = np.array([[0.367322, 0.860646, -0.227968],
                   [0.280085, 0.672501, 0.047413],
                   [-0.011820, 0.042940, 0.968881]])

{{rojo_verde}} = [to_rgb("#d62728"), to_rgb("#2ca02c")]
print([to_hex(c) for c in {{aplicar}}({{rojo_verde}}, {{deutan}})])  # {{c_rv}}

## ---- py-mapa ----
x, y = np.meshgrid(np.arange(1, 25), np.arange(1, 13))
z = np.exp(-((x - 12.5) ** 2 / 90 + (y - 6.5) ** 2 / 25))

def {{pintar}}({{paleta}}):
    return LinearSegmentedColormap.from_list("", {{paleta}})(z)[..., :3]

{{arcoiris}} = {{pintar}}(["#00007f", "#0000ff", "#00ffff", "#ffff00", "#ff0000", "#7f0000"])
{{un_tono}} = {{pintar}}(["#eef5fd", "#7bb0ed", "#12519b"])

{{paneles}} = [({{arcoiris}}, "{{t_arco}}"), ({{un_tono}}, "{{t_tono}}"),
           ({{aplicar}}({{arcoiris}}, {{a_gris}}), "{{t_arco_g}}"),
           ({{aplicar}}({{un_tono}}, {{a_gris}}), "{{t_tono_g}}")]
fig, axs = plt.subplots(2, 2, figsize=(7, 4.3))
for ax, ({{imagen}}, {{titulo}}) in zip(axs.flat, {{paneles}}):
    ax.imshow({{imagen}})
    ax.set_title({{titulo}}, loc="left", fontsize=10)
    ax.axis("off")
fig.tight_layout()

## ---- py-guardar3 ----
fig.savefig("img/{{f}}-mapa-py.png", dpi=200, bbox_inches="tight")

## ---- py-daltonismo ----
{{meses}} = np.arange(1, 13)
{{azul_naranja}} = [to_rgb("#257de0"), to_rgb("#f47230")]

{{paneles}} = [({{rojo_verde}}, "{{t_rv}}"), ({{azul_naranja}}, "{{t_an}}"),
           ({{aplicar}}({{rojo_verde}}, {{deutan}}), "{{t_rv_d}}"),
           ({{aplicar}}({{azul_naranja}}, {{deutan}}), "{{t_an_d}}")]
fig, axs = plt.subplots(2, 2, figsize=(7, 4.3))
for ax, ({{colores}}, {{titulo}}) in zip(axs.flat, {{paneles}}):
    ax.plot({{meses}}, 3 + 0.25 * {{meses}}, color={{colores}}[0], linewidth=3)
    ax.plot({{meses}}, 6 - 0.2 * {{meses}}, color={{colores}}[1], linewidth=3)
    ax.set_title({{titulo}}, loc="left", fontsize=10)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()

## ---- py-guardar4 ----
fig.savefig("img/{{f}}-daltonismo-py.png", dpi=200, bbox_inches="tight")

## ---- py-final ----
fig, (({{angulo}}, {{area}}), (color, {{largo}})) = plt.subplots(2, 2, figsize=(7, 5.4))
{{bancos}} = {{bancos}}.sort_values("{{banco}}")  # {{c_alfa}}
{{nombres}}, {{valores}} = list("12345"), {{bancos}}["{{cuota}}"].to_numpy()

{{angulo}}.pie({{valores}}, labels={{nombres}}, labeldistance=0.6, startangle=90,
           counterclock=False, colors=["#257de0"],
           wedgeprops={"edgecolor": "white", "linewidth": 2}, textprops={"color": "white"})
{{area}}.scatter(range(5), [0] * 5, s=38 * {{valores}}, color="#257de0")  # {{c_area}}
{{area}}.set_xlim(-0.7, 4.7)

{{azules}} = LinearSegmentedColormap.from_list("", ["#a8cbf4", "#12519b"])
color.bar(range(5), 1, color={{azules}}(({{valores}} - 15) / 10), width=0.92)
color.set_ylim(-0.6, 1.6)

{{largo}}.bar(range(5), {{valores}}, color="#257de0", width=0.7)
for i, {{n_i}} in enumerate({{nombres}}):
    {{area}}.text(i, 0, {{n_i}}, color="white", ha="center", va="center")
    color.text(i, -0.12, {{n_i}}, ha="center", va="top")
    {{largo}}.text(i, -1, {{n_i}}, ha="center", va="top")
{{largo}}.set_ylim(-3, 26)

for ax, {{titulo}} in zip((color, {{largo}}, {{area}}, {{angulo}}),
                      ("{{t_color}}", "{{t_largo}}", "{{t_area}}", "{{t_ang}}")):
    ax.set_title({{titulo}}, fontsize=11)
    ax.axis("off")
fig.suptitle("{{t_final}}", x=0.05, y=1.02, ha="left", fontweight="bold")
fig.text(0.05, 0.955, "{{s_final}}", color="#666666", fontsize=9.5)
fig.text(0.05, 0.03, "{{n_final}}", color="#666666", fontsize=8)

## ---- py-guardar5 ----
fig.savefig("img/{{f}}-final-py.png", dpi=200, bbox_inches="tight")
