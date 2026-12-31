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

## ---- py-svensson ----
def {{cargas4}}({{plazo}}, lam2=0.2):  # {{c_cuarta}}
    z = lam2 * np.asarray({{plazo}})
    return np.column_stack([{{cargas}}({{plazo}}), (1 - np.exp(-z)) / z - np.exp(-z)])

{{X4}} = {{cargas4}}({{plazos}})
{{betas4}} = np.linalg.lstsq({{X4}}, {{Y}}.T, rcond=None)[0].T
print({{betas4}}[[169, 208, 239]].round(2))
print(np.abs({{Y}} - {{betas4}} @ {{X4}}.T).mean().round(3))

## ---- py-prueba ----
def {{escondido}}(D):  # {{c_escondido}}
    e = []
    for j in range(1, 8):
        k = np.arange(9) != j
        b = np.linalg.lstsq(D[k], {{Y}}[:, k].T, rcond=None)[0]
        e.append(np.abs({{Y}}[:, j] - D[j] @ b))
    return np.mean(e)

{{e_spline}} = np.mean([np.abs({{Y}}[:, j] - CubicSpline(np.delete({{plazos}}, j), np.delete({{Y}}, j, 1), axis=1, bc_type="natural")({{plazos}}[j]))
                    for j in range(1, 8)])
{{prueba}} = pd.DataFrame({"{{visto}}": [0, np.abs({{Y}} - {{betas4}} @ {{X4}}.T).mean(), np.abs({{error}}).mean()],
                       "{{oculto}}": [{{e_spline}}, {{escondido}}({{X4}}), {{escondido}}({{X}})]}, index=["Spline", "Svensson", "Nelson-Siegel"])
print({{prueba}}.round(3).to_string())

fig, ax = plt.subplots(figsize=(7, 3.3))
for ({{modelo}}, v), c, dy in zip({{prueba}}.iterrows(), ("#f47230", "#7a4fc4", "#257de0"), (0, 0.004, -0.004)):
    ax.plot([0, 1], v, "o-", color=c, linewidth=2, markersize=7)
    ax.text(1.04, v.iloc[1] + dy, f"{{{modelo}}} {v.iloc[1]:.3f}"{{coma}}, color=c, va="center", fontsize=9.5)
ax.set(xlim=(-0.25, 1.6), ylim=(-0.008, 0.12), xticks=[0, 1], yticks=[0, 0.05, 0.1])
ax.set_xticklabels(["{{x_visto}}", "{{x_oculto}}"], fontsize=9.5)
ax.spines[["top", "right", "bottom"]].set_visible(False)
ax.tick_params(length=0)
ax.set_title("{{t_prueba}}\n", loc="left", fontweight="bold", fontsize=11.5)
ax.text(0, 1.03, "{{s_prueba}}", transform=ax.transAxes, color="#666666", fontsize=9)
ax.text(0, -0.24, "{{n_sim}}", transform=ax.transAxes, color="#666666", fontsize=8)

## ---- py-guardar5 ----
fig.savefig("{{out}}/{{f}}-prueba-py.png", dpi=200, bbox_inches="tight")

## ---- py-memoria ----
{{antes}}, {{despues}} = {{betas}}[:-1], {{betas}}[1:]
phi = ((({{antes}} - {{antes}}.mean(0)) * ({{despues}} - {{despues}}.mean(0))).sum(0) / (({{antes}} - {{antes}}.mean(0)) ** 2).sum(0))
{{const}} = {{despues}}.mean(0) - phi * {{antes}}.mean(0)
Q = np.diag((({{despues}} - {{const}} - phi * {{antes}}) ** 2).mean(0))  # {{c_Q}}
R = np.diag({{error}}.var(axis=0, ddof=1))  # {{c_R}}
print(phi.round(3), np.sqrt(np.diag(Q)).round(2), np.sqrt(np.diag(R)).round(2))

