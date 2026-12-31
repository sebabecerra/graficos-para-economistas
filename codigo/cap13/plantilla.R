## ---- r-datos ----
library(ggplot2)

{{serie}} <- read.csv("{{csv}}")
summary({{serie}}${{indice}})

## ---- r-crudo ----
{{anios}} <- 0:10 * 365
ggplot({{serie}}, aes({{dia}}, {{indice}})) +
  geom_line(colour = "#257de0", linewidth = 0.2) +
  scale_x_continuous(breaks = {{anios}} + 182, labels = paste("{{anio_n}}", 1:11)) +
  labs(title = "{{t_crudo}}", subtitle = "{{s_crudo}}", caption = "{{n_sim}}", x = NULL, y = NULL) +
  theme_minimal(base_size = 11) +
  theme(panel.grid.minor = element_blank(), panel.grid.major.x = element_blank(),
        axis.text.x = element_text(size = 8), plot.title.position = "plot", plot.caption.position = "plot",
        plot.title = element_text(face = "bold"), plot.subtitle = element_text(colour = "#666666", size = 9),
        plot.caption = element_text(colour = "#666666", hjust = 0))

## ---- r-guardar0 ----
ggsave("{{out}}/{{f}}-crudo-r.png", width = 7, height = 3.2, dpi = 200, bg = "white")

## ---- r-media ----
{{serie}}${{media}} <- as.numeric(stats::filter({{serie}}${{indice}}, rep(1 / 30, 30), sides = 1))
{{serie}}${{centrada}} <- as.numeric(stats::filter({{serie}}${{indice}}, rep(1 / 30, 30), sides = 2))
{{antes}} <- max({{serie}}${{media}}[{{serie}}${{dia}} < 2830], na.rm = TRUE)
{{vuelta}} <- min(subset({{serie}}, {{dia}} > 2850 & {{media}} < {{antes}})${{dia}})
round(c({{antes}}, {{vuelta}}, ({{vuelta}} - 2830) / 365), 2)

## ---- r-ventana ----
z <- subset({{serie}}, {{dia}} >= 2790 & {{dia}} <= 2870)
ggplot(z, aes({{dia}} - 2830)) +
  geom_vline(xintercept = 0, linetype = "dotted") +
  geom_line(aes(y = {{centrada}}), colour = "#f47230", linewidth = 0.9) +
  geom_line(aes(y = {{media}}), colour = "#257de0", linewidth = 0.9) +
  annotate("text", x = 1, y = -0.3, label = "{{v_dia}}", hjust = 0, size = 3, lineheight = 0.95) +
  annotate("text", x = -2, y = 0.6, label = "{{v_c}}", hjust = 1, size = 3.2, colour = "#b84a10", lineheight = 0.95) +
  annotate("text", x = 26, y = 0.4, label = "{{v_t}}", hjust = 0, size = 3.2, colour = "#12519b", lineheight = 0.95) +
  coord_cartesian(xlim = c(-42, 48), ylim = c(-0.4, 1.12)) +
  labs(title = "{{t_ventana}}", subtitle = "{{s_ventana}}", caption = "{{n_sim}}", x = "{{eje_dias}}", y = NULL) +
  theme_minimal(base_size = 11) +
  theme(panel.grid.minor = element_blank(), plot.title.position = "plot", plot.caption.position = "plot",
        plot.title = element_text(face = "bold"), plot.subtitle = element_text(colour = "#666666", size = 9),
        plot.caption = element_text(colour = "#666666", hjust = 0))

## ---- r-guardar1 ----
ggsave("{{out}}/{{f}}-ventana-r.png", width = 7, height = 3.6, dpi = 200, bg = "white")

