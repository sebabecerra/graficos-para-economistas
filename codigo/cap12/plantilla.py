## ---- py-datos ----
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

{{mensual}} = pd.read_csv("{{csv}}")
print({{mensual}}.head(3).to_string(index=False))
print(len({{mensual}}))

## ---- py-retornos ----
{{dic}} = {{mensual}}[{{mensual}}["{{mes}}"].str[5:7] == "12"]
{{ret_d}} = pd.DataFrame({
    "{{anio}}": {{dic}}["{{mes}}"].str[:4].astype(int),
    "{{ret}}": (100 * ({{dic}}["{{nivel}}"] / {{dic}}["{{nivel}}"].shift() - 1)).round(1),
}).dropna().reset_index(drop=True)
print({{ret_d}}.tail(3).to_string(index=False))

## ---- py-resumen ----
{{ret}} = {{ret_d}}["{{ret}}"]
{{prom}} = {{ret}}.mean()
{{cerca}} = (({{ret}} - {{prom}}).abs() <= 2).sum()
print(len({{ret}}), round({{prom}}, 1), {{cerca}}, round(100 * ({{ret}} > 0).mean()))
print({{ret}}.min(), {{ret}}.max())

## ---- py-primero ----
fig, ax = plt.subplots(figsize=(7, 3))
ax.hist({{ret}}, bins=30)
ax.set_title("{{t_primero}}", loc="left")
ax.set_ylabel("{{eje_y}}")

## ---- py-guardar0 ----
fig.savefig("{{out}}/{{f}}-primero-py.png", dpi=200, bbox_inches="tight")

## ---- py-columnas ----
def {{columnar}}(r, {{ancho}}=10):
    return np.floor(np.asarray(r) / {{ancho}}).astype(int) * {{ancho}}

print({{columnar}}([14.7, 3, -3, -44]))

{{ret_d}}["{{columna}}"] = {{columnar}}({{ret}}).clip(-50, 50)
print({{ret_d}}["{{columna}}"].value_counts().sort_index().to_frame().T.to_string(index=False))

## ---- py-anchos ----
fig, {{pn}} = plt.subplots(1, 3, figsize=(7, 2.9))
for ax, a, t in zip({{pn}}, [5, 10, 20], ["{{a5}}", "{{a10}}", "{{a20}}"]):
    x, n = np.unique({{columnar}}({{ret}}, a), return_counts=True)
    ax.bar(x, n, a * 0.9, align="edge", color="#257de0")
    ax.set_title(t, loc="left", fontsize=8.5)
    ax.set_yticks([])
    ax.set_xticks([-40, 0, 40], ["-40%", "0%", "40%"])
    ax.spines[["top", "right", "left"]].set_visible(False)
fig.tight_layout()
fig.suptitle("{{t_anchos}}", x=0.02, y=1.05, ha="left", fontweight="bold")
fig.text(0.02, -0.03, "{{n_sim}}", color="#666666", fontsize=8)

## ---- py-guardar1 ----
fig.savefig("{{out}}/{{f}}-anchos-py.png", dpi=200, bbox_inches="tight")

## ---- py-filas ----
{{ficha}} = {{ret_d}}.sort_values(["{{columna}}", "{{ret}}", "{{anio}}"])  # {{c_orden}}
{{ficha}}["{{fila}}"] = {{ficha}}.groupby("{{columna}}").cumcount()  # {{c_cero}}
print({{ficha}}[{{ficha}}["{{columna}}"] == 40].to_string(index=False))

## ---- py-coordenadas ----
{{an}}, {{al}}, {{hueco}} = 84, 38, 4  # {{c_med}}
{{ficha}}["x"] = ({{ficha}}["{{columna}}"] + 50) // 10 * ({{an}} + {{hueco}})
{{ficha}}["y"] = {{ficha}}["{{fila}}"] * ({{al}} + {{hueco}})
print({{ficha}}[{{ficha}}["{{anio}}"] == 2025].to_string(index=False))

## ---- py-esquinas ----
def {{esquinas}}(x, y, r=7):
    """x, y: {{doc}}."""
    t = np.linspace(0, np.pi / 2, 8)
    cx = [x + {{an}} - r, x + r, x + r, x + {{an}} - r]
    cy = [y + {{al}} - r, y + {{al}} - r, y + r, y + r]
    px = [cx[k] + r * np.cos(t + k * np.pi / 2) for k in range(4)]
    py = [cy[k] + r * np.sin(t + k * np.pi / 2) for k in range(4)]
    return np.concatenate(px), np.concatenate(py)

px, py = {{esquinas}}(0, 0)
fig, ax = plt.subplots(figsize=(7, 3.6))
ax.fill(px, py, color="#8fd07a")
ax.plot(px, py, "o", color="black", markersize=4)
ax.set_aspect("equal")
ax.set_title("{{t_ficha}}", loc="left", fontweight="bold")
ax.spines[["top", "right"]].set_visible(False)

