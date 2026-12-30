## ---- r-datos ----
library(ggplot2)

{{liga}} <- read.csv("{{csv}}", encoding = "UTF-8")
head({{liga}}, 4)

## ---- r-primero ----
p1 <- ggplot({{liga}}, aes({{equipo}}, {{puntos}})) +
  geom_col()
p1

## ---- r-guardar1 ----
ggsave("img/{{f}}-primero-r.png", p1, width = 7, height = 3.8, dpi = 200, bg = "white")

## ---- r-neutro ----
# {{c_orden}}
{{liga}}${{equipo}} <- factor({{liga}}${{equipo}}, levels = rev({{liga}}${{equipo}}))

p2 <- ggplot({{liga}}, aes({{puntos}}, {{equipo}})) +
  geom_col(fill = "#8fa3b8", width = 0.72) +
  geom_text(aes(label = {{puntos}}), hjust = -0.35, size = 3.3, colour = "#191919") +
  scale_x_continuous(limits = c(0, 70), expand = c(0, 0)) +
  labs(title = "{{t2}}", x = NULL, y = NULL, caption = "{{n}}") +
  theme_minimal(base_size = 12) +
  theme(panel.grid = element_blank(), axis.text.x = element_blank(),
        plot.title.position = "plot", plot.caption.position = "plot",
        plot.caption = element_text(hjust = 0, colour = "#666666", size = 8.5))
p2

## ---- r-guardar2 ----
ggsave("img/{{f}}-neutro-r.png", p2, width = 7, height = 4.8, dpi = 200, bg = "white")

## ---- r-funcion ----
{{resaltar}} <- function({{equipos}}, {{colores}}, {{titulo}}, {{bajada}}) {
  {{liga}}$color <- "#d5d9de"
  {{liga}}$color[match({{equipos}}, {{liga}}${{equipo}})] <- {{colores}}
  p2 +
    geom_col(aes(fill = color), data = {{liga}}, width = 0.72) +
    scale_fill_identity() +
    labs(title = {{titulo}}, subtitle = {{bajada}}) +
    theme(plot.title = element_text(face = "bold"),
          plot.subtitle = element_text(colour = "#666666"))
}

## ---- r-lideres ----
p3 <- {{resaltar}}(
  c("Colo Colo", "Universidad de Chile", "Universidad Católica"),
  "#257de0",
  "{{t3}}",
  "{{s3}}"
)
p3

## ---- r-guardar3 ----
ggsave("img/{{f}}-lideres-r.png", p3, width = 7, height = 5, dpi = 200, bg = "white")

## ---- r-final ----
p4 <- {{resaltar}}(
  c("Cobresal", "Unión La Calera"),
  c("#257de0", "#f47230"),
  "{{t4}}",
  "{{s4}}"
) +
  annotate("text", x = 38, y = "Cobresal", hjust = 0, size = 3.4,
           label = "{{a_cob}}") +
  annotate("text", x = 38, y = "Unión La Calera", hjust = 0, size = 3.4,
           fontface = "bold", label = "{{a_cal}}")
p4

## ---- r-guardar4 ----
ggsave("img/{{f}}-final-r.png", p4, width = 7, height = 5, dpi = 200, bg = "white")

## ---- r-eje ----
library(patchwork)
{{extremos}} <- subset({{liga}}, {{equipo}} %in% c("Colo Colo", "Universidad de Concepción"))
{{barras}} <- function({{desde}}, {{titulo}}) {
  ggplot({{extremos}}, aes(y = {{equipo}})) +
    geom_segment(aes(x = {{desde}}, xend = {{puntos}}, yend = {{equipo}}), colour = "#257de0", linewidth = 14) +
    geom_text(aes(x = {{puntos}}, label = {{puntos}}), hjust = -0.4, size = 3.6) +
    scale_x_continuous(limits = c({{desde}}, {{desde}} + (65 - {{desde}}) * 1.2),
                       breaks = c({{desde}}, 65), expand = c(0, 0)) +
    labs(title = {{titulo}}, x = NULL, y = NULL) +
    theme_minimal(base_size = 12) +
    theme(panel.grid = element_blank(), plot.title = element_text(size = 11, face = "bold"),
          axis.line.x = element_line(colour = "#666666"))
}
p5 <- {{barras}}(0, "{{t_eje}} 0") + {{barras}}(25, "{{t_eje}} 25")
p5

## ---- r-guardar5 ----
ggsave("img/{{f}}-eje-r.png", p5, width = 7.6, height = 2.2, dpi = 200, bg = "white")
