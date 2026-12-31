# Datos: fuentes, condiciones y cambios / Data: sources, terms and changes

| Archivo / File | Fuente / Source | Condiciones / Terms | Cambios / Changes |
|:--|:--|:--|:--|
| `ingresos_2025.csv`, `income_2025.csv` | INE, Encuesta Suplementaria de Ingresos 2025 | [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.es) | Siete columnas de personas ocupadas, con nombres y categorías simplificados |
| `ventas_supermercados.csv`, `supermarket_sales.csv`, `ventas_dos_versiones.csv`, `sales_two_vintages.csv` | INE, Índice de Ventas de Supermercados | CC BY-SA 4.0 | Selección de columnas y formato |
| `ipc_chile.csv`, `cpi_chile.csv` | INE, Índice de Precios al Consumidor, boletines y notas de prensa | CC BY-SA 4.0 | Cifras transcritas a una tabla |
| `monedas_petroleo.csv`, `currencies_oil.csv` | Reserva Federal, H.10, y EIA, Brent, desde [datasets/exchange-rates](https://github.com/datasets/exchange-rates) y [datasets/oil-prices](https://github.com/datasets/oil-prices) | PDDL (dominio público) | Solo los días con dato en las nueve series |
| `brent.csv`, `brent_price.csv` | EIA, desde datasets/oil-prices | PDDL | Selección de fechas |
| `estrechos.csv`, `chokepoints.csv` | EIA, World Oil Transit Chokepoints | Información pública de EE. UU. / US government information | Cifras transcritas y coordenadas aproximadas |
| `flujos_estrechos.csv`, `strait_flows.csv` | EIA, World Oil Transit Chokepoints, planilla de datos | Información pública de EE. UU. / US government information | Crudo y condensado por estrecho, origen y destino, 1er semestre de 2025 |
| `precios_diarios.csv`, `daily_prices.csv` | EIA (Brent y WTI) y Reserva Federal, H.10 (real y yen), desde datasets/oil-prices y datasets/exchange-rates | PDDL (dominio público) | Cuatro series diarias desde diciembre de 1987 |
| `tasa_simulada.csv`, `policy_rate_simulated.csv`, `ipc_simulado.csv`, `cpi_simulated.csv`, `indice_mensual.csv`, `monthly_index.csv`, `incertidumbre.csv`, `uncertainty.csv`, `incertidumbre_paises.csv`, `uncertainty_countries.csv`, `actividad.csv`, `activity.csv`, `bolsa.csv`, `market.csv`, `activos_simulados.csv`, `simulated_assets.csv`, `red_fondos.csv`, `red_inversiones.csv`, `fund_nodes.csv`, `fund_edges.csv`, `empresas.csv`, `firms.csv`, `tasas.csv`, `yields.csv` | **Simulados / Simulated**, `simular.py` | Del libro / The book's | Nombres, fechas y valores inventados. No describen a ningún país, banco, fondo ni empresa / Invented; they describe no real country, bank, fund or firm |
| `fsi_2026-12-29.csv` | Office of Financial Research, OFR Financial Stress Index | Publicación de una oficina del gobierno de EE. UU. / US government publication | Sin cambios / None |
| `co2_pib.csv`, `co2_gdp.csv` | Our World in Data, con datos de Global Carbon Project y Maddison Project | [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/) | Selección de columnas y países |
| `liga_2026.csv`, `league_2026.csv` | Resultados públicos de la Liga de Primera 2026 | Hechos públicos / Public facts | Tabla armada para el libro |

Los archivos derivados de datos del INE se comparten con la misma licencia, CC BY-SA 4.0. Los cálculos e interpretaciones son del libro y no del INE. No intentes identificar a personas a partir de la encuesta: el INE lo prohíbe.

*Files derived from INE data are shared under the same licence, CC BY-SA 4.0. Calculations and interpretations are the book's, not the INE's. Do not try to identify people from the survey: the INE forbids it.*
