## ---- py-datos ----
import pandas as pd
import matplotlib.pyplot as plt

{{ventas}} = pd.read_csv("{{csv}}", parse_dates=["{{fecha}}"], index_col="{{fecha}}")
print({{ventas}}.tail(3))

## ---- py-primero ----
{{reciente}} = {{ventas}}.loc["2021":]
fig, ax = plt.subplots(figsize=(6, 3.2))
ax.plot({{reciente}}["original"])

## ---- py-guardar1 ----
fig.savefig("img/{{f}}-primero-py.png", dpi=200, bbox_inches="tight")

## ---- py-variaciones ----
{{ventas}}["{{mensual}}"] = 100 * {{ventas}}["original"].pct_change(1)
{{ventas}}["{{anual}}"] = 100 * {{ventas}}["original"].pct_change(12)
{{ventas}}["{{mensual_sa}}"] = 100 * {{ventas}}["{{desest}}"].pct_change(1)
print({{ventas}}[["{{mensual}}", "{{anual}}", "{{mensual_sa}}"]].tail(4).round(1))

## ---- py-estacional ----
def {{limpiar}}(ax, {{titulo}}, {{sub}}, {{nota}}, y0=-0.13):
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(length=0)
    ax.grid(axis="y", color="#e6e6e6")
    ax.set_axisbelow(True)
    ax.set_title({{titulo}} + "\n", loc="left", fontweight="bold", fontsize=12)
    ax.text(0, 1.03, {{sub}}, transform=ax.transAxes, color="#666666", fontsize=9.5)
    ax.text(0, y0, {{nota}}, transform=ax.transAxes, color="#666666", fontsize=8, va="top")

{{indice}} = (100 * {{ventas}}["original"] / {{ventas}}["{{tend}}"]).loc["2015":]
{{perfil}} = {{indice}}.groupby([{{indice}}.index.month, {{indice}}.index.year]).first().unstack()
print({{perfil}}.mean(axis=1).round().astype(int).to_list())

fig, ax = plt.subplots(figsize=(7, 3.8))
ax.axhline(100, color="#666666", linewidth=1)
ax.plot({{perfil}}.drop(columns=2026), color="#c3c8ce", linewidth=1.2)
ax.plot({{perfil}}[2026], color="#f47230", linewidth=2.8)
ax.text(10.1, 104.5, "2026", fontweight="bold", ha="center")
ax.text(11.75, 125.5, "{{a_dic}}", ha="right")
ax.set_xticks(range(1, 13), [{{ejem}}])
{{limpiar}}(ax, "{{t_est}}", "{{s_est}}", "{{n_prop}}")

## ---- py-guardar2 ----
fig.savefig("img/{{f}}-estacional-py.png", dpi=200, bbox_inches="tight")

## ---- py-base ----
{{bases}} = pd.DataFrame({
    "base_2018": {{ventas}}["original"],
    "base_2009": 100 * {{ventas}}["original"] / {{ventas}}.loc["2009", "original"].mean()})
{{bases}}[["{{anual}}_2018", "{{anual}}_2009"]] = 100 * {{bases}}.pct_change(12)
print({{bases}}.tail(2).round(2).to_string())

## ---- py-trimestre ----
{{por_trimestre}} = {{ventas}}["original"].groupby({{ventas}}.index.to_period("Q")).agg(["mean", "count"])
print({{por_trimestre}}.tail(3).round(2))

## ---- py-final ----
d = {{ventas}}.loc["2023":]
fig, axs = plt.subplots(2, 2, figsize=(7, 4.6))
{{paneles}} = [("original", "{{p1}}"), ("{{desest}}", "{{p2}}"),
           ("{{anual}}", "{{p3}}"), ("{{mensual_sa}}", "{{p4}}")]
for i, (ax, ({{columna}}, {{titulo}})) in enumerate(zip(axs.flat, {{paneles}})):
    if i < 2:
        ax.plot(d[{{columna}}], color="#257de0", linewidth=1.6)
        ax.scatter(d.index[-1], d[{{columna}}].iloc[-1], color="#f47230", s=25, zorder=3)
        ax.set_ylim(90, 128)
    else:
        ax.bar(d.index, d[{{columna}}], width=24, color=["#a8cbf4"] * (len(d) - 1) + ["#f47230"])
        ax.axhline(0, color="#666666", linewidth=1)
    ax.set_title({{titulo}}, loc="left", fontsize=10)
    ax.set_xticks([pd.Timestamp(a, 1, 1) for a in range(2023, 2027)], range(2023, 2027))
    ax.grid(axis="y", color="#e6e6e6")
    ax.set_axisbelow(True)
    ax.spines[["top", "right", "left"]].set_visible(False)
    ax.tick_params(length=0, labelsize=9)
fig.tight_layout(h_pad=1.5)
fig.suptitle("{{t_final}}", x=0.02, y=1.1, ha="left", fontweight="bold")
fig.text(0.02, 1.015, "{{s_final}}", color="#666666", fontsize=9.5)
fig.text(0.02, -0.01, "{{n_ine}}", color="#666666", fontsize=8, va="top")

## ---- py-guardar3 ----
fig.savefig("img/{{f}}-final-py.png", dpi=200, bbox_inches="tight")
