## ---- r-datos ----
library(ggplot2)
library(patchwork)

{{bolsa}} <- read.csv("{{csv}}")
t({{bolsa}}[c(1, 2, 240), ])

## ---- r-retornos ----
{{fechas}} <- c("{{ayer}}", "{{cierre_anio}}", "{{hace_1}}", "{{hace_5}}", "{{hace_10}}")
{{plazos}} <- c("{{q1}}", "{{q2}}", "{{q3}}", "{{q4}}", "{{q5}}")
{{bolsa}}[{{plazos}}] <- 100 * ({{bolsa}}${{hoy}} / {{bolsa}}[{{fechas}}] - 1)
{{bolsa}}${{peso}} <- 100 * {{bolsa}}${{valor}} / sum({{bolsa}}${{valor}})
{{muestra}} <- {{bolsa}}[c(1, 2, 240), c("{{codigo}}", "{{peso}}", {{plazos}})]
{{muestra}}[-1] <- round({{muestra}}[-1], 2)
print({{muestra}}, row.names = FALSE)
colSums(is.na({{bolsa}}[{{plazos}}]))

## ---- r-cuenta ----
{{dia}} <- {{bolsa}}[["{{q1}}"]]
{{antes}} <- {{bolsa}}${{valor}} / (1 + {{dia}} / 100)
{{indice}} <- 100 * (sum({{bolsa}}${{valor}}) / sum({{antes}}) - 1)
{{aporte}} <- 100 * ({{bolsa}}${{valor}} - {{antes}}) / sum({{antes}})
{{diez}} <- order(-{{bolsa}}${{peso}})[1:10]
c(nrow({{bolsa}}), sum({{dia}} > 0), round(mean({{dia}}), 2), round({{indice}}, 2))
c(round(sum({{bolsa}}${{peso}}[{{diez}}]), 1), round(sum({{aporte}}[{{diez}}]), 2), round(sum({{aporte}}[-{{diez}}]), 2))

## ---- r-cuadrar ----
{{cuadrar}} <- function({{area}}, x, y, {{ancho}}, {{alto}}) {
  # {{c1}}
  {{area}} <- {{area}} / sum({{area}}) * {{ancho}} * {{alto}}
  {{cajas}} <- NULL
  i <- 1
  while (i <= length({{area}})) {
    {{lado}} <- min({{ancho}}, {{alto}})
    {{peor}} <- function({{fila}}) {  # {{c2}}
      s <- sum({{fila}})
      max({{lado}}^2 * {{fila}}[1] / s^2, s^2 / ({{lado}}^2 * {{fila}}[length({{fila}})]))
    }
    j <- i
    while (j < length({{area}}) && {{peor}}({{area}}[i:(j + 1)]) <= {{peor}}({{area}}[i:j])) j <- j + 1  # {{c3}}
    {{fila}} <- {{area}}[i:j]
    {{grosor}} <- sum({{fila}}) / {{lado}}
    {{largo}} <- {{fila}} / {{grosor}}
    {{pos}} <- cumsum({{largo}}) - {{largo}}
    if ({{ancho}} >= {{alto}}) {  # {{c4}}
      {{cajas}} <- rbind({{cajas}}, cbind(x, y + {{pos}}, {{grosor}}, {{largo}}))
      x <- x + {{grosor}}
      {{ancho}} <- {{ancho}} - {{grosor}}
    } else {
      {{cajas}} <- rbind({{cajas}}, cbind(x + {{pos}}, y, {{largo}}, {{grosor}}))
      y <- y + {{grosor}}
      {{alto}} <- {{alto}} - {{grosor}}
    }
    i <- j + 1
  }
  unname({{cajas}})
}
round({{cuadrar}}(c(6, 6, 4, 3, 2, 2, 1), 0, 0, 6, 4), 2)

