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
