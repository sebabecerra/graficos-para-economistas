## ---- r-datos ----
library(ggplot2)
library(patchwork)

{{todos}} <- read.csv("{{csv}}")
{{paises}} <- subset({{todos}}, {{anio}} == 2022)
nrow({{paises}})
subset({{paises}}, iso %in% c("CHL", "IND", "USA"))

## ---- r-primero ----
p1 <- ggplot({{paises}}, aes({{pib}}, co2_pc)) + geom_point() + geom_smooth(method = "lm")
p1

## ---- r-guardar1 ----
ggsave("img/{{f}}-primero-r.png", p1, width = 6, height = 3.6, dpi = 200, bg = "white")

## ---- r-modelo ----
{{modelo}} <- lm(log(co2_pc) ~ log({{pib}}), {{paises}})
round(c(coef({{modelo}})[2], confint({{modelo}})[2, ], R2 = summary({{modelo}})$r.squared), 2)

## ---- r-circulos ----
{{limpio}} <- theme_minimal(base_size = 11) +
  theme(panel.grid.minor = element_blank(), plot.title.position = "plot",
        plot.title = element_text(face = "bold"), plot.caption.position = "plot",
        axis.title = element_text(colour = "#666666", size = 9.5),
        plot.subtitle = element_text(colour = "#666666"),
        plot.caption = element_text(colour = "#666666", hjust = 0))

{{circulos}} <- subset({{paises}}, iso %in% c("CHL", "BRA", "IND"))
{{circulos}} <- {{circulos}}[order({{circulos}}${{pob}}), ]
k <- {{circulos}}${{pob}} / max({{circulos}}${{pob}})
round(max({{circulos}}${{pob}}) / {{circulos}}${{pob}}, 1)

d <- data.frame({{nombre}} = c("Chile", "{{brasil}}", "{{india}}"), x = c(0.15, 0.75, 2.1),
                {{radio}} = c(k, sqrt(k)), {{regla}} = rep(c("{{c_radio}}", "{{c_area}}"), each = 3))
t <- seq(0, 2 * pi, length.out = 100)
{{curva}} <- do.call(rbind, lapply(1:6, function(i) with(d[i, ], data.frame(
  {{nombre}}, {{regla}}, cx = x + {{radio}} * cos(t), cy = {{radio}} * (1 + sin(t))))))
p2 <- ggplot({{curva}}, aes(cx, cy)) +
  geom_polygon(aes(group = {{nombre}}), fill = "#7bb0ed", colour = "#12519b", linewidth = 0.3) +
  geom_text(data = d, aes(x, -0.15, label = {{nombre}}), size = 3.4) +
  facet_wrap(~ factor({{regla}}, unique(d${{regla}}))) + coord_equal() +
  labs(title = "{{t_circ}}", subtitle = "{{s_circ}}", caption = "{{n_corta}}") + {{limpio}} +
  theme(axis.text = element_blank(), axis.title = element_blank(), panel.grid = element_blank())
p2

## ---- r-guardar2 ----
ggsave("img/{{f}}-circulos-r.png", p2, width = 7, height = 3.8, dpi = 200, bg = "white")

## ---- r-bandas ----
{{curva}} <- data.frame({{pib}} = exp(seq(log(650), log(135000), length.out = 100)))
m <- exp(predict({{modelo}}, {{curva}}, interval = "confidence"))
n <- exp(predict({{modelo}}, {{curva}}, interval = "prediction"))
{{curva}}[c("{{media}}", "{{abajo}}", "{{arriba}}", "{{nuevo_abajo}}", "{{nuevo_arriba}}")] <- cbind(m, n[, -1])
round(exp(predict({{modelo}}, data.frame({{pib}} = 22929), interval = "prediction")), 1)

{{limpiar}} <- list(
  scale_x_log10(breaks = c(1000, 3000, 10000, 30000, 100000),
                labels = function(x) format(x, big.mark = {{sep}}, decimal.mark = "{{coma}}", scientific = FALSE, trim = TRUE)),
  scale_y_log10(breaks = c(0.1, 0.3, 1, 3, 10, 30),
                labels = function(x) sub("[.]", "{{coma}}", format(x, drop0trailing = TRUE, trim = TRUE))),
  labs(x = "{{r_ing}}", y = "{{r_co2}}"), {{limpio}})