## ---- r-tiras ----
{{tec}} <- sort({{bolsa}}${{peso}}[{{bolsa}}${{sector}} == "{{tecnologia}}"], decreasing = TRUE)
{{largo}} <- {{tec}} / sum({{tec}}) * 600
{{tiras}} <- cbind(cumsum({{largo}}) - {{largo}}, 0, {{largo}}, 400)
d <- data.frame(unname(rbind({{tiras}}, {{cuadrar}}({{tec}}, 0, 0, 600, 400))),
                m = rep(factor(c("{{tt1}}", "{{tt2}}"), c("{{tt1}}", "{{tt2}}")), each = length({{tec}})))
ggplot(d) +
  geom_rect(aes(xmin = X1, xmax = X1 + X3, ymin = X2, ymax = X2 + X4), fill = "#78b9ff", colour = "white", linewidth = 0.3) +
  facet_wrap(vars(m)) +
  scale_y_reverse() + coord_equal(expand = FALSE) +
  labs(title = "{{t_tiras}}", caption = "{{n_tiras}}") +
  theme_void(base_size = 11) +
  theme(plot.title = element_text(face = "bold", size = 11.5), strip.text = element_text(hjust = 0, margin = margin(6, 0, 4, 0)),
        plot.caption = element_text(colour = "#666666", size = 8, hjust = 0), panel.spacing = unit(5, "mm"), plot.margin = margin(6, 6, 6, 6))

## ---- r-guardar0 ----
ggsave("{{out}}/{{f}}-tiras-r.png", width = 7, height = 3, dpi = 200, bg = "white")

## ---- r-anidar ----
{{ANCHO}} <- 1416
{{ALTO}} <- 876

{{anidar}} <- function(d, {{niveles}}, {{caja}}, {{franja}}) {
  # {{c5}}
  {{grupo}} <- tapply(d${{peso}}, factor(d[[{{niveles}}[1]]], unique(d[[{{niveles}}[1]]])), sum)
  {{grupo}} <- {{grupo}}[order(-{{grupo}})]
  g <- {{cuadrar}}(as.vector({{grupo}}), {{caja}}[1], {{caja}}[2], {{caja}}[3], {{caja}}[4])
  {{filas}} <- lapply(seq_along({{grupo}}), function(i) {
    {{nombre}} <- names({{grupo}})[i]
    {{fila}} <- data.frame({{nivel}} = {{niveles}}[1], {{nombre}} = {{nombre}}, {{peso}} = {{grupo}}[[i]],
                       x = g[i, 1], y = g[i, 2], {{ancho}} = g[i, 3], {{alto}} = g[i, 4])
    if (length({{niveles}}) == 1) return({{fila}})
    f <- min({{franja}}[1], g[i, 4] / 3)  # {{c6}}
    rbind({{fila}}, {{anidar}}(d[d[[{{niveles}}[1]]] == {{nombre}}, ], {{niveles}}[-1], g[i, ] + c(0, f, 0, -f), {{franja}}[-1]))
  })
  do.call(rbind, {{filas}})
}
{{mapa}} <- {{anidar}}({{bolsa}}, c("{{sector}}", "{{industria}}", "{{codigo}}"), c(0, 0, {{ANCHO}}, {{ALTO}}), c(22, 14))
table({{mapa}}${{nivel}})
print(head({{mapa}}, 4), digits = 4, row.names = FALSE)

## ---- r-color ----
{{tope}} <- setNames(c(3, 40, 60, 150, 300), {{plazos}})

{{pintar}} <- function(r, {{tope}}) {
  {{fuerza}} <- 0.30 + 0.70 * pmin(abs(r) / {{tope}}, 1)
  {{puro}} <- ifelse(r > 0, "#00ff66", "#ff2626")
  {{puro}}[is.na(r)] <- "#000000"
  {{fuerza}}[is.na(r)] <- 0
  v <- floor(t(col2rgb({{puro}})) * {{fuerza}} + 11 * (1 - {{fuerza}}) + 0.5)
  ifelse(is.na(r), "#565d68", tolower(rgb(v, maxColorValue = 255)))  # {{c7}}
}
{{pintar}}(c(-3, -0.5, 0.5, 3, NA), 3)

