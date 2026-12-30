# Inflación, meta y abanico {#inflation-fan}

En noviembre de 1995, el Banco de Inglaterra publicaba su proyección de inflación de una manera que ya era más honesta que la de muchos: una línea hacia el futuro y, alrededor, una banda azul con el error promedio de sus proyecciones pasadas. Aun así no funcionaba. Los lectores se fijaban en la línea, que parecía precisa, y tomaban los bordes de la banda como un máximo y un mínimo. Según el propio banco, lo normal era que la inflación terminara dentro de ella poco más de la mitad de las veces.

En febrero de 1996 cambió el dibujo. En lugar de una banda publicó una mancha que se abre hacia la derecha, más oscura en el centro y más clara en los bordes, donde cada par de tonos agrega un 10% de probabilidad. "Ninguna proyección única", explicaron después sus economistas, "tiene muchas posibilidades de coincidir con el resultado". Con el tiempo se la llamó *fan chart*, gráfico de abanico, y muchos bancos centrales la adoptaron.

En el [capítulo 1](#a-chart-is-an-argument) dejamos pendiente un límite: cómo argumentar sobre un futuro que nadie conoce. El abanico es la mejor respuesta que se ha encontrado, y vamos a construir uno. Es además el primer capítulo en que trabajamos como lo haría el equipo de una institución. Aquí no basta con que el gráfico se entienda. Va a mirarlo mucha gente que toma decisiones, y cada elección que hagamos tiene que poder explicarse.

::: {.aviso}
**Estos datos son simulados.** El país, su inflación y las proyecciones de su banco central son inventados, con valores parecidos a los de un caso real. Ninguna cifra es un dato ni una proyección de Chile o de otro país. El método es el mismo que usarías con los datos verdaderos.
:::

## Tres preguntas y una cuarta

Un gráfico de inflación para un informe de política monetaria responde tres preguntas en orden. ¿Cuánto es la inflación hoy? ¿Cuál es la meta? ¿Cuándo se llega? En noviembre de 2026, las respuestas para nuestro país eran 4,5%, 3% y mediados de 2028, según su banco central. El abanico agrega la cuarta pregunta, la que más se olvida: ¿cuánto se puede equivocar esa última respuesta?

Necesitamos dos fuentes. La inflación efectiva sale de un Índice de Precios al Consumidor (IPC), como el que publica cada mes la oficina de estadísticas de un país. Tenemos 66 meses, de junio de 2021 a noviembre de 2026. Las proyecciones vienen del informe de política monetaria que el banco central publica cada trimestre, y las más importantes están en la tabla {t:proy}.

| Inflación total (%) | 2025 | 2026 | 2027 | 2028 |
|:--|--:|--:|--:|--:|
| Diciembre, informe de septiembre de 2026 | 2,8 | 4,0 | 2,8 | 3,0 |
| Diciembre, informe de diciembre de 2026 | 2,8 | 4,7 | 3,5 | 3,0 |
| Promedio del año, informe de diciembre de 2026 | 4,1 | 3,4 | 4,1 | 3,1 |

Table: (\#tab:c10proy) Proyecciones de inflación de un banco central, datos simulados. El valor de 2025 es efectivo.

Compara las dos primeras filas. En tres meses, la proyección para fines de 2026 subió 0,7 puntos y la de 2027 subió lo mismo. No es un descuido del banco. En esos meses llegó información nueva, y una proyección que nunca se mueve es una que no la está usando. Pero un gráfico que muestre solo una línea hacia el futuro promete más de lo que esas dos filas permiten.

## Un derrumbe que no existió

Cargamos la serie de precios.

<<datos>>

Algunas celdas de la columna `indice` vienen vacías en los primeros meses. Pasa a menudo con las series que se arman juntando publicaciones antiguas, y dejamos el vacío en vez de rellenarlo a ojo.

Lo natural sería dibujar la columna que se llama índice.

<<primero>>

[[primero|El nivel del IPC, tal como viene en el archivo.]]

Según la figura {f:primero}, en enero de 2024 los precios cayeron 23% de un mes a otro. No pasó. En el [capítulo 6](#time-series) advertimos sobre los cambios de base, y aquí hay uno. La oficina de estadísticas pasó de un índice con 2018 = 100 a otro con 2023 = 100, y la serie volvió a partir cerca de 100. El código corre sin errores y el resultado es falso.

Incluso sin ese accidente, el nivel del índice no contesta nada. A nadie le dice algo que el IPC esté en 114,97. Lo que nos importa es a qué ritmo sube.

## Comparar con el mismo mes

La inflación anual compara cada mes con el mismo mes del año anterior:

$$\pi_t = 100 \left( \frac{IPC_t}{IPC_{t-12}} - 1 \right)$$

En la fórmula, $\pi_t$ es la inflación del mes $t$ e $IPC_{t-12}$ el índice doce meses antes. Es la **variación en doce meses** del capítulo 6, con su misma ventaja, porque marzo se compara con marzo y buena parte de la temporada se cancela. Exige una condición que la fórmula no dice, y es que los dos índices tengan la misma base.

<<doce>>

El primer resultado es el de octubre de 2026, y su 4,2% coincide con la cifra oficial de ese mes. El segundo es el de enero de 2024, y su −20,3% divide un índice nuevo por uno antiguo. Para ese mes la cifra oficial es 4,8%, calculada con una serie empalmada. Nosotros usaremos la columna `var_12m`, que trae el valor oficial de cada mes.

::: {.aviso}
**Revisa siempre la base.** Antes de calcular una variación, mira si la serie cambió de base, de canasta o de método. Un salto enorme que nadie comentó en la prensa casi siempre es un problema de datos.
:::

## La vara con que se mide

Un 4,5% no es alto ni bajo por sí solo. Aquí es alto porque hay una **meta**. El banco central se propone que la inflación proyectada a dos años esté en 3%, y espera que se mueva la mayor parte del tiempo entre 2 y 4%. Es un esquema común, y Chile usa uno con esos mismos números.

Las dos cosas van en el gráfico, en gris y detrás de la línea. Son la referencia y no la noticia. Al dibujarlas, el lector deja de mirar un número y empieza a mirar una distancia.

A partir de aquí todos los gráficos del capítulo comparten el mismo estilo: título en negrita con la conclusión, bajada con la unidad, nota con la fuente. En una institución eso no se rehace cada vez. Se guarda en una función que usa todo el equipo.

<<tema>>

Con ella, la segunda versión sale en pocas líneas.

<<meta>>

[[meta|Inflación de un país inventado y rango en torno a la meta.]]

"IPC, 2021-2026" habría descrito los datos. "La inflación volvió a alejarse de la meta en 2026" dice qué mirar, y la figura {f:meta} permite comprobarlo. Se ve el máximo de 11,5% en septiembre de 2022, el largo regreso, seis meses bajo 3% entre diciembre de 2025 y mayo de 2026 y el nuevo aumento.

La línea termina en noviembre. Ahora viene la parte difícil.

## ¿Cuánto nos equivocamos?

El ancho de un abanico se puede elegir a ojo, y nadie lo notaría. Es mejor medirlo, con la misma idea que usaba el Banco de Inglaterra. Si queremos saber cuánto se equivoca una proyección a un año, miremos cuánto se equivocaron las anteriores. Tomamos lo que cada informe de diciembre proyectaba para el diciembre siguiente y lo comparamos con lo que ocurrió.

<<errores>>

En 2024 la proyección quedó corta por 1,3 puntos. Los otros dos años el error fue de menos de un punto. Para resumir los tres errores en un número usamos la **raíz del error cuadrático medio**, o RMSE por su sigla en inglés: se elevan al cuadrado, se promedian y se saca la raíz. Da 0,88 puntos porcentuales, y se puede leer como el tamaño típico de una equivocación a doce meses.

Este es un buen momento para dudar. Tres errores son muy pocos. Sirven para aprender el método y no para publicar una medida seria. Además, la muestra deja fuera el episodio más difícil. En diciembre de 2021 el informe de nuestro banco central proyectaba una inflación promedio de 6,2% para 2022, y el promedio efectivo fue 10,7%. Con ese año adentro el abanico sería mucho más ancho. Quien elige la muestra elige el ancho, y en un gráfico institucional esa elección hay que declararla.

También importa contra qué se compara. Con datos reales, la inflación de un mes puede aparecer con un valor en el boletín original y con otro en un informe de un año después, porque entre medio cambió la canasta y la serie se volvió a calcular. Es el problema de las revisiones del [capítulo 5](#from-api-to-chart). Hay que elegir una de las dos cifras y anotar cuál fue.

## La línea del centro

El informe entrega cierres de año y promedios. Para dibujar una curva mensual hay que completar los meses que faltan, y eso significa agregar supuestos. Usamos los tres cierres publicados y dos ideas que el texto del informe daría: la inflación sigue en 4,7% a comienzos de 2027 y llega a 3% en agosto de 2028. Entre esos puntos trazamos rectas.

<<central>>

Lo importante es lo que imprime el código al final. El informe publica también los promedios anuales, que nosotros no usamos para construir la curva, y por eso sirven de examen. El promedio de nuestra trayectoria para 2027 es 4,1%, igual al de la tabla. Para 2028 el código muestra 3,15%, que sin redondear es 3,146% y con un decimal es el 3,1% publicado. No es la trayectoria del banco central, que rara vez se publica mes a mes, pero no contradice nada de lo que publicó.

## Abrir el abanico

Tenemos el centro y el tamaño típico del error. Falta decidir cómo se reparte ese error y cómo crece con el tiempo.

Para lo primero suponemos una distribución normal, la campana conocida, en que los errores chicos son más frecuentes que los grandes y equivocarse hacia arriba es tan probable como hacia abajo. El intervalo que contiene la inflación con probabilidad $p$, para una proyección hecha $h$ meses antes, es

$$\hat{\pi}_h \pm z_p \, \sigma_h, \qquad \sigma_h = 0{,}88 \times \min\left(1, \sqrt{h/12}\right)$$

Aquí $\hat{\pi}_h$ es la línea del centro, $\sigma_h$ el tamaño típico del error a ese plazo y $z_p$ un número que sale de la campana: 1,64 si queremos una probabilidad de 90%.

La parte de la raíz cuadrada dice que la incertidumbre crece con el plazo, rápido al comienzo y más lento después, hasta los doce meses. La razón está en la propia variación anual. La de enero de 2027 incluye diez meses que ya conocemos, así que hay poco que adivinar. Recién a los doce meses todo es proyección. Dejarla constante desde ahí es una simplificación, razonable mientras la política monetaria traiga la inflación de vuelta a la meta.

<<abanico>>

Para diciembre de 2027, el intervalo de 90% va de 2,05 a 4,95%. La proyección central es 3,5%, y sin embargo tanto 2,5 como 4,5% son resultados perfectamente posibles. Eso es lo que la línea sola no decía.

## El gráfico que va en el informe

Las capas se dibujan de atrás hacia adelante, primero la banda más ancha y clara y al final la línea. Usamos un solo color de claro a oscuro, porque las tres bandas muestran la misma variable con distinta probabilidad. Es el segundo trabajo del color, el de la magnitud, que vimos en el [capítulo 2](#how-the-eye-reads).

<<final>>

[[final|Inflación observada, proyección central e intervalos de 33, 66 y 90%.]]

Conocimos la figura {f:final} en el prefacio, y ahora podemos leer cada una de sus decisiones. La línea negra es lo observado y se detiene en noviembre. La azul es la proyección. Los puntos con número son los tres cierres del informe del banco central, y lo demás es nuestro. La nota al pie lo dice con todas sus letras, y en un gráfico institucional esa frase importa tanto como la línea.

El título usa un verbo en condicional: la inflación *volvería* a 3%. No es timidez. Sobre el pasado se afirma, y sobre el futuro se proyecta. Un título que dijera "la inflación volverá a 3% en 2028" borraría de un golpe todo el trabajo de las bandas.

¿Cómo cambia el mensaje si el error típico es mayor? Muévelo y mira la probabilidad de que la inflación siga sobre 4% en diciembre de 2027.

<div class="abanico-vivo"></div>

La línea del centro no se mueve en ningún momento, y aun así la conclusión para quien decide puede ser otra. Con el error que medimos, la probabilidad de seguir sobre 4% es de casi tres en diez. Un analista que solo mirara la línea habría dicho que no iba a pasar.

## Antes de entregar

- [ ] ¿El título dice la conclusión y se entiende sin leer el informe?
- [ ] ¿Está escrita la unidad: variación en doce meses, no mensual ni acumulada?
- [ ] ¿La serie evita mezclar bases o canastas sin avisar?
- [ ] ¿La meta aparece, con su valor?
- [ ] ¿Se distingue a simple vista el dato observado de la proyección?
- [ ] ¿La nota dice qué probabilidad cubre cada banda y cómo se calculó?
- [ ] ¿Queda claro qué cifras son oficiales y cuáles son propias?
- [ ] ¿Están la fuente y la fecha del último dato?
- [ ] ¿Se lee en blanco y negro?

Aquí termina la segunda parte. Con lo que ya sabes se puede hacer bien casi todo lo que aparece en un informe económico. Quedan los otros, los gráficos que uno ve, admira y cree que no podría hacer: el petróleo que cruza un estrecho dibujado como un río, siglo y medio de bolsa en una sola figura, seiscientos fondos unidos por líneas. La tercera parte son cinco desafíos con ese tipo de gráficos. El primero vuelve a un lugar conocido, el estrecho de Ormuz.

## Ejercicios

1. El abanico del capítulo es simétrico. Supón ahora que los riesgos están al alza.
    a. Usa una desviación 1,5 veces mayor hacia arriba que hacia abajo y vuelve a dibujarlo.
    b. ¿Cambiarías el título? ¿Y la nota?
2. Agrega a la tabla de errores un cuarto valor que represente 2022. Con los promedios anuales, el error fue de 4,5 puntos.
    a. Recalcula el RMSE y rehaz el abanico.
    b. ¿Qué le dirías a quien te pide sacar ese año porque "fue excepcional"?
3. Empalma la serie. El índice de diciembre de 2023 es 133,70 con base 2018. El de enero de 2024 es 102,31 con base 2023, y la variación mensual oficial fue de 0,6%.
    a. Construye un índice continuo hacia atrás y calcula la variación en doce meses de 2024.
    b. Compárala con `var_12m`. ¿Por qué no coincide exactamente?
4. Busca el informe de otro banco central que publique un abanico. ¿Qué probabilidad cubre cada banda? ¿Tuviste que buscarlo mucho?

## Para seguir leyendo

El artículo de Britton, Fisher y Whitley (1998) explica el abanico del Banco de Inglaterra desde adentro, incluidas las razones por las que no es simétrico. El documento del Banco Central de Chile sobre su marco de metas de inflación es corto y aclara por qué la meta se define a dos años.

- Banco Central de Chile (2020). [La política monetaria del Banco Central de Chile en el marco de metas de inflación](https://coleccion.bcentral.cl/documents/33528/133301/PoliticaMonetariaBcchMarcoMetasInflacion2020.pdf).
- Britton, E., Fisher, P. y Whitley, J. (1998). [The Inflation Report projections: understanding the fan chart](https://www.bankofengland.co.uk/quarterly-bulletin/1998/q1/the-inflation-report-projections-understanding-the-fan-chart). *Bank of England Quarterly Bulletin*.

**Datos.** El índice de precios, las proyecciones y los errores son simulados para este libro. La serie mensual se genera con [simular.py](https://github.com/sebabecerra/graficos-para-economistas/blob/main/datos/simular.py). No describen a Chile ni a ningún otro país.

Código completo: [cap10.R](codigo/cap10.R) y [cap10.py](codigo/cap10.py). Datos: [ipc_simulado.csv](datos/ipc_simulado.csv).