p3 <- ggplot({{curva}}, aes({{pib}})) +
  geom_ribbon(aes(ymin = {{nuevo_abajo}}, ymax = {{nuevo_arriba}}), fill = "#e9f2fd") +
  geom_ribbon(aes(ymin = {{abajo}}, ymax = {{arriba}}), fill = "#7bb0ed") +
  geom_point(data = {{paises}}, aes(y = co2_pc), colour = "#666666", size = 0.9) +
  geom_line(aes(y = {{media}}), colour = "#12519b") +
  annotate("text", x = 800, y = c(3.6, 0.028), hjust = 0, size = 3.4, colour = c("#666666", "#12519b"),
           label = c("{{b_pais}}", "{{b_media}}")) +
  annotate("segment", x = 1000, xend = 1000, y = 0.035, yend = 0.15, colour = "#12519b", linewidth = 0.3) +
  labs(title = "{{t_band}}", subtitle = "{{s_band}}", caption = "{{n_corta}}") + {{limpiar}}
p3

## ---- r-guardar3 ----
ggsave("img/{{f}}-bandas-r.png", p3, width = 7, height = 4.6, dpi = 200, bg = "white")

## ---- r-influye ----
{{influye}} <- cooks.distance({{modelo}})
{{paises}}$iso[order(-{{influye}})][1:5]

## ---- r-sendas ----
{{sendas}} <- data.frame(iso = c("USA", "GBR", "SWE", "CHL", "CHN", "IND"),
  {{nombre}} = c("{{eeuu}}", "{{ru}}", "{{suecia}}", "Chile", "{{china}}", "{{india}}"),
  x = c(35000, 26200, 50000, 24500, 13500, 8000), y = c(20.3, 12.3, 3.0, 3.6, 9.8, 1.9),
  h = c(1, 0.5, 0, 0, 1, 0))
d <- merge({{todos}}, {{sendas}}, by = "iso")
d <- d[order(d${{anio}}), ]
p4 <- ggplot(d, aes({{pib}}, co2_pc, group = iso)) +
  geom_path(colour = "#257de0") + geom_point(size = 0.5, colour = "#257de0") +
  geom_point(data = subset(d, {{anio}} == 2022), colour = "#f47230", size = 2.6) +
  geom_text(data = {{sendas}}, aes(x, y, label = {{nombre}}, hjust = h), size = 3.5, fontface = "bold") +
  labs(title = "{{t_send}}", subtitle = "{{s_send}}", caption = "{{n_corta}}") + {{limpiar}}
p4

## ---- r-guardar4 ----
ggsave("img/{{f}}-sendas-r.png", p4, width = 7, height = 4.4, dpi = 200, bg = "white")

## ---- r-final ----
{{rotulos}} <- data.frame(
  iso = c("CHL", "CHN", "IND", "USA", "FRA", "QAT", "ZAF", "CHE", "PRK", "NGA"),
  {{nombre}} = c("Chile", "{{china}}", "{{india}}", "{{eeuu}}", "{{francia}}", "Qatar", "{{sudaf}}", "{{suiza}}",
             "{{norep}}", "Nigeria"),
  x = c(23500, 18900, 7350, 60000, 43000, 122000, 10800, 70000, 1540, 5100),
  y = c(3.2, 19, 4.3, 24, 3.5, 47, 9.4, 3.1, 3, 0.37),
  h = c(0.5, 0.5, 0.5, 0.5, 0.5, 0.8, 0.6, 0.5, 0.5, 0.5))
p5 <- ggplot({{paises}}[order(-{{paises}}${{pob}}), ], aes({{pib}}, co2_pc)) +
  geom_ribbon(data = {{curva}}, aes({{pib}}, ymin = {{abajo}}, ymax = {{arriba}}), fill = "#e3e6ea", inherit.aes = FALSE) +
  geom_line(data = {{curva}}, aes(y = {{media}}), colour = "#666666", linewidth = 0.5) +
  geom_point(aes(size = {{pob}}, fill = iso == "CHL"), shape = 21, colour = "white", alpha = 0.8) +
  geom_text(data = {{rotulos}}, aes(x, y, label = {{nombre}}, hjust = h), size = 3.3,
            fontface = ifelse({{rotulos}}$iso == "CHL", "bold", "plain")) +
  scale_size_area(max_size = 19, guide = "none") +
  scale_fill_manual(values = c("#257de0", "#f47230"), guide = "none") +
  labs(title = "{{t_final}}", subtitle = "{{s_final}}", caption = "{{n_owid}}") + {{limpiar}}
p5

## ---- r-guardar5 ----
ggsave("img/{{f}}-final-r.png", p5, width = 7.2, height = 5.4, dpi = 200, bg = "white")