## ---- py-kalman ----
def kalman({{Y}}, H, {{const}}, phi, Q, R):
    F, n = np.diag(phi), len({{Y}})
    b, P = {{betas}}[0], np.diag({{betas}}.var(axis=0, ddof=1))
    bp, Pp, bf, Pf = np.zeros((n, 3)), np.zeros((n, 3, 3)), np.zeros((n, 3)), np.zeros((n, 3, 3))
    for t in range(n):
        bp[t], Pp[t] = {{const}} + F @ b, F @ P @ F + Q                    # 1. {{k1}}
        {{sorpresa}} = {{Y}}[t] - H @ bp[t]                                 # 2. {{k2}}
        K = Pp[t] @ H.T @ np.linalg.inv(H @ Pp[t] @ H.T + R)         # 3. {{k3}}
        b, P = bp[t] + K @ {{sorpresa}}, (np.eye(3) - K @ H) @ Pp[t]      # 4. {{k4}}
        bf[t], Pf[t] = b, P
    {{suave}} = bf.copy()
    for t in range(n - 2, -1, -1):                                   # 5. {{k5}}
        {{suave}}[t] += Pf[t] @ F @ np.linalg.inv(Pp[t + 1]) @ ({{suave}}[t + 1] - bp[t + 1])
    return {{suave}}, P

{{estado}}, {{duda}} = kalman({{Y}}, {{X}}, {{const}}, phi, Q, R)
print({{estado}}[[169, 208, 239]].round(2))
print(np.abs(np.diff({{betas}}, axis=0)).mean(0).round(2), np.abs(np.diff({{estado}}, axis=0)).mean(0).round(2))

## ---- py-factores ----
fig, {{ejes}} = plt.subplots(3, 1, figsize=(7, 5.4), sharex=True)
for ax, j, {{titulo}} in zip({{ejes}}, range(3), ("{{p1}}", "{{p2}}", "{{p3}}")):
    ax.scatter({{tasas}}.index, {{betas}}[:, j], color="#9aa7b5", s=7)
    ax.plot({{tasas}}.index, {{estado}}[:, j], color="#d9730d", linewidth=1.7)
    ax.set_title({{titulo}}, loc="left", fontsize=9.5)
    ax.spines[["top", "right"]].set_visible(False)
{{ejes}}[2].set_xlabel("{{mes}}")
fig.tight_layout()
fig.suptitle("{{t_fact}}", x=0.02, y=1.05, ha="left", fontweight="bold", fontsize=11.5)
fig.text(0.02, 0.995, "{{s_fact}}", color="#666666", fontsize=9)
fig.text(0.02, -0.02, "{{n_sim}}", color="#666666", fontsize=8)

## ---- py-guardar6 ----
fig.savefig("{{out}}/{{f}}-factores-py.png", dpi=200, bbox_inches="tight")

## ---- py-proyeccion ----
H = {{cargas}}(m)
b, P = {{estado}}[239], {{duda}}
{{futuro}}, {{ancho}} = np.zeros((13, 3)), np.zeros((13, 120))
{{futuro}}[0] = b
for h in range(1, 13):
    b, P = {{const}} + phi * b, np.diag(phi) @ P @ np.diag(phi) + Q
    {{futuro}}[h] = b
    {{ancho}}[h] = 1.645 * np.sqrt(((H @ P) * H).sum(1))  # {{c_banda}}
{{centro}} = {{futuro}} @ H.T
for p in (1, 120):
    print(p, {{centro}}[0, p - 1].round(2), {{centro}}[12, p - 1].round(2), ({{centro}} - {{ancho}})[12, p - 1].round(2), ({{centro}} + {{ancho}})[12, p - 1].round(2))

## ---- py-abanico ----
fig, {{ejes}} = plt.subplots(1, 2, figsize=(7, 3.3), sharey=True)
for ax, p, i, {{titulo}} in zip({{ejes}}, (1, 120), (0, 8), ("{{a1}}", "{{a2}}")):
    x = np.arange(240, 253)
    ax.plot(range(169, 241), {{Y}}[168:, i], color="#191919", linewidth=1.4)
    ax.fill_between(x, ({{centro}} - {{ancho}})[:, p - 1], ({{centro}} + {{ancho}})[:, p - 1], color="#f47230", alpha=0.25, linewidth=0)
    ax.plot(x, {{centro}}[:, p - 1], "--", color="#c4500f", linewidth=1.8)
    ax.set_title({{titulo}}, loc="left", fontsize=9.5)
    ax.set(xticks=[180, 204, 228, 252], ylim=(0, 10), xlabel="{{mes}}")
    ax.spines[["top", "right"]].set_visible(False)
