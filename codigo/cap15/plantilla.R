## ---- r-datos ----
library(ggplot2)

{{precios}} <- read.csv("{{csv}}")
{{precios}}${{fecha}} <- as.Date({{precios}}${{fecha}})
print(tail({{precios}}, 3), row.names = FALSE)

## ---- r-preparar ----
{{preparar}} <- function({{precios}}, {{serie}}) {
  d <- data.frame({{fecha}} = {{precios}}${{fecha}}, p = {{precios}}[[{{serie}}]])
  d <- d[!is.na(d$p), ]
  d${{anio}} <- as.integer(format(d${{fecha}}, "%Y"))
  {{cierre}} <- tapply(d$p, d${{anio}}, function(x) x[length(x)])
  d${{var}} <- 100 * (d$p / {{cierre}}[as.character(d${{anio}} - 1)] - 1)
  d <- d[!is.na(d${{var}}), ]
  d${{dia}} <- ave(d${{anio}}, d${{anio}}, FUN = seq_along)
  d
}
{{brent}} <- {{preparar}}({{precios}}, "brent")
{{actual}} <- subset({{brent}}, {{anio}} == 2026)
print({{actual}}[c(1, which.max({{actual}}${{var}}), nrow({{actual}})), ], digits = 4, row.names = FALSE)

## ---- r-espagueti ----
ggplot({{brent}}, aes({{dia}}, {{var}}, colour = factor({{anio}}))) +
  geom_line(linewidth = 0.4) +
  labs(title = "{{t_esp}}", x = NULL, y = NULL, colour = NULL) +
  theme_minimal(base_size = 11) +
  theme(legend.text = element_text(size = 6), legend.key.height = unit(3, "mm"), plot.title = element_text(face = "bold"))

## ---- r-guardar0 ----
ggsave("{{out}}/{{f}}-espagueti-r.png", width = 7, height = 3.6, dpi = 200, bg = "white")

## ---- r-lugar ----
for (k in c(20, 66, 150, 248)) {
  d <- {{brent}}[{{brent}}${{dia}} == k, ]
  d <- d[order(-d${{var}}), ]
  {{lugar}} <- which(d${{anio}} == 2026)
  o <- d[d${{anio}} < 2026, ][1, ]
  cat(k, {{lugar}}, round(d${{var}}[{{lugar}}], 1), "|", o${{anio}}, round(o${{var}}, 1), "\n")
}

## ---- r-dibujar ----
{{nombres}} <- strsplit("{{nombres_t}}", ",")[[1]]
{{inicio_mes}} <- as.vector(tapply({{actual}}${{dia}}, format({{actual}}${{fecha}}, "%m"), min))
{{por100}} <- function(x) paste0(x, "%")

{{dibujar}} <- function(d, {{color}} = "#ffb000", {{salto}} = 1) {
  {{actual}} <- d[d${{anio}} == 2026, ]
  k <- seq(1, 12, by = {{salto}})
  ggplot(d, aes({{dia}}, {{var}})) +
    geom_line(aes(group = {{anio}}), d[d${{anio}} < 2026, ], colour = "white", alpha = 0.22, linewidth = 0.3) +
    geom_hline(yintercept = 0, colour = "white", alpha = 0.6, linewidth = 0.3) +
    geom_line(data = {{actual}}, colour = {{color}}, linewidth = 1.05) +
    geom_point(data = {{actual}}[nrow({{actual}}), ], colour = {{color}}, size = 1.8) +
    scale_x_continuous(breaks = {{inicio_mes}}[k], labels = {{nombres}}[k]) +
    scale_y_continuous(labels = {{por100}}) +
    labs(x = NULL, y = NULL) +
    theme_minimal(base_size = 10) +
    theme(plot.background = element_rect(fill = "black", colour = NA), panel.grid.minor = element_blank(),
          panel.grid.major.x = element_blank(), panel.grid.major.y = element_line(colour = "#1c1c1c"),
          axis.text = element_text(colour = "#c8c8c8", size = 8), plot.margin = margin(10, 8, 8, 8),
          plot.title.position = "plot", plot.caption.position = "plot",
          plot.title = element_text(colour = {{color}}, face = "bold", size = 13),
          plot.subtitle = element_text(colour = "#b8b8b8", size = 8.6),
          plot.caption = element_text(colour = "#b8b8b8", size = 7.8, hjust = 0))
}