## ---- r-letra ----
{{letra}} <- function({{texto}}, w, h) {
  # {{c8}}
  t <- pmin((w - 8) / (0.74 * nchar({{texto}})), 0.40 * h, 40)
  ifelse(t >= 12, t, 0)
}
round({{letra}}(c("TEC1", "MAT12", "ENE4"), c(300, 30, 60), c(250, 20, 40)), 1)

## ---- r-dibujar ----
{{sectores}} <- setNames(c("#78b9ff", "#b793ff", "#22c55e", "#8395ff", "#ff9cbc", "#e7e3ff", "#ff985f", "#f4c84d", "#d8df53", "#b7ece0", "#ff6767"),
                     {{mapa}}${{nombre}}[{{mapa}}${{nivel}} == "{{sector}}"])
{{tinta}} <- function(c) ifelse(colSums(col2rgb(c) * c(0.299, 0.587, 0.114)) > 105, "#0b0b0b", "#f2f2f2")
{{decimal}} <- function({{formato}}, v) {{coma_r}}

{{dibujar}} <- function({{plazo}}, k = 1) {  # {{c9}}
  m <- {{mapa}}[{{mapa}}${{nivel}} == "{{codigo}}", ]
  e <- {{bolsa}}[match(m${{nombre}}, {{bolsa}}${{codigo}}), ]
  if ({{plazo}} == "{{peso}}") {
    m$c <- {{sectores}}[e${{sector}}]
    m$v <- {{decimal}}("%.1f%%", e${{peso}})
  } else {
    m$c <- {{pintar}}(e[[{{plazo}}]], {{tope}}[[{{plazo}}]])
    m$v <- ifelse(is.na(e[[{{plazo}}]]), "", {{decimal}}("%+.1f%%", e[[{{plazo}}]]))
  }
  m$t <- {{letra}}(m${{nombre}}, m${{ancho}}, m${{alto}})
  m1 <- m[m$t > 0, ]
  m2 <- m1[m1${{alto}} > 2.3 * m1$t + 8 & 0.42 * nchar(m1$v) * m1$t < m1${{ancho}} - 8, ]
  p <- ggplot(m) +
    geom_rect(aes(xmin = x, xmax = x + {{ancho}}, ymin = y, ymax = y + {{alto}}, fill = c), colour = "#0b0b0b", linewidth = 0.25 * k) +
    geom_text(aes(x + 5, y + 5, label = {{nombre}}, size = 0.123 * k * t, colour = {{tinta}}(c)), m1, hjust = 0, vjust = 1, fontface = "bold") +
    geom_text(aes(x + 5, y + 9 + 1.05 * t, label = v, size = 0.123 * k * pmax(0.62 * t, 11), colour = {{tinta}}(c)), m2, hjust = 0, vjust = 1) +
    scale_fill_identity() + scale_colour_identity() + scale_size_identity() +
    scale_y_reverse() + coord_equal(xlim = c(0, {{ANCHO}}), ylim = c({{ALTO}}, 0), expand = FALSE) +
    theme_void() +
    theme(plot.background = element_rect(fill = "#0b0b0b", colour = NA), plot.title = element_text(colour = "#f2f2f2", size = 9),
          plot.margin = margin(3, 3, 3, 3))
  if (k < 1) return(p)
  n <- {{mapa}}[{{mapa}}${{nivel}} != "{{codigo}}" & {{mapa}}${{ancho}} > 40, ]
  n$s <- n${{nivel}} == "{{sector}}"
  n${{texto}} <- ifelse(n$s, sprintf("%s %.0f%%", n${{nombre}}, n${{peso}}), n${{nombre}})
  n$t <- ifelse(n$s, 14.5, 10)
  n <- n[nchar(n${{texto}}) <= floor(n${{ancho}} / (0.56 * n$t)), ]
  p + geom_text(aes(x + 4, y + ifelse(s, 11, 7), label = {{texto}}, size = 0.123 * t, fontface = ifelse(s, "bold", "plain"),
                    colour = ifelse(s, "#ffffff", "#aab2bc")), n, hjust = 0)
}

