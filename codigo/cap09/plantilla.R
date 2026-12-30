## ---- r-datos ----
library(plotly)

{{estrechos}} <- read.csv("{{csv}}")
{{estrechos}}${{cambio}} <- 100 * ({{estrechos}}${{u}} / {{estrechos}}$q2023 - 1)
{{estrechos}}${{parte}} <- 100 * {{estrechos}}${{u}} / 79.8
print({{estrechos}}[c("{{estrecho}}", "q2023", "{{u}}", "{{cambio}}", "{{parte}}")], digits = 2, row.names = FALSE)

## ---- r-primero ----
{{primero}} <- plot_ly({{estrechos}}, type = "scattergeo", mode = "markers",
                   lon = ~lon, lat = ~lat, size = ~{{u}})

## ---- r-mapa ----
{{numero}} <- function(x, {{fmt}}) sub("[.]", "{{coma}}", sprintf({{fmt}}, x))
{{estrechos}}${{rotulo}} <- with({{estrechos}}, paste0(
  "<b>", {{estrecho}}, "</b><br>", {{numero}}({{u}}, "%.1f"), " {{h1}}<br>",
  {{numero}}({{parte}}, "%.0f"), "{{h2}}<br>", {{numero}}({{cambio}}, "%+.0f"), "{{h3}}"))
{{estrechos}}${{color}} <- ifelse({{estrechos}}${{cambio}} < 0, "#f47230", "#257de0")
{{posicion}} <- c("bottom center", "middle right", "top center", "middle left",
              "top center", "bottom left", "top right", "bottom center")

{{mapa}} <- plot_ly({{estrechos}}, type = "scattergeo", mode = "markers+text",
                lon = ~lon, lat = ~lat, text = ~{{estrecho}}, textposition = {{posicion}},
                hovertext = ~{{rotulo}}, hoverinfo = "text",
                marker = list(size = ~{{u}}, sizemode = "area", sizeref = 0.022, opacity = 0.8,
                              color = ~{{color}}, line = list(color = "white", width = 1))) |>
  layout(title = list(text = "<b>{{t_mapa}}</b>", x = 0.02, xanchor = "left"),
         geo = list(projection = list(type = "natural earth"),
                    lonaxis = list(range = c(-95, 125)), lataxis = list(range = c(-48, 68)),
                    showland = TRUE, landcolor = "#e9ecef", showcountries = FALSE,
                    showcoastlines = FALSE, showframe = FALSE),
         dragmode = FALSE, margin = list(l = 0, r = 0, b = 0, t = 70))

## ---- r-precio ----
{{brent}} <- read.csv("{{csv2}}")
{{brent}}${{fecha}} <- as.Date({{brent}}${{fecha}})
{{precio}} <- plot_ly({{brent}}, x = ~{{fecha}}, y = ~{{precio}}, type = "scatter", mode = "lines",
                  line = list(color = "#257de0", width = 2),
                  hovertemplate = "%{x|{{fmt_fecha}}}<br><b>%{y:.1f}</b> {{h4}}<extra></extra>") |>
  layout(title = list(text = "<b>{{t_precio}}</b>", x = 0.02, xanchor = "left"), separators = "{{sep}}",
         hovermode = "x", yaxis = list(title = "", rangemode = "tozero", fixedrange = TRUE),
         xaxis = list(title = "", fixedrange = TRUE, tickformat = "{{fmt_eje}}", nticks = 5, rangeselector = list(buttons = list(
           list(count = 3, step = "month", stepmode = "backward", label = "{{b3}}"),
           list(count = 1, step = "year", stepmode = "backward", label = "{{b12}}"),
           list(step = "all", label = "{{btodo}}")))))

## ---- r-publicar ----
htmlwidgets::saveWidget({{mapa}}, "{{arch_r}}", selfcontained = TRUE)
paste(round(file.size("{{arch_r}}") / 1e6, 1), "MB")

## ---- r-fija ----
library(ggplot2)
{{estrechos}}${{estrecho}} <- reorder({{estrechos}}${{estrecho}}, {{estrechos}}${{u}})
p <- ggplot({{estrechos}}, aes(y = {{estrecho}})) +
  geom_segment(aes(x = q2023, xend = {{u}}, yend = {{estrecho}}, colour = {{color}}), linewidth = 1.6) +
  geom_point(aes(x = q2023), colour = "#9aa3ad", size = 3) +
  geom_point(aes(x = {{u}}, colour = {{color}}), size = 3.6) +
  geom_text(aes(x = pmax(q2023, {{u}}) + 0.6, label = paste0({{numero}}({{cambio}}, "%+.0f"), "%")),
            hjust = 0, size = 3.5) +
  scale_colour_identity() +
  scale_x_continuous(limits = c(0, 27)) +
  labs(title = "{{t_fija}}", subtitle = "{{s_fija}}", caption = "{{n_eia}}") +
  theme_minimal(base_size = 11) +
  theme(panel.grid.minor = element_blank(), panel.grid.major.y = element_blank(),
        axis.title = element_blank(), plot.title.position = "plot", plot.caption.position = "plot",
        plot.title = element_text(face = "bold"), axis.text.y = element_text(colour = "#191919"),
        plot.subtitle = element_text(colour = "#666666", size = 9.5),
        plot.caption = element_text(colour = "#666666", hjust = 0))
p

## ---- r-guardar1 ----
ggsave("img/{{f}}-fija-r.png", p, width = 7, height = 4, dpi = 200, bg = "white")
