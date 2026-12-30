## ---- r-datos ----
library(ggplot2)
library(patchwork)

{{precios}} <- read.csv("{{csv}}")[, c("{{fecha}}", "brent")]
{{precios}} <- {{precios}}[!is.na({{precios}}$brent), ]
{{precios}}${{fecha}} <- as.Date({{precios}}${{fecha}})
{{ipc}} <- read.csv("{{csv2}}")
{{ipc}}${{fecha}} <- as.Date({{ipc}}${{fecha}})
{{pasos}} <- read.csv("{{csv3}}")

{{precios}}${{anio}} <- as.integer(format({{precios}}${{fecha}}, "%Y"))
{{cierre}} <- tapply({{precios}}$brent, {{precios}}${{anio}}, function(x) x[length(x)])
{{precios}}${{var}} <- as.vector(100 * ({{precios}}$brent / {{cierre}}[as.character({{precios}}${{anio}} - 1)] - 1))
{{precios}}${{dia}} <- ave({{precios}}${{anio}}, {{precios}}${{anio}}, FUN = seq_along)

## ---- r-cifras ----
{{actual}} <- subset({{precios}}, {{anio}} == 2026)
{{ormuz}} <- {{pasos}}${{sem}}[{{pasos}}${{estrecho}} == "{{ormuz}}"]
{{promedio}} <- tapply({{precios}}$brent, {{precios}}${{anio}}, mean)
{{cifras}} <- list(
  brent = tail({{actual}}${{var}}, 1), brent_max = max({{actual}}${{var}}),
  {{ipc}} = tail({{ipc}}${{doce}}, 1), {{ipc}}_min = min(tail({{ipc}}${{doce}}, 11)),
  {{ormuz}} = {{ormuz}}, {{parte}} = 100 * {{ormuz}} / 79.8,  # {{c_total}}
  {{promedio}}_2025 = {{promedio}}[["2025"]], {{promedio}}_2026 = {{promedio}}[["2026"]])
for (k in names({{cifras}})) cat(sprintf("%-15s %6.1f\n", k, {{cifras}}[[k]]))

## ---- r-comprobar ----
{{pico}} <- {{actual}}[which.max({{actual}}${{var}}), ]
{{antes}} <- subset({{precios}}, {{anio}} < 2026 & {{dia}} <= {{pico}}${{dia}})
cat(format({{pico}}${{fecha}}), round(max({{antes}}${{var}}, na.rm = TRUE), 1), "\n")
n <- nrow({{ipc}})
{{alta}} <- max(which({{ipc}}${{doce}}[-n] >= {{ipc}}${{doce}}[n]))
cat(format({{ipc}}${{fecha}}[{{alta}}]), {{ipc}}${{doce}}[{{alta}}], "\n")

## ---- r-piezas ----
{{azul}} <- "#257de0"; {{naranjo}} <- "#f47230"; {{gris}} <- "#666666"; {{tinta}} <- "#191919"

{{num}} <- function(x, d = 0) sub(".", "{{sep}}", sprintf(paste0("%.", d, "f"), x), fixed = TRUE)
{{poner}} <- function(s, x) sub("{x}", x, s, fixed = TRUE)

{{limpio}} <- theme_minimal(base_size = 8) +
  theme(panel.grid = element_blank(), axis.title = element_blank(), axis.line.x = element_line(colour = "#cccccc"),
        axis.text = element_text(colour = {{gris}}, size = 8), plot.title.position = "plot",
        plot.title = element_text(face = "bold", size = 10, colour = {{tinta}}),
        plot.subtitle = element_text(size = 8, colour = {{gris}}), plot.margin = margin(6, 8, 4, 8))

{{tarjeta}} <- function({{cifra}}, {{texto}}, {{color}}) {
  ggplot() +
    annotate("text", x = 0, y = 1, label = {{cifra}}, hjust = 0, vjust = 1, size = 8.8, fontface = "bold", colour = {{color}}) +
    annotate("text", x = 0, y = 0.5, label = paste(strwrap({{texto}}, 33), collapse = "\n"),
             hjust = 0, vjust = 1, size = 2.8, lineheight = 1.05, colour = {{tinta}}) +
    coord_cartesian(xlim = c(0, 1), ylim = c(-0.15, 1), clip = "off") +
    theme_void() + theme(plot.margin = margin(4, 4, 4, 8))
}

