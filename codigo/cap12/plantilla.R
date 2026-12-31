## ---- r-datos ----
library(ggplot2)
library(patchwork)

{{mensual}} <- read.csv("{{csv}}")
head({{mensual}}, 3)
nrow({{mensual}})

## ---- r-retornos ----
{{dic}} <- subset({{mensual}}, substr({{mes}}, 6, 7) == "12")
n <- nrow({{dic}})
{{ret_d}} <- data.frame(
  {{anio}} = as.integer(substr({{dic}}${{mes}}[-1], 1, 4)),
  {{ret}} = round(100 * ({{dic}}${{nivel}}[-1] / {{dic}}${{nivel}}[-n] - 1), 1))
tail({{ret_d}}, 3)

## ---- r-resumen ----
{{prom}} <- mean({{ret_d}}${{ret}})
{{cerca}} <- sum(abs({{ret_d}}${{ret}} - {{prom}}) <= 2)
c(nrow({{ret_d}}), round({{prom}}, 1), {{cerca}}, round(100 * mean({{ret_d}}${{ret}} > 0)))
range({{ret_d}}${{ret}})

## ---- r-primero ----
ggplot({{ret_d}}, aes({{ret}})) +
  geom_histogram(bins = 30) +
  labs(title = "{{t_primero}}", y = "{{eje_y}}")

## ---- r-guardar0 ----
ggsave("{{out}}/{{f}}-primero-r.png", width = 7, height = 3, dpi = 200)

## ---- r-columnas ----
{{columnar}} <- function(r, {{ancho}} = 10) floor(r / {{ancho}}) * {{ancho}}
{{columnar}}(c(14.7, 3, -3, -44))

{{ret_d}}${{columna}} <- pmin(pmax({{columnar}}({{ret_d}}${{ret}}), -50), 50)
table({{ret_d}}${{columna}})

## ---- r-anchos ----
{{pn}} <- c("{{a5}}", "{{a10}}", "{{a20}}")
{{d12}} <- do.call(rbind, lapply(1:3, function(i) {
  a <- c(5, 10, 20)[i]
  as.data.frame(table(x = {{columnar}}({{ret_d}}${{ret}}, a)), stringsAsFactors = FALSE) |>
    transform(x = as.numeric(x) + a / 2, a = a, {{gr}} = {{pn}}[i])
}))
ggplot({{d12}}, aes(x, Freq, width = 0.9 * a)) +
  geom_col(fill = "#257de0") +
  facet_wrap(vars(factor({{gr}}, {{pn}})), scales = "free_y") +
  scale_x_continuous(breaks = c(-40, 0, 40), labels = c("-40%", "0%", "40%")) +
  labs(title = "{{t_anchos}}", caption = "{{n_sim}}") +
  theme_minimal(base_size = 11) +
  theme(panel.grid = element_blank(), axis.text.y = element_blank(), axis.title = element_blank(),
        strip.text = element_text(hjust = 0), plot.title = element_text(face = "bold"),
        plot.caption = element_text(colour = "#666666", hjust = 0))

## ---- r-guardar1 ----
ggsave("{{out}}/{{f}}-anchos-r.png", width = 7, height = 3.2, dpi = 200, bg = "white")

## ---- r-filas ----
{{ficha}} <- {{ret_d}}[order({{ret_d}}${{columna}}, {{ret_d}}${{ret}}, {{ret_d}}${{anio}}), ]  # {{c_orden}}
{{ficha}}${{fila}} <- ave({{ficha}}${{ret}}, {{ficha}}${{columna}}, FUN = seq_along) - 1  # {{c_cero}}
print(subset({{ficha}}, {{columna}} == 40), row.names = FALSE)

## ---- r-coordenadas ----
{{an}} <- 84; {{al}} <- 38; {{hueco}} <- 4  # {{c_med}}
{{ficha}}$x <- ({{ficha}}${{columna}} + 50) / 10 * ({{an}} + {{hueco}})
{{ficha}}$y <- {{ficha}}${{fila}} * ({{al}} + {{hueco}})
print(subset({{ficha}}, {{anio}} == 2025), row.names = FALSE)

## ---- r-esquinas ----
# x, y: {{doc}}
{{esquinas}} <- function(x, y, r = 7) {
  t <- seq(0, pi / 2, length.out = 8)
  k <- rep(0:3, each = 8)
  cx <- c(x + {{an}} - r, x + r, x + r, x + {{an}} - r)
  cy <- c(y + {{al}} - r, y + {{al}} - r, y + r, y + r)
  data.frame(px = cx[k + 1] + r * cos(t + k * pi / 2),
             py = cy[k + 1] + r * sin(t + k * pi / 2))
}

{{una}} <- {{esquinas}}(0, 0)
ggplot({{una}}, aes(px, py)) +
  geom_polygon(fill = "#8fd07a") +
  geom_point(size = 1.6) +
  coord_equal() +
  labs(title = "{{t_ficha}}", x = NULL, y = NULL) +
  theme_minimal(base_size = 11) +
  theme(plot.title = element_text(face = "bold"), panel.grid.minor = element_blank())

## ---- r-guardar2 ----
ggsave("{{out}}/{{f}}-ficha-r.png", width = 7, height = 3.6, dpi = 200, bg = "white")

