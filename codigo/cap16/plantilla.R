## ---- r-datos ----
library(ggplot2)
library(patchwork)

{{tasas}} <- read.csv("{{csv}}")
{{plazos}} <- c(1, 3, 6, 12, 24, 36, 48, 60, 120)
{{Y}} <- as.matrix({{tasas}}[, -1])
{{tasas}}[c(170, 209, 240), ]

## ---- r-crudo ----
{{largo}} <- data.frame({{mes}} = rep(1:240, 9), {{plazo}} = rep({{plazos}}, each = 240), {{tasa}} = c({{Y}}))
ggplot({{largo}}, aes({{mes}}, {{tasa}}, colour = factor({{plazo}}))) +
  geom_line() +
  labs(title = "{{t_crudo}}", subtitle = "{{s_crudo}}", caption = "{{n_sim}}", x = "{{mes}}", y = NULL, colour = "{{leyenda}}") +
  theme_minimal(base_size = 11) +
  theme(panel.grid.minor = element_blank(), plot.title.position = "plot", plot.caption.position = "plot",
        plot.title = element_text(face = "bold"), plot.subtitle = element_text(colour = "#666666", size = 9),
        plot.caption = element_text(colour = "#666666", hjust = 0))

## ---- r-guardar0 ----
ggsave("{{out}}/{{f}}-crudo-r.png", width = 7, height = 3.8, dpi = 200, bg = "white")

## ---- r-eje ----
{{un_mes}} <- data.frame({{plazo}} = {{plazos}}, {{tasa}} = {{Y}}[170, ])
{{limpio}} <- theme_minimal(base_size = 10) +
  theme(panel.grid.minor = element_blank(), plot.title.position = "plot", plot.title = element_text(size = 10))
{{panel}} <- function(x, {{titulo}}) {
  ggplot({{un_mes}}, aes(x, {{tasa}}, group = 1)) +
    geom_line(colour = "#257de0") + geom_point(colour = "#257de0", size = 2) +
    ylim(0, 4) + labs(title = {{titulo}}, x = "{{eje_plazo}}", y = NULL) + {{limpio}}
}
({{panel}}(factor({{plazos}}), "{{t_cat}}") + {{panel}}({{plazos}}, "{{t_num}}")) +
  plot_annotation(
    title = "{{t_eje}}", subtitle = "{{s_eje}}", caption = "{{n_sim}}",
    theme = theme(plot.title = element_text(face = "bold"), plot.subtitle = element_text(colour = "#666666", size = 9),
                  plot.caption = element_text(colour = "#666666", hjust = 0)))

## ---- r-guardar1 ----
ggsave("{{out}}/{{f}}-eje-r.png", width = 7, height = 3.6, dpi = 200, bg = "white")

## ---- r-cargas ----
lambda <- 0.0609
{{cargas}} <- function({{plazo}}) {
  x <- lambda * {{plazo}}
  s <- (1 - exp(-x)) / x
  cbind({{nivel}} = 1, {{pendiente}} = s, {{curvatura}} = s - exp(-x))
}
round({{cargas}}(c(1, 30, 120)), 2)

## ---- r-piezas ----
m <- 1:120
{{piezas}} <- data.frame({{plazo}} = rep(m, 3), {{peso}} = c({{cargas}}(m)),
                     {{pieza}} = rep(c("{{p1}}", "{{p2}}", "{{p3}}"), each = 120))
{{fin}} <- subset({{piezas}}, {{plazo}} == 120)
ggplot({{piezas}}, aes({{plazo}}, {{peso}}, colour = {{pieza}})) +
  geom_line(linewidth = 1) +
  geom_text(aes(label = {{pieza}}), {{fin}}, hjust = 0, nudge_x = 2, nudge_y = c(0, 0.05, -0.05), size = 3.5) +
  scale_colour_manual(values = c("{{p1}}" = "#191919", "{{p2}}" = "#257de0", "{{p3}}" = "#b84a10"), guide = "none") +
  scale_x_continuous(breaks = c(1, 12, 30, 60, 120)) +
  coord_cartesian(xlim = c(0, 140), ylim = c(0, 1.05)) +
  labs(title = "{{t_piezas}}", subtitle = "{{s_piezas}}", x = "{{eje_plazo}}", y = NULL) +
  theme_minimal(base_size = 11) +
  theme(panel.grid.minor = element_blank(), plot.title.position = "plot",
        plot.title = element_text(face = "bold"), plot.subtitle = element_text(colour = "#666666", size = 9))