## ---- r-eventos ----
{{eventos}} <- data.frame(
  {{dia}} = c(95, 840, 960, 1290, 1610, 1900, 2330, 2745, 2830, 2975, 3090, 3230, 3480, 3710),
  {{texto}} = c("{{e1}}", "{{e2}}", "{{e3}}", "{{e4}}", "{{e5}}",
            "{{e6}}", "{{e7}}", "{{e8}}", "{{e9}}", "{{e10}}",
            "{{e11}}", "{{e12}}", "{{e13}}", "{{e14}}"))
{{eventos}}${{valor}} <- sapply({{eventos}}${{dia}}, function(d)
  max({{serie}}${{media}}[{{serie}}${{dia}} >= d & {{serie}}${{dia}} <= d + 45], na.rm = TRUE))
round(setNames({{eventos}}${{valor}}, {{eventos}}${{dia}}), 2)

## ---- r-pisos ----
{{asignar}} <- function({{dia}}, {{ancho}}) {
  {{piso}} <- numeric(length({{dia}}))
  for (i in seq_along({{dia}})[-1]) {
    {{choca}} <- which({{dia}}[seq_len(i - 1)] > {{dia}}[i] - {{ancho}}[i])
    if (length({{choca}}) > 0) {{piso}}[i] <- 1 + max({{piso}}[{{choca}}])
  }
  {{piso}}
}
{{ancho}} <- 36 * sapply(strsplit({{eventos}}${{texto}}, "\n"), function(x) max(nchar(x)))
{{izq}} <- {{eventos}}${{dia}} < 3000
{{eventos}}${{piso}} <- c(
  {{asignar}}({{eventos}}${{dia}}[{{izq}}], {{ancho}}[{{izq}}]),
  rev({{asignar}}(-rev({{eventos}}${{dia}}[!{{izq}}]), rev({{ancho}}[!{{izq}}]))))
{{eventos}}${{piso}}

## ---- r-final ----
{{eventos}}${{altura}} <- 2.5 + 0.42 * {{eventos}}${{piso}}
{{bandas}} <- data.frame({{desde}} = c(2830, 2975), {{hasta}} = c(2975, 3230), {{color}} = c("#5a5f69", "#3a3e46"))

ggplot() +
  geom_rect(aes(xmin = {{desde}}, xmax = {{hasta}}, ymin = -0.6, ymax = 2.2, fill = {{color}}), {{bandas}}, alpha = 0.75) +
  geom_hline(yintercept = 0:2, colour = "white", alpha = c(0.35, 0.1, 0.1), linewidth = 0.3) +
  geom_segment(aes({{dia}}, -0.6, xend = {{dia}}, yend = {{altura}} + 0.15), {{eventos}},
               colour = "#9aa0aa", linetype = "dotted", linewidth = 0.35) +
  geom_line(aes({{dia}}, {{media}}), {{serie}}, colour = "#ffb000", linewidth = 0.65, na.rm = TRUE) +
  geom_segment(aes({{dia}}, {{altura}} + 0.15, xend = {{dia}} + 18, yend = {{valor}} + 0.05), {{eventos}},
               colour = "#d8d8d8", linewidth = 0.3, arrow = arrow(length = unit(1.4, "mm"), type = "closed")) +
  geom_text(aes({{dia}} + ifelse({{izq}}, -12, 12), {{altura}}, label = {{texto}}, hjust = as.numeric({{izq}})), {{eventos}},
            colour = "#f2f2f2", size = 2.65, lineheight = 0.9) +
  scale_fill_identity() +
  scale_x_continuous(breaks = {{anios}} + 182, labels = paste("{{anio_n}}", 1:11)) +
  scale_y_continuous(breaks = 0:2) +
  coord_cartesian(xlim = c(-260, 4120), ylim = c(-0.6, max({{eventos}}${{altura}}) + 0.25), expand = FALSE) +
  labs(title = "{{t_final}}", subtitle = "{{s_final}}", caption = "{{n_final}}") +
  theme_void() +
  theme(plot.background = element_rect(fill = "#0b0d11", colour = NA), plot.margin = margin(12, 10, 10, 10),
        plot.title.position = "plot", plot.caption.position = "plot",
        axis.text = element_text(colour = "#b8b8b8", size = 8, margin = margin(4, 4, 4, 4)),
        plot.title = element_text(colour = "#ffb000", face = "bold", size = 11.6),
        plot.subtitle = element_text(colour = "#b8b8b8", size = 8.3, margin = margin(4, 0, 6, 0)),
        plot.caption = element_text(colour = "#b8b8b8", size = 7.6, hjust = 0))