## ---- r-final ----
{{ultimo}} <- do.call(rbind, lapply(c(1999, 2009, 2008), function(a) tail({{brent}}[{{brent}}${{anio}} == a, ], 1)))
{{maximo}} <- {{actual}}[which.max({{actual}}${{var}}), ]
{{dibujar}}({{brent}}) +
  geom_text(aes({{dia}} + 3, label = {{anio}}), {{ultimo}}, colour = "#c8c8c8", hjust = 0, size = 3) +
  annotate("text", x = {{maximo}}${{dia}} - 4, y = {{maximo}}${{var}} + 5, label = "{{pico}}",
           colour = "#ffb000", fontface = "bold", hjust = 1, size = 3.5) +
  annotate("label", x = 250, y = tail({{actual}}${{var}}, 1) - 9, label = "{{hoy}}", fill = "black", label.size = 0,
           colour = "#ffb000", fontface = "bold", hjust = 0, size = 3.5) +
  coord_cartesian(xlim = c(0, 292), ylim = c(-92, 158), expand = FALSE, clip = "off") +
  labs(title = "{{t_final}}", subtitle = "{{s_final}}", caption = "{{n_final}}")

## ---- r-guardar1 ----
ggsave("{{out}}/{{f}}-final-r.png", width = 7, height = 5, dpi = 200, bg = "black")

## ---- r-paneles ----
library(patchwork)

{{panel}} <- function(s, t, {{color}}, {{limites}}) {
  d <- {{preparar}}({{precios}}, s)
  v <- tail(d${{var}}, 1)
  {{dibujar}}(d, {{color}}, 3) +
    coord_cartesian(ylim = {{limites}}) +
    labs(title = sprintf("%s: %+.0f%%", t, v)) +
    theme(plot.title = element_text(size = 10), plot.margin = margin(4, 6, 4, 4))
}
({{panel}}("brent", "{{p_brent}}", "#ffb000", c(-100, 155)) + {{panel}}("wti", "{{p_wti}}", "#ff7a3d", c(-100, 155))) /
  ({{panel}}("real", "{{p_real}}", "#3ddc84", c(-40, 85)) + {{panel}}("yen", "{{p_yen}}", "#4cc3ff", c(-40, 85))) +
  plot_annotation(title = "{{t_panel}}", subtitle = "{{s_panel}}", caption = "{{n_panel}}",
                  theme = theme(plot.background = element_rect(fill = "black", colour = NA),
                                plot.title = element_text(colour = "white", face = "bold", size = 12),
                                plot.subtitle = element_text(colour = "#b8b8b8", size = 8.6),
                                plot.caption = element_text(colour = "#b8b8b8", size = 7, hjust = 0)))

## ---- r-guardar2 ----
ggsave("{{out}}/{{f}}-paneles-r.png", width = 7, height = 5.8, dpi = 200, bg = "black")

## ---- r-activos ----
{{activos}} <- read.csv("{{csv2}}")
{{todos}} <- cbind({{precios}}[c("{{fecha}}", "wti")], {{activos}}[-1])
{{nombres_s}} <- names({{todos}})[-1]
{{series}} <- setNames(lapply({{nombres_s}}, function(s) {{preparar}}({{todos}}, s)), {{nombres_s}})
for (s in {{nombres_s}}) {
  d <- {{series}}[[s]]
  {{fin}} <- tapply(d${{var}}, d${{anio}}, function(x) x[length(x)])
  cat(s, length({{fin}}), round(range(d${{var}}), 1), "|", round({{fin}}["2026"], 1), sum({{fin}} > {{fin}}["2026"]) + 1, "\n")
}