## ---- r-guardar2 ----
ggsave("{{out}}/{{f}}-piezas-r.png", width = 7, height = 3.4, dpi = 200, bg = "white")

## ---- r-ajuste ----
{{X}} <- {{cargas}}({{plazos}})
{{betas}} <- t(solve(t({{X}}) %*% {{X}}, t({{X}}) %*% t({{Y}})))  # {{c_mco}}
round({{betas}}[c(170, 209, 240), ], 2)

{{error}} <- {{Y}} - {{betas}} %*% t({{X}})
round(c({{medio}} = mean(abs({{error}})), {{maximo}} = max(abs({{error}}))), 3)

## ---- r-forward ----
{{adelante}} <- function(beta, m) {  # {{c_fwd}}
  x <- lambda * m
  beta[1] + beta[2] * exp(-x) + beta[3] * x * exp(-x)
}
{{spline}} <- splinefun({{plazos}}, {{Y}}[240, ], method = "natural")

{{hoy}} <- rbind(
  data.frame({{plazo}} = m, {{tasa}} = {{spline}}(m), {{panel}} = "{{f1}}", {{modelo}} = "{{m1}}"),
  data.frame({{plazo}} = m, {{tasa}} = {{cargas}}(m) %*% {{betas}}[240, ], {{panel}} = "{{f1}}", {{modelo}} = "{{m2}}"),
  data.frame({{plazo}} = m, {{tasa}} = {{spline}}(m) + m * {{spline}}(m, deriv = 1), {{panel}} = "{{f2}}", {{modelo}} = "{{m1}}"),
  data.frame({{plazo}} = m, {{tasa}} = {{adelante}}({{betas}}[240, ], m), {{panel}} = "{{f2}}", {{modelo}} = "{{m2}}"))
{{hoy}}${{panel}} <- factor({{hoy}}${{panel}}, unique({{hoy}}${{panel}}))
{{puntos}} <- data.frame({{plazo}} = {{plazos}}, {{tasa}} = {{Y}}[240, ], {{panel}} = {{hoy}}${{panel}}[1])
aggregate({{tasa}} ~ {{modelo}} + {{panel}}, {{hoy}}, function(v) round(range(v), 2))

ggplot({{hoy}}, aes({{plazo}}, {{tasa}})) +
  geom_line(aes(colour = {{modelo}}), linewidth = 0.9) +
  geom_point(data = {{puntos}}, size = 1.8) +
  facet_wrap(~{{panel}}) +
  scale_colour_manual(values = c("{{m1}}" = "#f47230", "{{m2}}" = "#257de0"), name = NULL) +
  scale_x_continuous(breaks = c(1, 24, 60, 120)) +
  labs(title = "{{t_fwd}}", subtitle = "{{s_fwd}}", caption = "{{n_sim}}", x = "{{eje_plazo}}", y = NULL) +
  theme_minimal(base_size = 11) +
  theme(panel.grid.minor = element_blank(), legend.position = "top", legend.justification = "left",
        plot.title.position = "plot", plot.caption.position = "plot", strip.text = element_text(hjust = 0),
        plot.title = element_text(face = "bold"), plot.subtitle = element_text(colour = "#666666", size = 9),
        plot.caption = element_text(colour = "#666666", hjust = 0))

## ---- r-guardar3 ----
ggsave("{{out}}/{{f}}-forward-r.png", width = 7, height = 4, dpi = 200, bg = "white")

## ---- r-titulo ----
{{diferencia}} <- {{Y}}[, 9] - {{Y}}[, 1]  # {{c_dif}}
{{tramos}} <- rle({{diferencia}} < 0)
{{fin}} <- cumsum({{tramos}}$lengths)
data.frame({{inicio}} = {{fin}} - {{tramos}}$lengths + 1, {{fin}} = {{fin}}, {{meses}} = {{tramos}}$lengths)[{{tramos}}$values, ]
c(which.min({{diferencia}}), round(min({{diferencia}}), 2), {{diferencia}}[240])

