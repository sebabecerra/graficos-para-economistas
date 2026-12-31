# Visualizar la economía / Visualizing the Economy

**Cómo pensar y comunicar con datos económicos.** Aplicaciones reales en R y Python.

***How to Think and Communicate with Economic Data.*** *Real-World Applications in R and Python.*

Sebastián Becerra

Te enseñaron a estimar. Este libro te enseña a mostrar. Cada capítulo parte con un gráfico que no funciona, descubre por qué y lo mejora paso a paso, con código en R y Python y ejercicios. La tercera parte propone siete desafíos con gráficos que parecen imposibles.

*They taught you to estimate. This book teaches you to show. Each chapter starts from a chart that does not work, finds out why and improves it step by step, with code in R and Python, and exercises. The third part sets seven challenges with charts that look impossible.*

**Leer / Read:** https://sebabecerra.github.io/libro/

Son diecinueve capítulos en cuatro partes. Los datos son públicos y reales, salvo los de los capítulos 2, 4, 10, 12, 13, 14, 16, 17 y secciones del 15 y del 18, que son simulados. / *Nineteen chapters in four parts. The data are public and real, except in chapters 2, 4, 10, 12, 13, 14, 16, 17 and sections of chapters 15 and 18, where they are simulated.*

## Usar el código / Using the code

`es/` y `en/` traen el código y los datos de cada capítulo en cada idioma. Ejecuta los archivos desde esa carpeta:

    cd es && Rscript codigo/cap01.R      # o python codigo/cap01.py
    cd en && Rscript code/ch01.R         # or python code/ch01.py

Necesitas R 4.1 o superior (ggplot2, dplyr, tidyr, patchwork, scales, plotly, jsonlite) o Python 3.10 o superior (pandas, numpy, scipy, matplotlib, plotly), en un sistema configurado en UTF-8.

## Armar el libro / Building the book

    python3 construir.py                 # ejecuta todo el código y arma los dos idiomas en sitio/
    python3 construir.py --sin-codigo    # solo el texto, con las figuras que ya existen

Requiere además bookdown y pandoc.

- `texto/`: prefacio y capítulos en español e inglés. `partes.py` dice dónde empieza cada parte.
- `codigo/`: plantillas en R y Python con sus textos en los dos idiomas. `generar.py` escribe y ejecuta las versiones de `es/` y `en/`. `taller.py` arma el proyecto descargable del capítulo 4.
- `datos/`: los datos. `simular.py` genera los simulados, siempre iguales.
- `comun/`: estilo, pestañas, gráficos interactivos y portada.

En el texto, `<<nombre>>` inserta el código y su salida, `[[nombre|leyenda]]` una figura numerada, y `{f:nombre}` o `{t:nombre}` citan una figura o una tabla. Los números del texto están escritos a mano: revísalos si cambian los datos.

## Derechos / Rights

Ver [LICENSE.md](LICENSE.md) y [DATOS.md](DATOS.md).