## ---- r-ficha ----
{{ficha}} <- function(d, {{nombre}}, {{unidad}}, {{fuente}}, {{limites}}) {
  v <- tail(d${{var}}, 1)
  {{rango}} <- range(d${{var}})
  d${{var}}[d${{var}} < {{limites}}[1]] <- NA  # {{c_recorte}}
  {{alto}} <- diff({{limites}})
  {{pon}} <- function(x, y, t, ...) annotate("text", x = x * 262, y = {{limites}}[1] + y * {{alto}}, label = {{menos_r}}, vjust = 1, ...)
  {{dibujar}}(d, "#ffd166", 2) +
    {{pon}}(-0.1, 1.33, {{nombre}}, colour = "white", size = 3.5, fontface = "bold", hjust = 0) +
    {{pon}}(-0.1, 1.215, {{unidad}}, colour = "#9aa0aa", size = 2.5, hjust = 0) +
    {{pon}}(0.36, 1.32, "{{este}}", colour = "#c8c8c8", size = 2.8, hjust = 0) +
    {{pon}}(0.485, 1.32, sprintf("%+.1f%%", v), colour = if (v > 0) "#7dff9b" else "#ff7070", size = 2.8, fontface = "bold", hjust = 0) +
    {{pon}}(0.69, 1.32, "{{alfecha}}", colour = "#c8c8c8", size = 2.8, hjust = 0) +
    {{pon}}(0.36, 1.21, sprintf("{{minimo_t}} %+.1f%%", {{rango}}[1]), colour = "#c8c8c8", size = 2.8, hjust = 0) +
    {{pon}}(0.69, 1.21, sprintf("{{maximo_t}} %+.1f%%", {{rango}}[2]), colour = "#c8c8c8", size = 2.8, hjust = 0) +
    {{pon}}(-0.1, -0.13, paste0("{{fuente_t}}: ", {{fuente}}), colour = "#9aa0aa", size = 2.3, hjust = 0) +
    {{pon}}(1, -0.13, paste0(min(d${{anio}}), "–2026"), colour = "#9aa0aa", size = 2.3, hjust = 1) +
    coord_cartesian(xlim = c(0, 262), ylim = {{limites}}, expand = FALSE, clip = "off") +
    theme(plot.margin = margin(46, 8, 18, 8))
}

## ---- r-tablero ----
{{fichas}} <- list(
  list("wti", "{{p_wti}}", "{{u1}}", "EIA", c(-100, 155)), list("metal", "{{a_metal}}", "{{u2}}", "{{sim}}", c(-45, 75)),
  list("{{bolsa_1}}", "{{a_b1}}", "{{u3}}", "{{sim}}", c(-60, 60)), list("{{bolsa_2}}", "{{a_b2}}", "{{u3}}", "{{sim}}", c(-45, 190)))
wrap_plots(lapply({{fichas}}, function(k) {{ficha}}({{series}}[[k[[1]]]], k[[2]], k[[3]], k[[4]], k[[5]])), ncol = 2) +
  plot_annotation(title = "{{t_tab}}", subtitle = "{{s_tab}}", caption = "{{n_tab}}",
                  theme = theme(plot.background = element_rect(fill = "black", colour = NA),
                                plot.title = element_text(colour = "#ffd166", face = "bold", size = 12.5),
                                plot.subtitle = element_text(colour = "#b8b8b8", size = 8.4, margin = margin(3, 0, 6, 0)),
                                plot.caption = element_text(colour = "#b8b8b8", size = 7, hjust = 0)))

## ---- r-guardar4 ----
ggsave("{{out}}/{{f}}-tablero-r.png", width = 7, height = 6.4, dpi = 200, bg = "black")
