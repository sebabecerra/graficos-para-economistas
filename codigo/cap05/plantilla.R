## ---- r-datos ----
{{bajar}} <- function(url, {{carpeta}}, {{hoy}} = Sys.Date()) {
  {{destino}} <- file.path({{carpeta}}, paste0("fsi_", {{hoy}}, ".csv"))
  if (!file.exists({{destino}})) download.file(url, {{destino}}, quiet = TRUE, mode = "wb")
  {{destino}}
}

url <- "https://www.financialresearch.gov/financial-stress-index/data/fsi.csv"
{{archivo}} <- {{bajar}}(url, "{{dir}}", as.Date("2026-12-29"))  # {{c_hoy}}
fsi <- read.csv({{archivo}}, check.names = FALSE)
fsi$Date <- as.Date(fsi$Date)
tail(fsi[, 1:7], 3)

## ---- r-primero ----
plot(fsi$Date, fsi[["OFR FSI"]], type = "l")

## ---- r-guardar1 ----
png("img/{{f}}-primero-r.png", width = 1200, height = 680, res = 200)
par(mar = c(3, 4, 1, 1))
plot(fsi$Date, fsi[["OFR FSI"]], type = "l")
invisible(dev.off())

## ---- r-revisar ----
{{revisar}} <- function(d, {{bajado}}) {
  {{partes}} <- rowSums(d[c("Credit", "Equity valuation", "Safe assets", "Funding", "Volatility")])
  {{pruebas}} <- c(
    "{{q1}}" = !anyNA(d),
    "{{q2}}" = !is.unsorted(d$Date, strictly = TRUE),
    "{{q3}}" = as.numeric({{bajado}} - max(d$Date)) <= 10,
    "{{q4}}" = max(abs({{partes}} - d[["OFR FSI"]])) < 0.01)
  if (!all({{pruebas}})) stop("{{e_rev}}: ", names({{pruebas}})[!{{pruebas}}][1])
  {{pruebas}}
}
{{revisar}}(fsi, as.Date("2026-12-29"))

## ---- r-comparar ----
library(ggplot2)
{{limpio}} <- theme_minimal(base_size = 11) +
  theme(panel.grid.minor = element_blank(), panel.grid.major.x = element_blank(),
        axis.title = element_blank(), plot.title.position = "plot",
        plot.title = element_text(face = "bold"), plot.caption.position = "plot",
        plot.subtitle = element_text(colour = "#666666"),
        plot.caption = element_text(colour = "#666666", hjust = 0))

{{ventas}} <- read.csv("{{csv2}}")
{{ventas}}${{fecha}} <- as.Date({{ventas}}${{fecha}})
{{cambio}} <- function(x) 100 * (x / c(NA, head(x, -1)) - 1)
{{rev}} <- data.frame({{fecha}} = {{ventas}}${{fecha}}, {{antes}} = {{cambio}}({{ventas}}$v2023),
                  {{ahora}} = {{cambio}}({{ventas}}$v2026))
{{rev}} <- tail({{rev}}, 14)
print(tail({{rev}}, 3), digits = 2, row.names = FALSE)

p2 <- ggplot({{rev}}, aes({{fecha}})) +
  geom_hline(yintercept = 0, colour = "#666666") +
  geom_segment(aes(xend = {{fecha}}, y = {{antes}}, yend = {{ahora}}), colour = "#d5d9de", linewidth = 2) +
  geom_point(aes(y = {{antes}}), colour = "#a3a9b0", size = 3) +
  geom_point(aes(y = {{ahora}}), colour = "#f47230", size = 3) +
  annotate("text", x = as.Date("2023-08-22"), y = 0.7, label = "{{a_antes}}", hjust = 1, colour = "#555b62", size = 3.4) +
  annotate("text", x = as.Date("2023-09-01"), y = 3.3, label = "{{a_ahora}}", size = 3.4) +
  scale_y_continuous(limits = c(-5, 3.5), breaks = seq(-4, 2, 2)) +
  scale_x_date(breaks = {{rev}}${{fecha}}[c(1, 5, 9, 14)], labels = c({{ejex}}), expand = expansion(add = 35)) +
  labs(title = "{{t_rev}}", subtitle = "{{s_rev}}", caption = "{{n_rev}}") + {{limpio}}
p2

## ---- r-guardar2 ----
ggsave("img/{{f}}-comparar-r.png", p2, width = 7, height = 4, dpi = 200, bg = "white")

## ---- r-paginas ----
{{banco_mundial}} <- function({{indicador}}, {{pais}}, {{base}} = "https://api.worldbank.org/v2") {
  {{pagina}} <- 1
  {{todo}} <- list()
  repeat {
    r <- jsonlite::fromJSON(sprintf("%s/country/%s/indicator/%s?format=json&per_page=100&page=%d",
                                    {{base}}, {{pais}}, {{indicador}}, {{pagina}}))
    {{todo}}[[{{pagina}}]] <- r[[2]][c("date", "value")]
    if ({{pagina}} >= r[[1]]$pages) break  # {{c_pag}}
    {{pagina}} <- {{pagina}} + 1
  }
  d <- do.call(rbind, {{todo}})
  data.frame({{anio}} = as.integer(d$date), {{valor}} = d$value)
}

## ---- r-final ----
{{actualizar}} <- function(d, {{bajado}}) {
  {{ultimo}} <- tail(d, 1)
  v <- {{ultimo}}[["OFR FSI"]]
  {{titulo}} <- if (v < 0) "{{t_bajo}}" else "{{t_alto}}"
  {{hitos}} <- d[d$Date %in% as.Date(c("2008-10-10", "2020-03-19")), ]
  {{hitos}}${{texto}} <- c("{{h1}}", "{{h2}}")
  ggplot(d, aes(Date, `OFR FSI`)) +
    geom_hline(yintercept = 0, colour = "#666666") +
    geom_line(colour = "#257de0", linewidth = 0.5) +
    geom_point(data = {{ultimo}}, colour = "#f47230", size = 2.5) +
    geom_text(data = {{hitos}}, aes(label = {{texto}}), hjust = -0.06, vjust = 0.6, size = 3.5) +
    annotate("text", x = {{ultimo}}$Date, y = v, vjust = 2.4, hjust = 0.8, fontface = "bold",
             size = 3.6, label = {{num1}}(v)) +
    scale_y_continuous(limits = c(-8, 31), breaks = seq(0, 30, 10)) +
    labs(title = {{titulo}}, subtitle = "{{s_final}}",
         caption = paste0("{{n1}}", ({{fmt_r}})(max(d$Date)), "{{n2}}", ({{fmt_r}})({{bajado}}), ".")) +
    {{limpio}}
}
p3 <- {{actualizar}}(fsi, as.Date("2026-12-29"))
p3

## ---- r-guardar3 ----
ggsave("img/{{f}}-final-r.png", p3, width = 7, height = 4.2, dpi = 200, bg = "white")
