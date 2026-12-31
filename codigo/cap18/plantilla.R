## ---- r-datos ----
library(ggplot2)
library(patchwork)

{{ipc}} <- read.csv("{{csv}}")
{{ipc}}${{fecha}} <- as.Date({{ipc}}${{fecha}})
{{precios}} <- read.csv("{{csv3}}")
{{precios}}${{fecha}} <- as.Date({{precios}}${{fecha}})
{{precios}} <- subset({{precios}}, {{fecha}} >= as.Date("2026-01-01") & !is.na(brent))

## ---- r-estilo ----
{{azul}} <- "#257de0"

{{estilo}} <- function({{base}} = 9) {
  theme_minimal(base_size = {{base}}) +
    theme(panel.grid.minor = element_blank(), panel.grid.major.x = element_blank(),
          panel.grid.major.y = element_line(colour = "#e6e6e6"),
          axis.line.x = element_line(colour = "#cccccc"), axis.title = element_blank(),
          axis.text = element_text(colour = "#666666", size = rel(1)),
          plot.title.position = "plot", plot.caption.position = "plot",
          plot.title = element_text(face = "bold", colour = "#191919", size = rel(1.25)),
          plot.subtitle = element_text(colour = "#666666", size = rel(1)),
          plot.caption = element_text(colour = "#666666", hjust = 0, size = rel(0.8)))
}

## ---- r-comparar ----
a <- ggplot({{ipc}}, aes({{fecha}}, {{doce}})) + geom_line()
b <- ggplot({{precios}}, aes({{fecha}}, brent)) + geom_line()

c <- ggplot({{ipc}}, aes({{fecha}}, {{doce}})) +
  geom_line(colour = {{azul}}, linewidth = 0.8) +
  scale_x_date(date_labels = "%Y") + coord_cartesian(ylim = c(0, NA)) +
  labs(title = "{{t_inf}}", subtitle = "{{s_inf}}", caption = "{{n_inf}}") + {{estilo}}(7.5)
d <- ggplot({{precios}}, aes({{fecha}}, brent)) +
  geom_line(colour = {{azul}}, linewidth = 0.8) +
  scale_x_date(date_labels = "%m", date_breaks = "2 months") + coord_cartesian(ylim = c(0, NA)) +
  labs(title = "{{t_pet}}", subtitle = "{{s_pet}}", caption = "{{n_pet}}") + {{estilo}}(7.5)
(a + b) / (c + d)

## ---- r-guardar1 ----
ggsave("{{out}}/{{f}}-estilo-r.png", width = 7, height = 5.6, dpi = 200, bg = "white")

## ---- r-medidas ----
{{medidas}} <- list({{informe}} = c(6.5, 3.8, 9), {{lamina}} = c(13.3, 7.5, 24))  # {{ancho}}, {{alto}}, {{base}}

{{guardar}} <- function({{grafico}}, {{uso}}, {{nota}}) {
  m <- {{medidas}}[[{{uso}}]]
  ggsave(paste0({{nota}}, "-", {{uso}}, ".png"), {{grafico}}(m[3]), width = m[1], height = m[2], dpi = 200, bg = "white")
}

{{linea}} <- function({{base}}) {
  ggplot({{ipc}}, aes({{fecha}}, {{doce}})) +
    geom_line(colour = {{azul}}, linewidth = {{base}} / 11) +
    scale_x_date(date_labels = "%Y") + coord_cartesian(ylim = c(0, 15)) +
    labs(title = "{{t_inf}}", subtitle = "{{s_inf}}", caption = "{{n_inf}}") + {{estilo}}({{base}})
}
{{guardar}}({{linea}}, "{{informe}}", "{{out}}/{{f}}-{{inflacion}}")
{{guardar}}({{linea}}, "{{lamina}}", "{{out}}/{{f}}-{{inflacion}}")

## ---- r-guardar2 ----
r <- function(t) plot_annotation(title = t, theme = theme(plot.title = element_text(size = 8, face = "bold", colour = "#c2410c")))
wrap_elements({{linea}}(3.2) + r("{{lam_mal}}")) + wrap_elements({{linea}}(7.6) + r("{{lam_bien}}"))
ggsave("{{out}}/{{f}}-lamina-r.png", width = 7, height = 2.7, dpi = 200, bg = "white")
unlink(paste0("{{out}}/{{f}}-{{inflacion}}-", c("{{informe}}", "{{lamina}}"), ".png"))

## ---- r-parrafo ----
{{meses}} <- strsplit("{{meses_t}}", ",")[[1]]
{{num}} <- function(x) sub(".", "{{sep}}", sprintf("%.1f", x), fixed = TRUE)
{{mes_f}} <- function(f) paste0({{meses}}[as.integer(format(f, "%m"))], " {{de}}", format(f, "%Y"))
{{poner}} <- function(s, ...) {
  v <- list(...)
  for (k in names(v)) s <- gsub(paste0("{", k, "}"), v[[k]], s, fixed = TRUE)
  s
}