fig.tight_layout()
fig.suptitle("{{t_aba}}", x=0.02, y=1.08, ha="left", fontweight="bold", fontsize=11.5)
fig.text(0.02, 0.985, "{{s_aba}}", color="#666666", fontsize=9)
fig.text(0.02, -0.04, "{{n_sim}}", color="#666666", fontsize=8)

## ---- py-guardar8 ----
fig.savefig("{{out}}/{{f}}-abanico-py.png", dpi=200, bbox_inches="tight")

## ---- py-terminal ----
fig, {{ejes}} = plt.subplots(2, 2, figsize=(7.6, 6.6), facecolor="#07090d")
(a, b), (c, d) = {{ejes}}
for k, {{color}}, {{texto}} in ((240, "#ffb000", "{{l240}}"), (228, "#ff6b6b", "{{l228}}")):
    a.plot(m, H @ {{estado}}[k - 1], color={{color}}, linewidth=2, label={{texto}})
    a.plot({{plazos}}, {{Y}}[k - 1], "o:", color={{color}}, markersize=3.5, linewidth=0.9)
    b.plot(m, {{adelante}}({{estado}}[k - 1], m), color={{color}}, linewidth=2, label={{texto}})
c.plot(m, H @ {{estado}}[239], color="#35c2ff", linewidth=2, label="{{l_hoy}}")
d.plot(m, {{adelante}}({{estado}}[239], m), color="#35c2ff", linewidth=2, label="{{l_hoy}}")
c.scatter({{plazos}}, {{Y}}[239], color="#ffd166", s=14, zorder=3)
for h, {{color}} in zip((1, 3, 6, 12), ("#ffb000", "#ff6b6b", "#c792ea", "#7ae582")):
    c.plot(m, H @ {{futuro}}[h], "--", color={{color}}, linewidth=1.6, label=f"+{h}M")
    d.plot(m, {{adelante}}({{futuro}}[h], m), "--", color={{color}}, linewidth=1.6, label=f"+{h}M")
for ax, {{titulo}} in zip({{ejes}}.flat, ("{{g1}}", "{{g2}}", "{{g3}}", "{{g4}}")):
    ax.set_facecolor("#0d1520")
    ax.set_title({{titulo}}, loc="left", color="#f2f2f2", fontsize=9.5, fontweight="bold", pad=8)
    ax.grid(color="#1d3340", linewidth=0.7)
    ax.set(xlim=(-3, 124), ylim=(4, 6.4), xticks=[1, 24, 60, 120], xlabel="{{eje_plazo}}" if ax in (a, c) else "{{eje_plazo_f}}")
    ax.tick_params(colors="#c8d0d8", length=0, labelsize=8)
    ax.xaxis.label.set(color="#c8d0d8", fontsize=8)
    ax.spines[:].set_visible(False)
    ax.legend(frameon=False, fontsize=7.3, labelcolor="#f2f2f2", loc="upper left" if ax in (a, b) else "lower right",
              ncol=1 if ax in (a, b) else 2, handlelength=1.6)
fig.subplots_adjust(left=0.05, right=0.985, top=0.86, bottom=0.11, hspace=0.42, wspace=0.13)
fig.text(0.015, 0.955, "{{t_term}}", color="#ffb000", fontsize=12.5, fontweight="bold")
fig.text(0.015, 0.92, "{{s_term}}", color="#b8b8b8", fontsize=8.6)
fig.text(0.015, 0.02, "{{n_term}}", color="#b8b8b8", fontsize=7.6)

## ---- py-guardar7 ----
fig.savefig("{{out}}/{{f}}-terminal-py.png", dpi=200, facecolor=fig.get_facecolor())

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
    {{archivo}}.write(f"var CURVA={{L}}'y':{{{Y}}.tolist()},'b':{{{betas}}.round(3).tolist()},'k':{{{estado}}.round(3).tolist()},'s':{{{betas4}}.round(3).tolist()},'c':{{{const}}.round(5).tolist()},'f':{phi.round(5).tolist()}{{R}};")
