## ---- py-datos ----
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

{{fondos}} = pd.read_csv("{{csv}}").fillna("")
{{inv}} = pd.read_csv("{{csv2}}")
print({{fondos}}.head(3).to_string(index=False))
print({{inv}}.head(3).to_string(index=False))
print(len({{fondos}}), len({{inv}}), {{fondos}}["{{tipo}}"].value_counts().to_dict())

## ---- py-numeros ----
{{n_o}} = {{fondos}}.index.to_series().set_axis({{fondos}}["{{fondo}}"])
{{arcos}} = np.column_stack([{{n_o}}[{{inv}}["{{de}}"]], {{n_o}}[{{inv}}["{{hacia}}"]]])
{{grado}} = np.bincount({{arcos}}.ravel(), minlength=len({{fondos}})) + 1
{{recibe}} = np.bincount({{arcos}}[:, 1], minlength=len({{fondos}}))
{{adm}} = {{fondos}}["{{adm}}"].to_numpy()
{{misma}} = {{adm}}[{{arcos}}[:, 0]] == {{adm}}[{{arcos}}[:, 1]]
print(round(100 * {{misma}}.mean()))
print({{fondos}}.assign({{recibe}}={{recibe}}).nlargest(3, "{{recibe}}").to_string(index=False))

## ---- py-fuerzas ----
def {{fuerzas}}(p, {{pasos}}):
    p = p.copy()
    for s in range({{pasos}}):
        # {{c1}}
        d = p[:, None, :] - p[None, :, :]
        {{empuja}} = 0.02 * np.outer({{grado}}, {{grado}}) / ((d**2).sum(axis=2) + 0.001)
        f = (d * {{empuja}}[:, :, None]).sum(axis=1)
        # {{c2}}
        v = p[{{arcos}}[:, 1]] - p[{{arcos}}[:, 0]]
        {{largo}} = np.sqrt((v**2).sum(axis=1, keepdims=True)) + 1e-6
        {{tira}} = 1.5 * np.log1p({{largo}}) * v / {{largo}}
        np.add.at(f, {{arcos}}[:, 0], {{tira}})
        np.add.at(f, {{arcos}}[:, 1], -{{tira}})
        # {{c3}}
        f -= 0.05 * {{grado}}[:, None] * p
        # {{c4}}
        t = np.sqrt((f**2).sum(axis=1, keepdims=True))
        p += f / t * np.minimum(0.1 * t, 1.01 - s / {{pasos}})
    return p

## ---- py-inicio ----
n = len({{fondos}})
{{orden}} = np.empty(n, int)
{{orden}}[np.lexsort(({{fondos}}["{{fondo}}"], {{adm}}))] = np.arange(n)
{{angulo}} = 2 * np.pi * {{orden}} / n
{{inicio}} = 5 * np.column_stack([np.cos({{angulo}}), np.sin({{angulo}})])
{{posicion}} = {{fuerzas}}({{inicio}}, 300)

## ---- py-colores ----
{{mayores}} = [f"G{i:02d}" for i in range(1, 41)]
{{mayores}} = sorted({{mayores}}, key=lambda a: -({{adm}} == a).sum())[:8]
{{colores}} = dict(zip({{mayores}}, ["#257de0", "#f47230", "#2e9e5b", "#8e5bd0", "#d43d51", "#17a2b8", "#9c6b30", "#e377c2"]))
{{color}} = np.array([{{colores}}.get(a, "#aab2bc") for a in {{adm}}])
{{color}}[{{fondos}}["{{tipo}}"] == "{{privado}}"] = "#191919"
print({{mayores}})

## ---- py-pasos ----
fig, {{paneles}} = plt.subplots(1, 3, figsize=(7, 2.9))
for ax, p, t in zip({{paneles}}, [{{inicio}}, {{fuerzas}}({{inicio}}, 30), {{posicion}}], ["{{p0}}", "{{p1}}", "{{p2}}"]):
    ax.plot(*p[{{arcos}}].transpose(2, 1, 0), color="#9aa3ad", linewidth=0.15)
    ax.scatter(*p.T, s=2.5, color={{color}}, zorder=3)
    ax.set_title(t, fontsize=10, loc="left")
    ax.set_aspect("equal")
    ax.axis("off")
fig.tight_layout()
fig.suptitle("{{t_pasos}}", x=0.02, y=1.06, ha="left", fontweight="bold")
fig.text(0.02, -0.04, "{{n_sim}}", color="#666666", fontsize=8)

## ---- py-guardar0 ----
fig.savefig("{{out}}/{{f}}-pasos-py.png", dpi=200, bbox_inches="tight", facecolor="white")