## ---- r-cuerpo ----
{{cuerpo}} <- do.call(rbind, lapply(seq_len(nrow({{ficha}})), function(i) {
  cbind({{esquinas}}({{ficha}}$x[i], {{ficha}}$y[i]), {{anio}} = {{ficha}}${{anio}}[i], {{columna}} = {{ficha}}${{columna}}[i])
}))  # {{c_cuerpo}}
dim({{cuerpo}})

## ---- r-colores ----
{{colores}} <- c("-50" = "#a51d2d", "-40" = "#a51d2d", "-30" = "#cf3a2f", "-20" = "#ff5a36",
             "-10" = "#f39c4a", "0" = "#cfcb5d", "10" = "#8fd07a", "20" = "#54d49a",
             "30" = "#40c8c8", "40" = "#2b8fd8", "50" = "#2563b8")

# {{doc2}}
{{tinta}} <- function({{color}}) {
  rgb <- col2rgb({{color}}) / 255
  lin <- ifelse(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055)^2.4)
  {{luz}} <- colSums(lin * c(0.2126, 0.7152, 0.0722))
  ifelse({{luz}} < 0.18, "#ffffff", "#111111")
}
setNames({{tinta}}({{colores}}), names({{colores}}))

## ---- r-pintar ----
{{ultimo}} <- {{ficha}}${{anio}} == max({{ficha}}${{anio}})  # {{c_ult}}
{{ficha}}${{color}} <- ifelse({{ultimo}}, "#111111", {{colores}}[as.character({{ficha}}${{columna}})])
{{ficha}}${{borde}} <- ifelse({{ultimo}}, "#f5f0d6", {{ficha}}${{color}})
{{ficha}}${{letra}} <- ifelse({{ultimo}}, "#f5f0d6", {{tinta}}({{ficha}}${{color}}))
{{cuerpo}} <- merge({{cuerpo}}, {{ficha}}[c("{{anio}}", "{{color}}", "{{borde}}")], sort = FALSE)
print(tail({{ficha}}[c("{{anio}}", "{{ret}}", "{{color}}", "{{letra}}")], 3), row.names = FALSE)

## ---- r-pasos ----
{{base}} <- function(p, t) p + scale_fill_identity() + scale_colour_identity() +
  coord_equal(xlim = c(-10, 974), ylim = c(-10, 1440), expand = FALSE) + labs(title = t) + theme_void() +
  theme(plot.background = element_rect(fill = "black", colour = NA), plot.margin = margin(6, 4, 4, 4),
        plot.title = element_text(colour = "#efe5bf", size = 8))
p1 <- ggplot({{ficha}}) + geom_point(aes(x + {{an}} / 2, y + {{al}} / 2), colour = "#efe5bf", size = 0.5)
p2 <- ggplot({{cuerpo}}, aes(px, py, group = {{anio}})) + geom_polygon(fill = "#777777")
p3 <- ggplot({{cuerpo}}, aes(px, py, group = {{anio}})) +
  geom_polygon(aes(fill = {{colores}}[as.character({{columna}})]))
p4 <- ggplot({{cuerpo}}) +
  geom_polygon(aes(px, py, group = {{anio}}, fill = {{color}}, colour = {{borde}}), linewidth = 0.3) +
  geom_text(aes(x + {{an}} / 2, y + {{al}} / 2, label = {{anio}}, colour = {{letra}}), {{ficha}}, size = 1.05)
{{base}}(p1, "{{p1}}") + {{base}}(p2, "{{p2}}") + {{base}}(p3, "{{p3}}") + {{base}}(p4, "{{p4}}") +
  plot_layout(nrow = 1) + plot_annotation(theme = theme(plot.background = element_rect(fill = "black", colour = NA)))

## ---- r-guardar3 ----
ggsave("{{out}}/{{f}}-pasos-r.png", width = 9, height = 3.55, dpi = 250, bg = "black")

## ---- r-final ----
{{ejes}} <- data.frame(k = seq(-50, 50, 10))
ggplot({{cuerpo}}) +
  geom_polygon(aes(px, py, group = {{anio}}, fill = {{color}}, colour = {{borde}}), linewidth = 0.5) +
  geom_text(aes(x + {{an}} / 2, y + {{al}} / 2, label = {{anio}}, colour = {{letra}}), {{ficha}},
            size = 2.6, fontface = "bold") +
  geom_text(aes((k + 50) / 10 * ({{an}} + {{hueco}}) + {{an}} / 2, -30, label = paste0(k, "%")), {{ejes}},
            colour = "#efe5bf", size = 3.2) +
  scale_fill_identity() + scale_colour_identity() +
  coord_equal(xlim = c(-6, 970), ylim = c(-50, 1432), expand = FALSE) +
  labs(title = "{{t_final}}", subtitle = "{{s_final}}", caption = "{{n_final}}") +
  theme_void() +
  theme(plot.background = element_rect(fill = "black", colour = NA), plot.margin = margin(14, 12, 10, 12),
        plot.title = element_text(colour = "#ff5b32", face = "bold", size = 19),
        plot.subtitle = element_text(colour = "#efe5bf", size = 9.5, lineheight = 1.2, margin = margin(6, 0, 8, 0)),
        plot.caption = element_text(colour = "#b8b8b8", size = 7.5, hjust = 0, lineheight = 1.2))

## ---- r-guardar4 ----
ggsave("{{out}}/{{f}}-final-r.png", width = 7, height = 11.1, dpi = 200, bg = "black")