## ---- r-guardar2 ----
ggsave("{{out}}/{{f}}-final-r.png", width = 7, height = 5.4, dpi = 200, bg = "#0b0d11")

## ---- r-zoom ----
{{cerca}} <- data.frame(  # {{c_cerca}}
  {{dia}} = c(2830, 2925, 2975, 3045, 3090, 3150, 3230, 3265, 3380, 3480),
  x = c(2705, 2790, 2880, 3045, 3175, 3270, 3130, 3385, 3325, 3560),
  y = c(1.35, 1.85, 2.35, 2.45, 2.10, 1.65, 0.32, 1.42, -0.2, 1.22),
  {{texto}} = c("{{z1}}", "{{z2}}", "{{z3}}", "{{z4}}", "{{z5}}", "{{z6}}", "{{z7}}", "{{z8}}", "{{z9}}", "{{z10}}"))
{{cerca}}${{valor}} <- sapply({{cerca}}${{dia}}, function(d) max({{serie}}${{media}}[{{serie}}${{dia}} >= d & {{serie}}${{dia}} <= d + 25]))

{{chocan}} <- function(t) {  # {{c_chocan}}
  w <- 4.7 * sapply(strsplit(t${{texto}}, "\n"), function(l) max(nchar(l)))
  p <- expand.grid(i = seq_along(w), j = seq_along(w))
  p <- p[p$j < p$i, ]
  p[abs(t$x[p$i] - t$x[p$j]) < w[p$i] + w[p$j] & abs(t$y[p$i] - t$y[p$j]) < 0.3, ]
}
round({{cerca}}${{valor}}, 2)
nrow({{chocan}}({{cerca}}))

## ---- r-detalle ----
library(patchwork)

{{limpio}} <- theme_void(base_size = 10) +
  theme(axis.text.x = element_text(colour = "#444444", size = 8, margin = margin(3, 0, 0, 0)),
        plot.title.position = "plot", plot.caption.position = "plot", plot.margin = margin(4, 6, 4, 6),
        plot.title = element_text(face = "bold", size = 12), plot.subtitle = element_text(colour = "#666666", size = 8.6, margin = margin(4, 0, 6, 0)),
        plot.caption = element_text(colour = "#666666", size = 7.6, hjust = 0, margin = margin(6, 0, 0, 0)))
{{arriba}} <- ggplot({{serie}}, aes({{dia}}, {{media}})) +
  annotate("rect", xmin = c(2830, 2975), xmax = c(2975, 3230), ymin = -0.45, ymax = 2.7, fill = c("#d9d9d9", "#bdbdbd")) +
  geom_hline(yintercept = 0, linewidth = 0.4) +
  geom_line(colour = "#ffa500", linewidth = 1.2, na.rm = TRUE) +
  # {{c_flecha}}
  geom_segment(aes(x + 0.12 * ({{dia}} - x), y + ifelse({{valor}} > y, 0.14, -0.14), xend = {{dia}} + 10, yend = {{valor}} + 0.02 * sign(y - {{valor}})), {{cerca}},
               colour = "#333333", linewidth = 0.4, arrow = arrow(length = unit(1.6, "mm"), type = "closed")) +
  geom_text(aes(x, y, label = {{texto}}), {{cerca}}, colour = "#333333", size = 2.7, lineheight = 0.9) +
  annotate("text", x = 2650, y = 0:2, label = 0:2, size = 2.8, colour = "#444444", vjust = -0.4) +
  scale_x_continuous(breaks = {{anios}}[9:10], labels = paste("{{comienza}}", 9:10)) +
  coord_cartesian(xlim = c(2640, 3650), ylim = c(-0.45, 2.7), expand = FALSE) +
  {{limpio}}
{{abajo}} <- ggplot({{serie}}, aes({{dia}}, {{media}})) +
  geom_line(colour = "#ffa500", linewidth = 0.5, na.rm = TRUE) +
  annotate("rect", xmin = c(0, 3650), xmax = c(2640, 4015), ymin = -Inf, ymax = Inf, fill = "#8c8c8c", alpha = 0.35) +  # {{c_velo}}
  scale_x_continuous(breaks = {{anios}} + 182, labels = 1:11, expand = c(0, 0)) +
  {{limpio}}
{{arriba}} / {{abajo}} + plot_layout(heights = c(6, 1)) +
  plot_annotation(title = "{{t_det}}", subtitle = "{{s_det}}", caption = "{{n_det}}", theme = {{limpio}})