## ---- r-pagina ----
{{tarjetas}} <- {{tarjeta}}(paste0("+", {{num}}({{cifras}}$brent), "%"), {{poner}}("{{m1}}", {{num}}({{cifras}}$brent_max)), {{naranjo}}) +
  {{tarjeta}}(paste0({{num}}({{cifras}}${{ipc}}, 1), "%"), {{poner}}("{{m2}}", {{num}}({{cifras}}${{ipc}}_min, 1)), {{azul}}) +
  {{tarjeta}}(paste0({{num}}({{cifras}}${{parte}}), "%"), {{poner}}("{{m3}}", {{num}}({{cifras}}${{ormuz}}, 1)), {{tinta}})

{{inicio}} <- as.vector(tapply({{actual}}${{dia}}, format({{actual}}${{fecha}}, "%m"), min))[c(1, 3, 5, 7, 9, 11)]
a <- ggplot(subset({{precios}}, {{anio}} >= 1988 & {{anio}} < 2026), aes({{dia}}, {{var}})) +
  geom_line(aes(group = {{anio}}), colour = "#8a8a8a", alpha = 0.3, linewidth = 0.25) +
  geom_hline(yintercept = 0, colour = {{tinta}}, linewidth = 0.3) +
  geom_line(data = {{actual}}, colour = {{naranjo}}, linewidth = 1) +
  annotate("text", x = {{pico}}${{dia}} + 4, y = {{pico}}${{var}}, label = "2026", colour = {{naranjo}}, fontface = "bold", hjust = 0, size = 3.6) +
  scale_x_continuous(breaks = {{inicio}}, labels = strsplit("{{nombres_t}}", ",")[[1]], expand = c(0.005, 0)) +
  scale_y_continuous(labels = function(x) paste0(x, "%")) +
  labs(title = "{{ta}}", subtitle = "{{sa}}") + {{limpio}}

b <- ggplot({{ipc}}, aes({{fecha}}, {{doce}})) +
  annotate("rect", xmin = min({{ipc}}${{fecha}}), xmax = max({{ipc}}${{fecha}}), ymin = 2, ymax = 4, fill = "#eeeeee") +
  geom_line(colour = {{azul}}, linewidth = 0.8) +
  geom_point(data = tail({{ipc}}, 1), colour = {{azul}}, size = 1.6) +
  annotate("text", x = min({{ipc}}${{fecha}}) + 15, y = 2.6, label = "{{rango}}", hjust = 0, size = 2.6, colour = {{gris}}) +
  scale_y_continuous(limits = c(0, 15), expand = c(0, 0)) +
  labs(title = "{{tb}}", subtitle = "{{sb}}") + {{limpio}}

c <- ggplot({{pasos}}, aes({{sem}}, reorder({{estrecho}}, {{sem}}), fill = {{estrecho}} == "{{ormuz}}")) +
  geom_col(width = 0.7) +
  geom_text(aes(label = {{num}}({{sem}}, 1)), hjust = -0.2, size = 2.6, colour = {{tinta}}) +
  scale_fill_manual(values = c("#c9cdd2", {{tinta}}), guide = "none") +
  scale_x_continuous(limits = c(0, 27), breaks = NULL, expand = c(0, 0)) +
  labs(title = "{{tc}}", subtitle = "{{sc}}") + {{limpio}} + theme(axis.line.x = element_blank())

{{pagina}} <- wrap_elements(full = {{tarjetas}}) / a / (b + c) + plot_layout(heights = c(1.05, 2.5, 1.9)) +
  plot_annotation(title = "{{titular}}", subtitle = "{{sub}}", caption = "{{fuente}}",
                  theme = theme(plot.title = element_text(face = "bold", size = 14.5, colour = {{tinta}}),
                                plot.subtitle = element_text(size = 9, colour = {{gris}}),
                                plot.caption = element_text(size = 6.4, colour = {{gris}}, hjust = 0)))
{{pagina}}

## ---- r-guardar1 ----
ggsave("{{out}}/{{f}}-pagina-r.png", {{pagina}}, width = 7, height = 8.8, dpi = 200, bg = "white")
