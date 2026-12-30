## ---- py-datos ----
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

{{estrechos}} = pd.read_csv("{{csv}}")
{{estrechos}}["{{cambio}}"] = 100 * ({{estrechos}}["{{u}}"] / {{estrechos}}["q2023"] - 1)
{{estrechos}}["{{parte}}"] = 100 * {{estrechos}}["{{u}}"] / 79.8
print({{estrechos}}[["{{estrecho}}", "q2023", "{{u}}", "{{cambio}}", "{{parte}}"]].round(1).to_string(index=False))

## ---- py-primero ----
{{primero}} = px.scatter_geo({{estrechos}}, lat="lat", lon="lon", size="{{u}}")

## ---- py-mapa ----
def {{numero}}(x, {{fmt}}):
    return format(x, {{fmt}}){{pycoma}}

{{estrechos}}["{{rotulo}}"] = [
    f"<b>{r.{{estrecho}}}</b><br>{{{numero}}(r.{{u}}, '.1f')} {{h1}}<br>"
    f"{{{numero}}(r.{{parte}}, '.0f')}{{h2}}<br>{{{numero}}(r.{{cambio}}, '+.0f')}{{h3}}"
    for r in {{estrechos}}.itertuples()]
{{color}} = ["#f47230" if c < 0 else "#257de0" for c in {{estrechos}}["{{cambio}}"]]
{{posicion}} = ["bottom center", "middle right", "top center", "middle left",
            "top center", "bottom left", "top right", "bottom center"]

{{mapa}} = go.Figure(go.Scattergeo(
    lon={{estrechos}}["lon"], lat={{estrechos}}["lat"], mode="markers+text",
    text={{estrechos}}["{{estrecho}}"], textposition={{posicion}},
    hovertext={{estrechos}}["{{rotulo}}"], hoverinfo="text",
    marker=dict(size={{estrechos}}["{{u}}"], sizemode="area", sizeref=0.022, opacity=0.8,
                color={{color}}, line=dict(color="white", width=1))))
{{mapa}}.update_layout(
    title=dict(text="<b>{{t_mapa}}</b>", x=0.02, xanchor="left"),
    geo=dict(projection_type="natural earth", lonaxis_range=[-95, 125], lataxis_range=[-48, 68],
             showland=True, landcolor="#e9ecef", showcountries=False,
             showcoastlines=False, showframe=False),
    dragmode=False, margin=dict(l=0, r=0, b=0, t=70), template="none")

## ---- py-precio ----
{{brent}} = pd.read_csv("{{csv2}}")
{{precio}} = go.Figure(go.Scatter(
    x={{brent}}["{{fecha}}"], y={{brent}}["{{precio}}"], mode="lines", line=dict(color="#257de0", width=2),
    hovertemplate="%{x|{{fmt_fecha}}}<br><b>%{y:.1f}</b> {{h4}}<extra></extra>"))
{{precio}}.update_layout(
    title=dict(text="<b>{{t_precio}}</b>", x=0.02, xanchor="left"), separators="{{sep}}",
    hovermode="x", yaxis=dict(rangemode="tozero", fixedrange=True, gridcolor="#e6e6e6"),
    xaxis=dict(fixedrange=True, showgrid=False, tickformat="{{fmt_eje}}", nticks=5, rangeselector=dict(buttons=[
        dict(count=3, step="month", stepmode="backward", label="{{b3}}"),
        dict(count=1, step="year", stepmode="backward", label="{{b12}}"),
        dict(step="all", label="{{btodo}}")])),
    margin=dict(l=35, r=10, b=35, t=80), template="none")

## ---- py-publicar ----
import os
{{mapa}}.write_html("{{arch_r}}", include_plotlyjs=True)
print(round(os.path.getsize("{{arch_r}}") / 1e6, 1), "MB")
{{mapa}}.write_html("{{arch_r}}", include_plotlyjs="cdn")
print(round(os.path.getsize("{{arch_r}}") / 1e3), "KB")

## ---- py-guardar0 ----
{{primero}}.update_layout(template="none", margin=dict(l=0, r=0, b=0, t=0))
for n, g in [("primero", {{primero}}), ("mapa", {{mapa}}), ("precio", {{precio}})]:
    with open(f"img/{{f}}-{n}.js", "w", encoding="utf8") as o:
        o.write(f"(window.FIGURAS=window.FIGURAS||{{}})['{{f}}-{n}']={g.to_json()};\n")

## ---- py-fija ----
import matplotlib.pyplot as plt

d = {{estrechos}}.assign({{color}}={{color}}).sort_values("{{u}}")
fig, ax = plt.subplots(figsize=(7, 3.4))
ax.hlines(d["{{estrecho}}"], d["q2023"], d["{{u}}"], color=d["{{color}}"], linewidth=3)
ax.scatter(d["q2023"], d["{{estrecho}}"], color="#9aa3ad", s=45, zorder=3)
ax.scatter(d["{{u}}"], d["{{estrecho}}"], color=d["{{color}}"], s=60, zorder=3)
for i, r in enumerate(d.itertuples()):
    ax.text(max(r.q2023, r.{{u}}) + 0.6, i, {{numero}}(r.{{cambio}}, "+.0f") + "%", va="center", fontsize=9.5)
ax.set_xlim(0, 27)
ax.spines[:].set_visible(False)
ax.tick_params(length=0)
ax.grid(axis="x", color="#ebebeb")
ax.set_axisbelow(True)
fig.tight_layout()
fig.suptitle("{{t_fija}}", x=0.02, y=1.12, ha="left", fontweight="bold")
fig.text(0.02, 1.02, "{{s_fija}}", color="#666666", fontsize=8.8)
fig.text(0.02, -0.02, "{{n_eia}}", color="#666666", fontsize=8, va="top")

## ---- py-guardar1 ----
fig.savefig("img/{{f}}-fija-py.png", dpi=200, bbox_inches="tight")