{{parrafo}} <- function({{ipc}}) {
  n <- nrow({{ipc}})
  v <- {{ipc}}${{doce}}[n]
  d <- round(v - 3, 1)
  {{compara}} <- if (d == 0) "{{igual}}" else {{poner}}(if (d > 0) "{{sobre}}" else "{{bajo}}", d = {{num}}(abs(d)))
  {{altos}} <- which({{ipc}}${{doce}}[-n] >= v)
  c <- round(v - {{ipc}}${{doce}}[n - 1], 1)
  {{lugar}} <- if (c > 0 && length({{altos}}) && max({{altos}}) < n - 6) {
    {{poner}}("{{desde}}", m = {{mes_f}}({{ipc}}${{fecha}}[max({{altos}})]))
  } else if (c == 0) {
    "{{queda}}"
  } else {{poner}}(if (c > 0) "{{sube}}" else "{{baja}}", d = {{num}}(abs(c)))
  {{poner}}("{{frase}}", {{mes}} = {{mes_f}}({{ipc}}${{fecha}}[n]), v = {{num}}(v), {{compara}} = {{compara}}, {{lugar}} = {{lugar}})
}
writeLines(strwrap({{parrafo}}({{ipc}}), 76))

## ---- r-cambio ----
{{ensayo}} <- {{ipc}}
{{ensayo}}${{doce}}[nrow({{ensayo}})] <- 2.7
writeLines(strwrap({{parrafo}}({{ensayo}}), 76))
writeLines(strwrap({{parrafo}}(head({{ipc}}, -4)), 76))

## ---- r-revisar ----
{{revisar}} <- function({{ipc}}, {{cierre}}) {
  {{todos}} <- seq(min({{ipc}}${{fecha}}), max({{ipc}}${{fecha}}), by = "month")
  x <- {{ipc}}${{doce}}
  {{problemas}} <- c("{{p1}}", "{{p2}}", "{{p3}}", "{{p4}}")[c(
    length({{todos}}) != nrow({{ipc}}),
    anyNA(x),
    any(x < -5 | x > 30, na.rm = TRUE),
    max({{ipc}}${{fecha}}) != as.Date({{cierre}}))]
  if (length({{problemas}})) paste({{problemas}}, collapse = "; ") else "{{ok}}"
}
cat({{revisar}}({{ipc}}, "2026-11-01"), "\n")
{{ensayo}}${{doce}}[4] <- 48
cat({{revisar}}({{ensayo}}[-11, ], "2026-12-01"), "\n")

## ---- r-secreto ----
{{empresas}} <- read.csv("{{csv2}}")

{{peligro}} <- function({{empresas}}) {
  r <- do.call(rbind, lapply(split({{empresas}}, {{empresas}}${{sector}}), function(g) {
    v <- sort(g${{ventas}}, decreasing = TRUE)
    data.frame({{sector}} = g${{sector}}[1], {{n}} = length(v), {{total}} = sum(v), {{mayor}} = v[1], {{segunda}} = v[2])
  }))
  r${{error}} <- round(100 * (r${{total}} - r${{segunda}} - r${{mayor}}) / r${{mayor}}, 1)
  r${{sale}} <- r${{n}} >= 4 & r${{error}} >= 20
  r
}
print({{peligro}}({{empresas}}), row.names = FALSE)

## ---- r-agrupar ----
{{grupos}} <- {{empresas}}
{{grupos}}${{sector}}[{{grupos}}${{sector}} %in% c("{{energia}}", "{{puertos}}")] <- "{{fusion}}"
print({{peligro}}({{grupos}}), row.names = FALSE)

## ---- r-barras ----
{{barras}} <- function(r, t) {
  ggplot(r, aes({{total}}, reorder({{sector}}, {{total}}), fill = {{sale}})) +
    geom_col(width = 0.72) +
    geom_text(aes(label = format({{total}}, big.mark = "{{miles}}", decimal.mark = "{{sep}}", trim = TRUE)), hjust = -0.15, size = 3, colour = "#191919") +
    scale_fill_manual(values = c(`TRUE` = {{azul}}, `FALSE` = "#f47230"), guide = "none") +
    scale_x_continuous(limits = c(0, 2100), breaks = NULL) +
    labs(title = t) + {{estilo}}(9) +
    theme(panel.grid.major.y = element_blank(), axis.line.x = element_blank(), plot.title = element_text(size = 9.5),
          plot.title.position = "panel", axis.text.y = element_text(colour = "#191919"))
}
{{barras}}({{peligro}}({{empresas}}), "{{t_sec1}}") / {{barras}}({{peligro}}({{grupos}}), "{{t_sec2}}") +
  plot_layout(heights = c(6, 5)) +
  plot_annotation(title = "{{t_sec}}", subtitle = "{{s_sec}}",
                  theme = theme(plot.title = element_text(face = "bold", size = 12, colour = "#191919"),
                                plot.subtitle = element_text(size = 9, colour = "#666666")))

## ---- r-guardar3 ----
ggsave("{{out}}/{{f}}-secreto-r.png", width = 7, height = 4.6, dpi = 200, bg = "white")