## ---- r-pasos ----
{{negro}} <- theme(plot.background = element_rect(fill = "#0b0b0b", colour = NA))
{{capa}} <- function({{cual}}, {{titulo}}) {
  ggplot({{mapa}}[{{mapa}}${{nivel}} == {{cual}}, ]) +
    geom_rect(aes(xmin = x, xmax = x + {{ancho}}, ymin = y, ymax = y + {{alto}}), fill = "#3a4150", colour = "#0b0b0b", linewidth = 0.25) +
    scale_y_reverse() + coord_equal(expand = FALSE) + labs(title = {{titulo}}) + theme_void() + {{negro}} +
    theme(plot.title = element_text(colour = "#f2f2f2", size = 9), plot.margin = margin(3, 3, 3, 3))
}
({{capa}}("{{sector}}", "{{s1}}") + {{capa}}("{{industria}}", "{{s2}}")) /
  ({{capa}}("{{codigo}}", "{{s3}}") + ({{dibujar}}("{{q1}}", 0.45) + labs(title = "{{s4}}"))) +
  plot_annotation(theme = {{negro}})

## ---- r-guardar1 ----
ggsave("{{out}}/{{f}}-pasos-r.png", width = 7, height = 4.9, dpi = 200, bg = "#0b0b0b")

## ---- r-peso ----
{{rotulos}} <- theme(plot.title = element_text(colour = "#ffb000", face = "bold", size = 12.5, margin = margin(2, 0, 3, 0)),
                 plot.subtitle = element_text(colour = "#b8b8b8", size = 8.4, margin = margin(0, 0, 4, 0)),
                 plot.caption = element_text(colour = "#b8b8b8", size = 7.4, hjust = 0, margin = margin(4, 0, 0, 0)))
{{dibujar}}("{{peso}}") + labs(title = "{{t_peso}}", subtitle = "{{b_peso}}", caption = "{{n_peso}}") + {{rotulos}}

## ---- r-guardar2 ----
ggsave("{{out}}/{{f}}-peso-r.png", width = 7, height = 5.05, dpi = 200, bg = "#0b0b0b")

## ---- r-final ----
{{dibujar}}("{{q1}}") + labs(title = "{{t_final}}", subtitle = "{{b_final}}", caption = "{{n_final}}") + {{rotulos}}

## ---- r-guardar3 ----
ggsave("{{out}}/{{f}}-final-r.png", width = 7, height = 5.05, dpi = 200, bg = "#0b0b0b")

## ---- r-horizontes ----
{{suben}} <- sapply({{bolsa}}[{{plazos}}[-1]], function(r) mean(r > 0, na.rm = TRUE))
{{paneles}} <- lapply({{plazos}}[-1], function(p) {{dibujar}}(p, 0.45) + labs(title = sprintf("%s: {{suben}} %.0f%%", p, 100 * {{suben}}[p])))
rbind(n = colSums(!is.na({{bolsa}}[{{plazos}}[-1]])), {{suben}} = round(100 * {{suben}}),
      {{mediana}} = round(sapply({{bolsa}}[{{plazos}}[-1]], median, na.rm = TRUE), 1))
wrap_plots({{paneles}}, ncol = 2) +
  plot_annotation(title = "{{t_hor}}", subtitle = "{{b_hor}}", caption = "{{n_hor}}", theme = {{negro}} + {{rotulos}})

## ---- r-guardar4 ----
ggsave("{{out}}/{{f}}-horizontes-r.png", width = 7, height = 5.1, dpi = 200, bg = "#0b0b0b")
