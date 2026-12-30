# Visualizar la economía / Visualizing the Economy

**Cómo pensar y comunicar con datos económicos.** Aplicaciones reales en R y Python.

***How to Think and Communicate with Economic Data.*** *Real-World Applications in R and Python.*

Sebastián Becerra

Te enseñaron a estimar. Este libro te enseña a mostrar. Cada capítulo parte con un gráfico que no funciona, descubre por qué y lo mejora paso a paso, con datos reales, código en R y Python y ejercicios.

*They taught you to estimate. This book teaches you to show. Each chapter starts from a chart that does not work, finds out why and improves it step by step, with real data, code in R and Python, and exercises.*

**Leer / Read:** https://sebabecerra.github.io/libro/

Están completos los capítulos 1 a 10. Los otros diez aparecen como ficha. / *Chapters 1 to 10 are complete. The other ten appear as outlines.*

## Usar el código / Using the code

`es/` y `en/` traen el código y los datos de cada capítulo en cada idioma. Ejecuta los archivos desde esa carpeta:

    cd es && Rscript codigo/cap01.R      # o python codigo/cap01.py
    cd en && Rscript code/ch01.R         # or python code/ch01.py

Necesitas R 4.1 o superior (ggplot2, dplyr, tidyr, patchwork, scales, plotly, jsonlite) o Python 3.10 o superior (pandas, numpy, scipy, matplotlib, plotly), en un sistema configurado en UTF-8.

## El dato que falta / The missing file

El Banco Central de Chile pide autorización para distribuir su material, así que la tabla de la tasa de política monetaria del capítulo 4 no está en el repositorio. Cópiala desde el capítulo: `fecha;tpm` en la primera línea y luego 14 filas como `31 Jul 2023;10,25`. Guárdala como `tpm_banco_central.csv` en `datos/` y en `es/datos/`, y con el nombre `policy_rate_raw.csv` en `datos/` y en `en/data/`.

*The Central Bank of Chile requires permission to distribute its material, so the policy rate table from chapter 4 is not included. Copy it from the chapter and save it under those names.*

## Armar el libro / Building the book

    python3 construir.py                 # ejecuta todo el código y arma los dos idiomas en sitio/
    python3 construir.py --sin-codigo    # solo el texto, con las figuras que ya existen

Requiere además bookdown y pandoc.

- `texto/`: prefacio y capítulos en español e inglés, y fichas de los demás (`fichas.py`).
- `codigo/`: plantillas en R y Python con sus textos en los dos idiomas. `generar.py` escribe y ejecuta las versiones de `es/` y `en/`. `taller.py` arma el proyecto descargable del capítulo 4.
- `comun/`: estilo, pestañas, gráficos interactivos y portada.

En el texto, `<<nombre>>` inserta el código y su salida, `[[nombre|leyenda]]` una figura numerada, y `{f:nombre}` o `{t:nombre}` citan una figura o una tabla. Los números del texto están escritos a mano: revísalos si cambian los datos.

## Derechos / Rights

Ver [LICENSE.md](LICENSE.md) y [DATOS.md](DATOS.md).
