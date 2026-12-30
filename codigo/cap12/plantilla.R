## ---- r-datos ----
library(ggplot2)

{{datos}} <- read.csv("{{csv}}")
{{promedio}} <- mean({{datos}}${{ret}})
{{cerca}} <- sum(abs({{datos}}${{ret}} - {{promedio}}) <= 2)
print(tail({{datos}}, 3), row.names = FALSE)
c(round({{promedio}}, 1), {{cerca}}, round(100 * mean({{datos}}${{ret}} > 0)))

## ---- r-primero ----
ggplot({{datos}}, aes({{ret}})) +
  geom_histogram(bins = 30) +
  labs(title = "{{t_primero}}", y = "{{eje_y}}")

## ---- r-guardar0 ----
ggsave("{{out}}/{{f}}-primero-r.png", width = 7, height = 3, dpi = 200)

## ---- r-fichas ----
{{fichas}} <- function(d, {{ancho}} = 10) {
  d <- d[order(d${{anio}}), ]
  d${{tramo}} <- floor(d${{ret}} / {{ancho}}) * {{ancho}}
  d${{fila}} <- ave(d${{anio}}, d${{tramo}}, FUN = seq_along) - 1
  d
}
{{ficha}}s <- {{fichas}}({{datos}})
print(tail({{ficha}}s, 3), row.names = FALSE)
table({{ficha}}s${{tramo}})

## ---- r-anchos ----
{{paneles}} <- c("{{p5}}", "{{p10}}", "{{p20}}")
d <- do.call(rbind, lapply(1:3, function(i) {
  a <- c(5, 10, 20)[i]
  cbind({{fichas}}({{datos}}, a), a = a, {{grupo}} = {{paneles}}[i])
}))
ggplot(d) +
  geom_rect(aes(xmin = {{tramo}}, xmax = {{tramo}} + 0.9 * a, ymin = {{fila}}, ymax = {{fila}} + 0.8), fill = "#257de0") +
  facet_wrap(vars(factor({{grupo}}, {{paneles}})), scales = "free_y") +
  scale_x_continuous(breaks = c(-40, 0, 40), labels = c("-40%", "0%", "40%")) +
  labs(title = "{{t_anchos}}", caption = "{{n_sim}}") +
  theme_minimal(base_size = 11) +
  theme(panel.grid = element_blank(), axis.text.y = element_blank(), axis.title = element_blank(),
        axis.line.x = element_line(colour = "#666666"), strip.text = element_text(hjust = 0),
        plot.title = element_text(face = "bold"), plot.caption = element_text(colour = "#666666", hjust = 0))

## ---- r-guardar1 ----
ggsave("{{out}}/{{f}}-anchos-r.png", width = 7, height = 3.6, dpi = 200, bg = "white")

## ---- r-esquinas ----
# x, y: {{doc}}
{{esquinas}} <- function(x, y, w = 84, h = 38, r = 7) {
  t <- seq(0, pi / 2, length.out = 8)
  k <- rep(0:3, each = 8)
  cx <- c(x + w - r, x + r, x + r, x + w - r)
  cy <- c(y + h - r, y + h - r, y + r, y + r)
  data.frame(px = cx[k + 1] + r * cos(t + k * pi / 2),
             py = cy[k + 1] + r * sin(t + k * pi / 2))
}
nrow({{esquinas}}(0, 0))

## ---- r-colores ----
{{colores}} <- c("-40" = "#cf3a2f", "-30" = "#ff5a36", "-20" = "#f39c4a", "-10" = "#cfcb5d", "0" = "#8fd07a",
             "10" = "#54d49a", "20" = "#40c8c8", "30" = "#2b8fd8", "40" = "#2563b8")

# {{doc2}}
{{tinta}} <- function({{color}}) {
  rgb <- col2rgb({{color}}) / 255
  lin <- ifelse(rgb <= 0.04045, rgb / 12.92, ((rgb + 0.055) / 1.055)^2.4)
  {{luz}} <- colSums(lin * c(0.2126, 0.7152, 0.0722))
  ifelse({{luz}} < 0.18, "#ffffff", "#111111")
}
sapply({{colores}}, {{tinta}}, USE.NAMES = FALSE) |> setNames(names({{colores}}))

## ---- r-final ----
{{ficha}}s <- transform({{ficha}}s, x = ({{tramo}} + 40) / 10 * 88, y = {{fila}} * 42,
                    {{ultimo}} = {{anio}} == max({{anio}}))
{{ficha}}s${{color}} <- ifelse({{ficha}}s${{ultimo}}, "#111111", {{colores}}[as.character({{ficha}}s${{tramo}})])
{{ficha}}s${{borde}} <- ifelse({{ficha}}s${{ultimo}}, "#f5f0d6", {{ficha}}s${{color}})
{{ficha}}s${{letra}} <- ifelse({{ficha}}s${{ultimo}}, "#f5f0d6", {{tinta}}({{ficha}}s${{color}}))
{{cuerpo}} <- do.call(rbind, Map(function(i) cbind({{esquinas}}({{ficha}}s$x[i], {{ficha}}s$y[i]), {{ficha}}s[i, ],
                                          row.names = NULL), seq_len(nrow({{ficha}}s))))
{{bordes}} <- data.frame(k = seq(-40, 50, 10))

ggplot({{cuerpo}}) +
  geom_polygon(aes(px, py, group = {{anio}}, fill = {{color}}, colour = {{borde}}), linewidth = 0.5) +
  geom_text(aes(x + 42, y + 18, label = {{anio}}, colour = {{letra}}), {{ficha}}s, size = 3, fontface = "bold") +
  geom_text(aes((k + 40) / 10 * 88 - 2, -26, label = paste0(k, "%")), {{bordes}}, colour = "#efe5bf", size = 3.2) +
  scale_fill_identity() + scale_colour_identity() +
  coord_equal(xlim = c(-30, 9 * 88 + 26), ylim = c(-45, 36 * 42), expand = FALSE) +
  labs(title = "{{t_final}}", subtitle = "{{s_final}}", caption = "{{n_final}}") +
  theme_void() +
  theme(plot.background = element_rect(fill = "black", colour = NA), plot.margin = margin(12, 10, 10, 10),
        plot.title = element_text(colour = "#ff5b32", face = "bold", size = 17),
        plot.subtitle = element_text(colour = "#efe5bf", size = 9.5, lineheight = 1.2, margin = margin(5, 0, 6, 0)),
        plot.caption = element_text(colour = "#b8b8b8", size = 8, hjust = 0))

## ---- r-guardar2 ----
ggsave("{{out}}/{{f}}-final-r.png", width = 7, height = 10.4, dpi = 200, bg = "black")