## ---- py-guardar2 ----
fig.savefig("{{out}}/{{f}}-ficha-py.png", dpi=200, bbox_inches="tight")

## ---- py-cuerpo ----
{{cuerpo}} = [{{esquinas}}(x, y) for x, y in zip({{ficha}}["x"], {{ficha}}["y"])]  # {{c_cuerpo}}
print(len({{cuerpo}}), len({{cuerpo}}[0][0]))

## ---- py-colores ----
{{colores}} = {-50: "#a51d2d", -40: "#a51d2d", -30: "#cf3a2f", -20: "#ff5a36", -10: "#f39c4a", 0: "#cfcb5d",
           10: "#8fd07a", 20: "#54d49a", 30: "#40c8c8", 40: "#2b8fd8", 50: "#2563b8"}

def {{tinta}}({{color}}):
    """{{doc2}}."""
    rgb = [int({{color}}[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    lin = [c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055)**2.4 for c in rgb]
    {{luz}} = 0.2126 * lin[0] + 0.7152 * lin[1] + 0.0722 * lin[2]
    return "#ffffff" if {{luz}} < 0.18 else "#111111"

print({k: {{tinta}}(c) for k, c in {{colores}}.items()})

## ---- py-pintar ----
{{ultimo}} = {{ficha}}["{{anio}}"] == {{ficha}}["{{anio}}"].max()  # {{c_ult}}
{{ficha}}["{{color}}"] = {{ficha}}["{{columna}}"].map({{colores}}).mask({{ultimo}}, "#111111")
{{ficha}}["{{borde}}"] = {{ficha}}["{{color}}"].mask({{ultimo}}, "#f5f0d6")
{{ficha}}["{{letra}}"] = {{ficha}}["{{color}}"].map({{tinta}}).mask({{ultimo}}, "#f5f0d6")
print({{ficha}}[["{{anio}}", "{{ret}}", "{{color}}", "{{letra}}"]].tail(3).to_string(index=False))

## ---- py-pasos ----
fig, {{pn}} = plt.subplots(1, 4, figsize=(9, 3.55), facecolor="black")
for {{paso}}, (ax, t) in enumerate(zip({{pn}}, ["{{p1}}", "{{p2}}", "{{p3}}", "{{p4}}"]), 1):
    for (px, py), f in zip({{cuerpo}}, {{ficha}}.itertuples()):
        cx, cy = f.x + {{an}} / 2, f.y + {{al}} / 2
        if {{paso}} == 1:
            ax.plot(cx, cy, ".", color="#efe5bf", markersize=2)
        elif {{paso}} < 4:
            ax.fill(px, py, color="#777777" if {{paso}} == 2 else {{colores}}[f.{{columna}}], linewidth=0)
        else:
            ax.fill(px, py, facecolor=f.{{color}}, edgecolor=f.{{borde}}, linewidth=0.5)
            ax.text(cx, cy, f.{{anio}}, color=f.{{letra}}, fontsize=2.8, ha="center", va="center")
    ax.set(aspect="equal", xlim=(-10, 974), ylim=(-10, 1440))
    ax.axis("off")
    ax.set_title(t, loc="left", color="#efe5bf", fontsize=7.5)
fig.subplots_adjust(left=0.01, right=0.99, top=0.91, bottom=0.02, wspace=0.04)

## ---- py-guardar3 ----
fig.savefig("{{out}}/{{f}}-pasos-py.png", dpi=250, facecolor="black")

## ---- py-final ----
fig, ax = plt.subplots(figsize=(7, 11.1), facecolor="black")
for (px, py), f in zip({{cuerpo}}, {{ficha}}.itertuples()):
    ax.fill(px, py, facecolor=f.{{color}}, edgecolor=f.{{borde}}, linewidth=1)
    ax.text(f.x + {{an}} / 2, f.y + {{al}} / 2, f.{{anio}}, color=f.{{letra}}, fontsize=7.4, fontweight="bold",
            ha="center", va="center_baseline")
for k in {{colores}}:
    ax.text((k + 50) / 10 * ({{an}} + {{hueco}}) + {{an}} / 2, -18, f"{k}%", color="#efe5bf", fontsize=9, ha="center", va="top")
ax.set(aspect="equal", xlim=(-6, 970), ylim=(-50, 1432))
ax.axis("off")
fig.subplots_adjust(left=0.02, right=0.98, top=0.9, bottom=0.045)
fig.text(0.03, 0.963, "{{t_final}}", color="#ff5b32", fontsize=19, fontweight="bold")
fig.text(0.03, 0.922, "{{s_final}}", color="#efe5bf", fontsize=9.5, linespacing=1.4)
fig.text(0.03, 0.012, "{{n_final}}", color="#b8b8b8", fontsize=7.5, linespacing=1.4)

## ---- py-guardar4 ----
fig.savefig("{{out}}/{{f}}-final-py.png", dpi=200, facecolor="black")