## ---- r-guardar3 ----
ggsave("{{out}}/{{f}}-detalle-r.png", width = 7, height = 5.6, dpi = 200, bg = "white")

## ---- r-otras ----
{{otras}} <- read.csv("{{csv2}}")
{{actividad}} <- read.csv("{{csv3}}")
{{actividad}}${{dia}} <- round(({{actividad}}${{mes}} - 0.5) * 365 / 12)  # {{c_mitad}}
{{filtro}} <- function(x) as.numeric(stats::filter(x, rep(1 / 30, 30), sides = 1))
{{serie}}${{estrecha}} <- {{filtro}}({{otras}}${{economia}})
c(range({{actividad}}${{var}}), {{actividad}}${{mes}}[which.min({{actividad}}${{var}})])
round(c(max({{serie}}${{media}}, na.rm = TRUE), max({{serie}}${{estrecha}}, na.rm = TRUE)), 2)

## ---- r-doble ----
{{capa}} <- c("{{l_e}}", "{{l_m}}", "{{l_a}}")
ggplot({{serie}}, aes({{dia}})) +
  geom_hline(yintercept = 0, linewidth = 0.4) +
  geom_line(aes(y = {{estrecha}}, colour = {{capa}}[1]), linewidth = 0.7, na.rm = TRUE) +
  geom_line(aes(y = {{media}}, colour = {{capa}}[2]), linewidth = 0.8, na.rm = TRUE) +
  geom_line(aes(y = {{var}} / 8, colour = {{capa}}[3]), {{actividad}}, linewidth = 0.7) +
  geom_point(aes(y = {{var}} / 8, colour = {{capa}}[3]), {{actividad}}, size = 0.7) +
  scale_colour_manual(values = setNames(c("#1f3fd6", "#ffa500", "#1c7c2c"), {{capa}}), breaks = {{capa}}, name = NULL) +
  scale_y_continuous(limits = c(-3, 3), breaks = -3:3, sec.axis = sec_axis(~ . * 8, breaks = seq(-24, 24, 6))) +  # {{c_ceros}}
  scale_x_continuous(breaks = {{anios}} + 182, labels = paste("{{anio_n}}", 1:11), expand = c(0, 0)) +
  labs(title = "{{t_doble}}", subtitle = "{{s_doble}}", caption = "{{n_sim}}") +
  {{limpio}} +
  theme(axis.text.y = element_text(size = 8, margin = margin(0, 4, 0, 0)), axis.text.y.right = element_text(size = 8, colour = "#1c7c2c", margin = margin(0, 0, 0, 4)),
        legend.position = c(0.17, 0.14), legend.text = element_text(size = 8))

## ---- r-guardar4 ----
ggsave("{{out}}/{{f}}-doble-r.png", width = 7, height = 4.1, dpi = 200, bg = "white")