## ---- py-final ----
fig, ax = plt.subplots(figsize=(7, 8))
for (a, b), c in zip({{arcos}}, {{color}}[{{arcos}}[:, 0]]):
    ax.annotate("", xy={{posicion}}[b], xytext={{posicion}}[a],
                arrowprops=dict(arrowstyle="-|>,head_width=0.09,head_length=0.18", color=c, alpha=0.45, linewidth=0.35,
                                shrinkA=0, shrinkB=2, connectionstyle="arc3,rad=0.12"))
for t, m, {{nombre}} in [("{{mutuo}}", "o", "{{l_mutuo}}"), ("{{inversion}}", "s", "{{l_inversion}}"), ("{{privado}}", "D", "{{l_privado}}")]:
    k = ({{fondos}}["{{tipo}}"] == t).to_numpy()
    ax.scatter(*{{posicion}}[k].T, s=9 + 9 * {{recibe}}[k], marker=m, color={{color}}[k], edgecolor="white", linewidth=0.4, zorder=3)
    ax.scatter([], [], s=30, marker=m, color="#191919" if m == "D" else "#7b8794", label={{nombre}})
for a in {{mayores}}:
    x, y = np.median({{posicion}}[{{adm}} == a], axis=0)
    ax.text(x, y, a, fontsize=10, fontweight="bold", ha="center", va="center", zorder=5,
            bbox=dict(facecolor="white", edgecolor={{colores}}[a], boxstyle="round,pad=0.25", linewidth=1.2, alpha=0.9))
ax.legend(loc="lower left", frameon=False, fontsize=8.5, handletextpad=0.2)
ax.set_aspect("equal")
ax.axis("off")
fig.subplots_adjust(left=0.01, right=0.99, top=0.91, bottom=0.04)
fig.text(0.02, 0.965, "{{t_final}}", fontsize=12.6, fontweight="bold")
fig.text(0.02, 0.94, "{{s_final}}", color="#666666", fontsize=8.1)
fig.text(0.02, 0.015, "{{n_final}}", color="#666666", fontsize=7.4)

## ---- py-guardar1 ----
fig.savefig("{{out}}/{{f}}-final-py.png", dpi=200, facecolor="white")

## ---- py-ola ----
{{cartera}} = np.zeros((n, n))
{{cartera}}[{{arcos}}[:, 0], {{arcos}}[:, 1]] = {{inv}}["{{pct}}"] / 100
{{foco}} = {{n_o}}["G01-17"]
{{paso}} = {{cartera}}[:, {{foco}}]
{{exposicion}} = {{paso}}.copy()
for _ in range(60):
    {{paso}} = {{cartera}} @ {{paso}}
    {{exposicion}} += {{paso}}
{{exposicion}}[{{foco}}] = 0
print([int(({{exposicion}} > u).sum()) for u in (0, 0.001, 0.01)])

## ---- py-impacto ----
fig, {{paneles}} = plt.subplots(1, 2, figsize=(7, 4))
for ax, k, t in zip({{paneles}}, [{{exposicion}} > 0, {{exposicion}} > 0.001], ["{{t_ola1}}", "{{t_ola2}}"]):
    ax.plot(*{{posicion}}[{{arcos}}].transpose(2, 1, 0), color="#c9cfd6", linewidth=0.15)
    ax.scatter(*{{posicion}}[~k].T, s=4, color="#cfd5db", zorder=2)
    ax.scatter(*{{posicion}}[k].T, s=12, color="#f47230", zorder=3)
    ax.scatter(*{{posicion}}[{{foco}}], s=60, color="#191919", marker="*", zorder=4)
    ax.set_title(t, fontsize=10, loc="left")
    ax.set_aspect("equal")
    ax.axis("off")
fig.tight_layout()
fig.suptitle("{{t_ola}}", x=0.02, y=1.05, ha="left", fontweight="bold")
fig.text(0.02, -0.03, "{{n_ola}}", color="#666666", fontsize=8)

## ---- py-guardar2 ----
fig.savefig("{{out}}/{{f}}-ola-py.png", dpi=200, bbox_inches="tight", facecolor="white")

## ---- py-guardar3 ----
import json
with open("{{out}}/{{f}}-red.js", "w", encoding="utf8") as o:
    o.write("window.RED=" + json.dumps(dict(
        n=[[a, b, "{{mutuo}} {{inversion}} {{privado}}".split().index(t), round(x, 1), round(-y, 1), int(r), c]
           for (a, b, t), (x, y), r, c in zip({{fondos}}.to_numpy(), {{posicion}}, {{recibe}}, {{color}})],
        e=[[int(a), int(b), float(p)] for (a, b), p in zip({{arcos}}, {{inv}}["{{pct}}"])]), separators=(",", ":")) + ";\n")
