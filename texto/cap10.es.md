# Inflación, meta y abanico {#inflation-fan}

En noviembre de 1995, el Banco de Inglaterra publicaba su proyección de inflación de una manera que ya era más honesta que la de muchos: una línea hacia el futuro y, alrededor, una banda azul con el error promedio de sus proyecciones pasadas. Aun así no funcionaba. Los lectores se fijaban en la línea, que parecía precisa, y tomaban los bordes de la banda como un máximo y un mínimo. Según el propio banco, lo normal era que la inflación terminara dentro de ella poco más de la mitad de las veces.

En febrero de 1996 cambió el dibujo. En lugar de una banda publicó una mancha que se abre hacia la derecha, más oscura en el centro y más clara en los bordes, donde cada par de tonos agrega un 10% de probabilidad. "Ninguna proyección única", explicaron después sus economistas, "tiene muchas posibilidades de coincidir con el resultado". Con el tiempo se la llamó *fan chart*, gráfico de abanico, y muchos bancos centrales la adoptaron.

En el [capítulo 1](#a-chart-is-an-argument) dejamos pendiente un límite: cómo argumentar sobre un futuro que nadie conoce. El abanico es la mejor respuesta que se ha encontrado, y vamos a construir uno para Chile. Es además el primer capítulo en que trabajamos como lo haría el equipo de una institución. Aquí no basta con que el gráfico se entienda. Va a mirarlo mucha gente que toma decisiones, y cada elección que hagamos tiene que poder explicarse.

## Tres preguntas y una cuarta

Un gráfico de inflación para un informe de política monetaria responde tres preguntas en orden. ¿Cuánto es la inflación hoy? ¿Cuál es la meta? ¿Cuándo se llega? En noviembre de 2026, las respuestas para Chile eran 4,8%, 3% y mediados de 2028, según el Banco Central. El abanico agrega la cuarta pregunta, la que más se olvida: ¿cuánto se puede equivocar esa última respuesta?

Necesitamos dos fuentes. La inflación efectiva sale del Índice de Precios al Consumidor (IPC) que publica cada mes el INE. Reunimos 66 meses, de junio de 2021 a noviembre de 2026, copiados de sus boletines y notas de prensa. Las proyecciones vienen del Informe de Política Monetaria (IPoM) de diciembre de 2026 del Banco Central de Chile, y las más importantes están en la tabla {t:proy}.

| Inflación total (%) | 2025 | 2026 | 2027 | 2028 |
|:--|--:|--:|--:|--:|
| Diciembre, IPoM de septiembre de 2026 | 3,5 | 4,3 | 2,8 | 3,0 |
| Diciembre, IPoM de diciembre de 2026 | 3,5 | 5,0 | 3,6 | 3,0 |
| Promedio del año, IPoM de diciembre de 2026 | 4,2 | 3,9 | 4,3 | 3,2 |

Table: (\#tab:c10proy) Proyecciones de inflación del Banco Central de Chile. El valor de 2025 es efectivo.

Compara las dos primeras filas. En tres meses, la proyección para fines de 2026 subió 0,7 puntos y la de 2027 subió 0,8. No es un descuido del banco. En esos meses llegó información nueva, y una proyección que nunca se mueve es una que no la está usando. Pero un gráfico que muestre solo una línea hacia el futuro promete más de lo que esas dos filas permiten.

## Un derrumbe que no existió

Cargamos la serie del INE.

<<datos>>

Algunas celdas de la columna `indice` vienen vacías en los primeros meses. Los boletines de esa época no traían el nivel del índice en su texto, y dejamos el vacío en vez de inventar un número.

Lo natural sería dibujar la columna que se llama índice.

<<primero>>

[[primero|El nivel del IPC, tal como viene en el archivo.]]

Según la figura {f:primero}, en enero de 2024 los precios cayeron 24% de un mes a otro. No pasó. En el [capítulo 6](#time-series) advertimos sobre los cambios de base, y aquí hay uno. El INE pasó de un índice con 2018 = 100 a otro con 2023 = 100, y la serie volvió a partir cerca de 100. El código corre sin errores y el resultado es falso.

Incluso sin ese accidente, el nivel del índice no contesta nada. A nadie le dice algo que el IPC esté en 114,77. Lo que nos importa es a qué ritmo sube.

## Comparar con el mismo mes

La inflación anual compara cada mes con el mismo mes del año anterior:

$$\pi_t = 100 \left( \frac{IPC_t}{IPC_{t-12}} - 1 \right)$$

En la fórmula, $\pi_t$ es la inflación del mes $t$ e $IPC_{t-12}$ el índice doce meses antes. Es la **variación en doce meses** del capítulo 6, con su misma ventaja, porque marzo se compara con marzo y buena parte de la temporada se cancela. Exige una condición que la fórmula no dice, y es que los dos índices tengan la misma base.

<<doce>>

El primer resultado es el de octubre de 2026, y su 4,5% coincide con el que publicó el INE. El segundo es el de enero de 2024, y su −21,8% divide un índice nuevo por uno antiguo. Para ese mes el INE informó 3,8%, calculado con una serie empalmada. Nosotros usaremos la columna `var_12m`, que trae la cifra oficial de cada mes.

::: {.aviso}
**Revisa siempre la base.** Antes de calcular una variación, mira si la serie cambió de base, de canasta o de método. Un salto enorme que nadie comentó en la prensa casi siempre es un problema de datos.
:::

## La vara con que se mide

Un 4,8% no es alto ni bajo por sí solo. En Chile lo es porque hay una **meta**. El Banco Central se propone que la inflación proyectada a dos años esté en 3%, y agrega en su documento de política monetaria que debería moverse la mayor parte del tiempo entre 2 y 4%.

Las dos cosas van en el gráfico, en gris y detrás de la línea. Son la referencia y no la noticia. Al dibujarlas, el lector deja de mirar un número y empieza a mirar una distancia.

A partir de aquí todos los gráficos del capítulo comparten el mismo estilo: título en negrita con la conclusión, bajada con la unidad, nota con la fuente. En una institución eso no se rehace cada vez. Se guarda en una función que usa todo el equipo.

<<tema>>

Con ella, la segunda versión sale en pocas líneas.

<<meta>>

[[meta|Inflación de Chile y rango en torno a la meta.]]

"IPC, 2021-2026" habría descrito los datos. "La inflación volvió a alejarse de la meta en 2026" dice qué mirar, y la figura {f:meta} permite comprobarlo. Se ve el máximo de 14,1% en agosto de 2022, el largo regreso, unos pocos meses bajo 3% a comienzos de 2026 y el nuevo aumento.

La línea termina en noviembre. Ahora viene la parte difícil.

## ¿Cuánto nos equivocamos?

El ancho de un abanico se puede elegir a ojo, y nadie lo notaría. Es mejor medirlo, con la misma idea que usaba el Banco de Inglaterra. Si queremos saber cuánto se equivoca una proyección a un año, miremos cuánto se equivocaron las anteriores. Tomamos lo que cada IPoM de diciembre proyectaba para el diciembre siguiente y lo comparamos con lo que ocurrió.

<<errores>>

En 2024 la proyección quedó corta por 1,6 puntos. Los otros dos años casi acertó. Para resumir los tres errores en un número usamos la **raíz del error cuadrático medio**, o RMSE por su sigla en inglés: se elevan al cuadrado, se promedian y se saca la raíz. Da 0,94 puntos porcentuales, y se puede leer como el tamaño típico de una equivocación a doce meses.

Este es un buen momento para dudar. Tres errores son muy pocos. Sirven para aprender el método y no para publicar una medida seria. Además, la muestra deja fuera el episodio más difícil. En diciembre de 2021 el IPoM proyectaba una inflación promedio de 5,9% para 2022, y el promedio de las cifras del INE fue 11,6%. Con ese año adentro el abanico sería mucho más ancho. Quien elige la muestra elige el ancho, y en un gráfico institucional esa elección hay que declararla.

También importa contra qué se compara. El INE publicó 3,9% para diciembre de 2023, mientras que el IPoM de un año después muestra 3,4% para ese mismo mes, porque el Banco Central reconstruyó la serie con la canasta nueva y su propio empalme. Es el problema de las revisiones del [capítulo 5](#from-api-to-chart). Con 3,4% el RMSE casi no cambia, 0,93, pero la diferencia debe quedar anotada en alguna parte.

## La línea del centro

El IPoM entrega cierres de año y promedios. Para dibujar una curva mensual hay que completar los meses que faltan, y eso significa agregar supuestos. Usamos los tres cierres publicados y dos ideas tomadas del texto del informe: la inflación sigue en 5% a comienzos de 2027 y llega a 3% en agosto de 2028. Entre esos puntos trazamos rectas.

<<central>>

Lo importante es lo que imprime el código al final. El informe publica también los promedios anuales, que nosotros no usamos para construir la curva, y por eso sirven de examen. El promedio de nuestra trayectoria para 2027 es 4,3%, igual al del IPoM. Para 2028 da 3,175%, que redondeado es el 3,2% publicado. No es la trayectoria del Banco Central, que no la publica mes a mes, pero no contradice nada de lo que publicó.

## Abrir el abanico

Tenemos el centro y el tamaño típico del error. Falta decidir cómo se reparte ese error y cómo crece con el tiempo.

Para lo primero suponemos una distribución normal, la campana conocida, en que los errores chicos son más frecuentes que los grandes y equivocarse hacia arriba es tan probable como hacia abajo. El intervalo que contiene la inflación con probabilidad $p$, para una proyección hecha $h$ meses antes, es

$$\hat{\pi}_h \pm z_p \, \sigma_h, \qquad \sigma_h = 0{,}94 \times \min\left(1, \sqrt{h/12}\right)$$

Aquí $\hat{\pi}_h$ es la línea del centro, $\sigma_h$ el tamaño típico del error a ese plazo y $z_p$ un número que sale de la campana: 1,64 si queremos una probabilidad de 90%.

La parte de la raíz cuadrada dice que la incertidumbre crece con el plazo, rápido al comienzo y más lento después, hasta los doce meses. La razón está en la propia variación anual. La de enero de 2027 incluye diez meses que ya conocemos, así que hay poco que adivinar. Recién a los doce meses todo es proyección. Dejarla constante desde ahí es una simplificación, razonable mientras la política monetaria traiga la inflación de vuelta a la meta.

<<abanico>>

Para diciembre de 2027, el intervalo de 90% va de 2,1 a 5,1%. La proyección central es 3,6%, y sin embargo tanto 2,5 como 4,7% son resultados perfectamente posibles. Eso es lo que la línea sola no decía.

## El gráfico que va en el informe

Las capas se dibujan de atrás hacia adelante, primero la banda más ancha y clara y al final la línea. Usamos un solo color de claro a oscuro, porque las tres bandas muestran la misma variable con distinta probabilidad. Es el segundo trabajo del color, el de la magnitud, que vimos en el [capítulo 2](#how-the-eye-reads).

<<final>>

[[final|Inflación observada, proyección central e intervalos de 33, 66 y 90%.]]

Conocimos la figura {f:final} en el prefacio, y ahora podemos leer cada una de sus decisiones. La línea negra es lo observado y se detiene en noviembre. La azul es la proyección. Los puntos con número son los tres cierres que publicó el Banco Central, y lo demás es nuestro. La nota al pie lo dice con todas sus letras, y en un gráfico institucional esa frase importa tanto como la línea.

El título usa un verbo en condicional: la inflación *volvería* a 3%. No es timidez. Sobre el pasado se afirma, y sobre el futuro se proyecta. Un título que dijera "la inflación volverá a 3% en 2028" borraría de un golpe todo el trabajo de las bandas.

¿Cómo cambia el mensaje si el error típico es mayor? Muévelo y mira la probabilidad de que la inflación siga sobre 4% en diciembre de 2027.

<div class="abanico-vivo"></div>

La línea del centro no se mueve en ningún momento, y aun así la conclusión para quien decide puede ser otra. Con el error que medimos, la probabilidad de seguir sobre 4% es de una en tres. Un analista que solo mirara la línea habría dicho que no iba a pasar.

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
2. Agrega a la tabla de errores un cuarto valor que represente 2022. Con los promedios anuales, el error fue de 5,7 puntos.
    a. Recalcula el RMSE y rehaz el abanico.
    b. ¿Qué le dirías a quien te pide sacar ese año porque "fue excepcional"?
3. Empalma la serie. El índice de diciembre de 2023 es 134,10 con base 2018. El de enero de 2024 es 101,72 con base 2023, y el INE informó una variación mensual de 0,7%.
    a. Construye un índice continuo hacia atrás y calcula la variación en doce meses de 2024.
    b. Compárala con `var_12m`. ¿Por qué no coincide exactamente?
4. Busca el informe de otro banco central que publique un abanico. ¿Qué probabilidad cubre cada banda? ¿Tuviste que buscarlo mucho?

## Para seguir leyendo

El artículo de Britton, Fisher y Whitley (1998) explica el abanico del Banco de Inglaterra desde adentro, incluidas las razones por las que no es simétrico. El documento del Banco Central de Chile sobre su marco de metas de inflación es corto y aclara por qué la meta se define a dos años.

- Banco Central de Chile (2020). [La política monetaria del Banco Central de Chile en el marco de metas de inflación](https://coleccion.bcentral.cl/documents/33528/133301/PoliticaMonetariaBcchMarcoMetasInflacion2020.pdf).
- Britton, E., Fisher, P. y Whitley, J. (1998). [The Inflation Report projections: understanding the fan chart](https://www.bankofengland.co.uk/quarterly-bulletin/1998/q1/the-inflation-report-projections-understanding-the-fan-chart). *Bank of England Quarterly Bulletin*.

**Datos.** INE, [Índice de Precios al Consumidor](https://www.ine.gob.cl/estadisticas/economia/indices-de-precio-e-inflacion/indice-de-precios-al-consumidor), boletines y notas de prensa, 2021 a 2026. Banco Central de Chile, [IPoM de diciembre de 2026](https://www.bcentral.cl/resumen-ipom/-/detalle/resumen-ipom-diciembre-2026), tabla 1, e IPoM de diciembre de [2021](https://www.bcentral.cl/documents/33528/3314166/IPoM_Diciembre_2021.pdf), [2022](https://www.bcentral.cl/documents/33528/3909352/IPoM_Diciembre_2022.pdf), [2023](https://www.bcentral.cl/documents/33528/5031701/IPoM-Diciembre-2023.pdf/20601795-65e0-6869-f27f-727788c8d5c0) y [2024](https://www.bcentral.cl/contenido/-/detalle/informe-de-politica-monetaria-diciembre-2024). Los intervalos y la trayectoria mensual son cálculos del libro.

Código completo: [cap10.R](codigo/cap10.R) y [cap10.py](codigo/cap10.py). Datos: [ipc_chile.csv](datos/ipc_chile.csv).