## ---- r-apilado ----
{{largo}} <- rbind(data.frame({{dia}} = {{serie}}${{dia}}, v = {{serie}}${{media}}, p = "{{l_m}}"),
               data.frame({{dia}} = {{actividad}}${{dia}}, v = {{actividad}}${{var}}, p = "{{l_a2}}"))
{{largo}}$p <- factor({{largo}}$p, c("{{l_m}}", "{{l_a2}}"))
ggplot({{largo}}, aes({{dia}}, v)) +
  annotate("rect", xmin = 2975, xmax = 3230, ymin = -Inf, ymax = Inf, fill = "#dcdcdc") +
  geom_col(aes(fill = v < 0), subset({{largo}}, p == "{{l_a2}}"), width = 24) +
  geom_line(data = subset({{largo}}, p == "{{l_m}}"), colour = "#ffa500", linewidth = 0.8, na.rm = TRUE) +
  geom_hline(yintercept = 0, linewidth = 0.35) +
  facet_wrap(~p, ncol = 1, scales = "free_y") +
  scale_fill_manual(values = c("FALSE" = "#1c7c2c", "TRUE" = "#b3261e"), guide = "none") +
  scale_x_continuous(breaks = {{anios}} + 182, labels = paste("{{anio_n}}", 1:11), expand = c(0, 0)) +
  labs(title = "{{t_api}}", subtitle = "{{s_api}}", caption = "{{n_sim}}") +
  {{limpio}} +
  theme(strip.text = element_text(hjust = 0, size = 9, margin = margin(5, 0, 5, 0)), axis.text.y = element_text(size = 8, margin = margin(0, 4, 0, 0)))

## ---- r-guardar5 ----
ggsave("{{out}}/{{f}}-apilado-r.png", width = 7, height = 4.4, dpi = 200, bg = "white")

## ---- r-paises ----
{{paises}} <- c("{{pais_1}}", "{{pais_2}}", "{{pais_3}}")
round(colMeans({{otras}}[{{paises}}]), 1)
{{base}} <- colMeans({{otras}}[{{otras}}${{dia}} <= 7 * 365, {{paises}}])  # {{c_base}}
{{cien}} <- sapply({{paises}}, function(p) {{filtro}}(100 * {{otras}}[[p]] / {{base}}[[p]]))
rbind(round(apply({{cien}}, 2, max, na.rm = TRUE)), apply({{cien}}, 2, which.max), colSums({{cien}}[2975:4015, ] > 200))

{{largo}} <- data.frame({{dia}} = rep({{otras}}${{dia}}, 3), v = c({{cien}}), p = rep(c("{{lp1}}", "{{lp2}}", "{{lp3}}"), each = nrow({{otras}})))
{{rotulos}} <- data.frame({{dia}} = c({{x1r}}), v = c({{x1v}}), p = c("{{lp1}}", "{{lp2}}", "{{lp3}}"), c = c("#b36b00", "#1f3fd6", "#1c7c2c"))
ggplot({{largo}}, aes({{dia}}, v)) +
  geom_hline(yintercept = 100, colour = "#666666", linetype = "dotted", linewidth = 0.4) +
  geom_line(aes(colour = c("#ffa500", "#1f3fd6", "#1c7c2c")[factor(p)]), linewidth = 0.75, na.rm = TRUE) +
  geom_text(aes(label = p, colour = c), {{rotulos}}, fontface = "bold", hjust = 0, size = 3.2) +
  scale_colour_identity() +
  scale_x_continuous(breaks = {{anios}} + 182, labels = paste("{{anio_n}}", 1:11), expand = c(0, 0)) +
  coord_cartesian(ylim = c(0, 400), expand = FALSE) +
  labs(title = "{{t_pai}}", subtitle = "{{s_pai}}", caption = "{{n_pai}}") +
  {{limpio}} +
  theme(panel.grid.major.y = element_line(colour = "#ececec", linewidth = 0.4), axis.text.y = element_text(size = 8, margin = margin(0, 4, 0, 0)))

## ---- r-guardar6 ----
ggsave("{{out}}/{{f}}-paises-r.png", width = 7, height = 4.2, dpi = 200, bg = "white")