## ---- r-final ----
{{oscuro}} <- theme_minimal(base_size = 9.5) +
  theme(plot.background = element_rect(fill = "#0b0d11", colour = NA), panel.grid.minor = element_blank(),
        panel.grid.major = element_line(colour = "#22262e", linewidth = 0.3), axis.text = element_text(colour = "#b8b8b8"),
        axis.title = element_text(colour = "#b8b8b8", size = 8), plot.title = element_text(colour = "#f2f2f2", size = 9.5),
        plot.title.position = "plot")
{{tres}} <- c(170, 209, 240)
{{colores}} <- c("#4fa8ff", "#f2f2f2", "#ffb000")
{{curvas}} <- do.call(rbind, lapply(1:3, function(i) data.frame(
  {{plazo}} = m, {{tasa}} = {{cargas}}(m) %*% {{betas}}[{{tres}}[i], ], fwd = {{adelante}}({{betas}}[{{tres}}[i], ], m), {{color}} = {{colores}}[i])))
{{puntos}} <- data.frame({{plazo}} = rep({{plazos}}, each = 3), {{tasa}} = c({{Y}}[{{tres}}, ]), {{color}} = {{colores}})
{{notas}} <- data.frame({{plazo}} = c(47, 14, 121), {{tasa}} = c(1.9, 8.6, 6.1), h = c(0, 0, 1),
                    {{texto}} = c("{{c170}}", "{{c209}}", "{{c240}}"), {{color}} = {{colores}})
{{eje_x}} <- scale_x_continuous(breaks = c(1, 24, 60, 120))

{{arriba1}} <- ggplot({{curvas}}, aes({{plazo}}, {{tasa}}, colour = {{color}})) +
  geom_line(linewidth = 0.9) + geom_point(data = {{puntos}}, size = 1.5) +
  geom_text(aes(label = {{texto}}, hjust = h), {{notas}}, size = 2.9) +
  scale_colour_identity() + {{eje_x}} + ylim(0, 9.6) +
  labs(title = "{{h1}}", x = "{{eje_plazo}}", y = NULL) + {{oscuro}}
{{arriba2}} <- ggplot({{curvas}}, aes({{plazo}}, fwd, colour = {{color}})) +
  geom_line(linewidth = 0.9) + scale_colour_identity() + {{eje_x}} + ylim(0, 9.6) +
  labs(title = "{{h2}}", x = "{{eje_plazo_f}}", y = NULL) + {{oscuro}}

{{mapa}} <- data.frame({{mes}} = rep(1:240, 120), {{plazo}} = rep(m, each = 240), {{tasa}} = c({{betas}} %*% t({{cargas}}(m))))
{{reves}} <- data.frame({{mes}} = which({{diferencia}} < 0))
{{abajo}} <- ggplot({{mapa}}, aes({{mes}}, {{plazo}})) +
  geom_raster(aes(fill = {{tasa}})) +
  geom_tile(aes(y = -7), {{reves}}, height = 8, width = 1.1, fill = "#f2f2f2") +
  annotate("segment", x = {{tres}}, xend = {{tres}}, y = -11, yend = 120, colour = {{colores}}, linetype = "dotted", linewidth = 0.5) +
  annotate("text", x = 23, y = -7, label = "{{al_reves}}", hjust = 1, size = 2.6, colour = "#f2f2f2") +
  annotate("text", x = {{tres}}, y = 126, label = {{tres}}, size = 2.6, colour = {{colores}}) +
  scale_fill_gradientn(colours = c("#15171c", "#5c3700", "#a86500", "#ffb000", "#fff3cf"), name = "%") +
  scale_x_continuous(breaks = seq(0, 240, 60), expand = c(0.02, 0)) + scale_y_continuous(breaks = c(1, 24, 60, 120)) +
  labs(title = "{{h3}}", x = "{{mes}}", y = NULL) + {{oscuro}} +
  theme(panel.grid.major = element_blank(), legend.key.width = unit(2.5, "mm"), legend.key.height = unit(6, "mm"),
        legend.text = element_text(colour = "#b8b8b8"), legend.title = element_text(colour = "#b8b8b8"))

(({{arriba1}} + {{arriba2}}) / {{abajo}}) +
  plot_annotation(
    title = "{{t_final}}", subtitle = "{{s_final}}", caption = "{{n_final}}",
    theme = theme(plot.background = element_rect(fill = "#0b0d11", colour = NA),
                  plot.title = element_text(colour = "#ffb000", face = "bold", size = 12.5),
                  plot.subtitle = element_text(colour = "#b8b8b8", size = 8.6),
                  plot.caption = element_text(colour = "#b8b8b8", size = 7.6, hjust = 0)))

## ---- r-guardar4 ----
ggsave("{{out}}/{{f}}-final-r.png", width = 7, height = 6.4, dpi = 200, bg = "#0b0d11")
