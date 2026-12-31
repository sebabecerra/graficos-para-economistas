# El desafío de la serie con episodios {#series-with-episodes}

En octubre de 2019 empezaron en Chile las protestas más grandes en décadas. Cinco meses después llegó la pandemia. ¿Cuánto más incierto se volvió el país, y cuánto duró? No hay una encuesta diaria que lo pregunte. Andrés Sagner y el autor de este libro buscaron la respuesta en Twitter: siguieron cuentas que hablan de economía y midieron, día por día desde 2012, cuánto desacuerdo e incertidumbre había en lo que escribían. La idea adapta la de Baker, Bloom y Davis, que habían hecho algo parecido contando artículos de diarios.

El resultado es una línea. Sola no dice mucho, porque sube y baja como cualquier serie. Se vuelve una historia cuando alguien escribe encima qué estaba pasando en cada salto.

[[final|Un índice de incertidumbre con sus episodios anotados.]]

Es de los gráficos que más se usan para explicar una crisis y de los que más se hacen mal. Este capítulo te desafía a hacerlo bien.

::: {.aviso}
**Estos datos y estos episodios son simulados.** El [gráfico original](https://sebabecerra.github.io/depu/) muestra el índice de Chile con sus hechos reales. Aquí usamos un país inventado, con una serie de forma parecida y episodios de nombre genérico. Así podemos saber con certeza qué causó cada salto, porque lo pusimos nosotros. Con datos reales eso no se sabe, y esa diferencia es la mitad del capítulo.
:::

## Qué lo hace difícil

1. **El dato diario es casi todo ruido.** Hay que suavizarlo sin inventar.
2. **Los hechos vienen amontonados.** Pasan años sin nada que anotar y después cinco cosas en doce meses, justo donde la línea es más interesante.
3. **Cada etiqueta necesita una línea que la una a su punto**, y esas líneas no pueden cruzar otras etiquetas.
4. **Anotar es afirmar.** Un texto junto a un salto dice "esto lo causó", aunque nadie lo haya escrito.

## Inténtalo primero

Mira la figura {f:final} y trata de descubrir la regla con que están puestas las etiquetas. ¿Por qué unas van a la izquierda de su línea y otras a la derecha? ¿Por qué forman un cerro?

<details>
<summary>Pista 1: ¿qué pasaría con todas a la misma altura?</summary>

Se encimarían donde hay muchos hechos juntos. Hay que subir algunas. Pero la línea que baja de una etiqueta alta atraviesa todo lo que tiene debajo.

</details>

<details>
<summary>Pista 2: ¿cómo evitar ese cruce?</summary>

Piensa en banderas, con el texto a un lado del mástil. Si las banderas apuntan a la izquierda y cada una es más alta que la anterior, el mástil de la última pasa por la derecha de todas las demás.

</details>

<details>
<summary>Pista 3: ¿y después de la crisis?</summary>

Lo mismo en un espejo. Las banderas apuntan a la derecha y van bajando. Las dos escaleras se juntan arriba del punto más importante.

</details>

## Primero, sacar el ruido

<<datos>>

<<crudo>>

[[crudo|El índice día por día.]]

En la figura {f:crudo} se adivina que algo pasó en el año 8, y poco más. Hay que promediar varios días. La pregunta es cuáles.

Una **media móvil** de 30 días reemplaza cada dato por el promedio de una ventana. La ventana puede mirar hacia atrás, con los 30 días que terminan hoy, o estar centrada, con unos 15 antes y 15 después. Parece un detalle técnico. Mira lo que ocurre alrededor del día en que empiezan las protestas.

<<media>>

<<ventana>>

[[ventana|Dos medias móviles de los mismos datos.]]

La media centrada empieza a subir más de una semana *antes* de las protestas. Nadie las vio venir. La línea sube porque el promedio de esos días ya incluye los que vienen después. Alguien que mire solo el gráfico podría concluir que el índice predice las crisis, y sería un descubrimiento falso fabricado por la ventana.

Con la media hacia atrás pasa lo contrario. La subida llega tarde, pero nunca usa información que no existía. Para un gráfico que ubica hechos en el tiempo, esa es la honesta. Escribe en el subtítulo cuál usaste.

## Después, decidir qué merece una etiqueta

Aquí está la trampa más común del oficio. Uno mira la línea, ve un salto, busca en la prensa de esa semana y encuentra algo. Siempre se encuentra algo. Con ese método cualquier serie queda llena de explicaciones, incluso una hecha con dados.

El orden correcto es el contrario. **Primero se escribe la lista de hechos importantes, sin mirar la serie, y después se dibujan todos, también los que no movieron nada.**

<<eventos>>

Cada hecho lleva su día y el valor más alto que alcanzó la serie en los 45 días siguientes, que es donde va a llegar la flecha. Las segundas elecciones y el nuevo gabinete no movieron casi nada. Se quedan en el gráfico, porque dicen algo: no toda noticia es incertidumbre.

## La escalera de banderas

Esta es la pieza difícil. La función recorre los hechos en orden. Para cada uno calcula hasta dónde llega su texto hacia la izquierda, busca los mástiles anteriores que quedarían tapados y se pone un piso más arriba que el más alto de ellos. Si no tapa ninguno, vuelve al suelo.

<<pisos>>

La lista de números es la altura de cada bandera. Se ve el cerro en la crisis, que sube de 0 a 3 y vuelve a bajar. Para la mitad derecha no escribimos otra función. Cambiamos el signo de los días, los damos vuelta y usamos la misma, como quien mira por un espejo.

El ancho del texto es una estimación, 36 días por letra. Si cambias el tamaño del gráfico hay que cambiarla, y la única manera de encontrar el número es mirar y corregir.

Existen paquetes que acomodan etiquetas solos, como `ggrepel` en R y `adjustText` en Python. Son excelentes para nubes de puntos. Aquí las etiquetas tienen un orden en el tiempo y conviene que se note, así que la regla propia gana.

## Todo junto

Ahora se dibuja de atrás hacia adelante: las bandas grises, las líneas de referencia, los mástiles, la serie y encima los textos.

<<final>>

Hay tres maneras distintas de marcar el tiempo y cada una significa algo. La línea punteada es **un día**. La banda gris es **un período**, con principio y fin. La flecha une el hecho con la reacción de la serie, que viene unos días después. Si usaras líneas para todo, el lector no sabría que la cuarentena duró meses.

El título no dice "Índice de incertidumbre, años 1 a 11". Dice lo que medimos: antes de las protestas, la serie nunca había pasado de 0,32, y tardó 797 días en volver a estar por debajo. Eso es una duración, y es lo único que la línea sola no permite calcular a ojo.

## Acercarse a la crisis

El gráfico anterior cuenta once años. Pero la crisis dura dos, y ahí pasaron muchas más cosas de las que caben en una escalera. El [gráfico original](https://sebabecerra.github.io/depu/) las anota todas, con flechas en ángulo que llegan desde cualquier lado, y abajo pone una franja con la serie completa para elegir qué tramo se mira.

[[lado|A la izquierda, el gráfico original para Chile. A la derecha, el acercamiento que sale del código de este capítulo.]]

Con diez hechos en 650 días ya no hay regla que los ordene sola. Hay que hacer lo que hace un diseñador, poner cada texto donde quede bien. La diferencia es que lo dejamos escrito en una tabla, con el día del hecho y la posición de su texto. Si mañana cambia algo, se corrige un número y no se arrastra una caja con el ratón.

<<zoom>>

La función `chocan` es el revisor. Compara cada texto con todos los demás y avisa cuáles se tapan. El resultado de abajo es la altura a la que llega cada flecha y, después, la cuenta de choques. Cero. Mueve un texto cerca de otro y vuelve a correrla para verla trabajar.

<<detalle>>

[[detalle|Diez hechos de la crisis y, abajo, la serie completa.]]

La franja de abajo resuelve el problema de todo acercamiento, que es perder de vista el resto. El lector ve de una mirada que los años anteriores fueron planos y que está mirando la parte excepcional. Los tramos que quedan fuera llevan un velo gris.

En pantalla esa franja se puede mover. Arrastra los bordes azules, o corre la ventana entera.

<div class="serie-viva"></div>

Pon la ventana en los años tranquilos. La escala no cambia, y eso es a propósito. Si el eje se ajustara al tramo, un vaivén de 0,3 llenaría la pantalla y parecería otra crisis.

## Ponerla junto a la actividad

El segundo gráfico del proyecto original pregunta si la incertidumbre se mueve con la economía. Junta tres series: el índice completo, una versión más estrecha que solo cuenta noticias económicas, y la variación anual de la actividad. Las dos primeras van de −1 a 2. La tercera va de −14 a 17.

<<otras>>

La solución del original es un **segundo eje**. Se dibujan en el mismo cuadro y cada una se lee en su lado.

<<doble>>

[[doble|Dos medidas de incertidumbre y la actividad, con dos ejes.]]

Hay un detalle del original que vale oro. El eje izquierdo va de −3 a 3 y el derecho de −24 a 24. Uno es ocho veces el otro, así que **los dos ceros quedan a la misma altura**. Sin eso, una actividad que crece 1% podría aparecer debajo de la línea negra y el lector la leería como una caída.

Aun así, un gráfico de dos ejes tiene un problema que no se arregla. ¿Por qué 24 y no 12? Con 12, la caída de la actividad se saldría del cuadro y parecería el doble de grande que el alza de la incertidumbre. Con 60, sería un temblor. El punto donde se cruzan las líneas depende de un número que elegimos nosotros, y el lector cree que lo dicen los datos.

La alternativa son dos paneles, uno sobre otro, con el mismo tiempo.

<<apilado>>

[[apilado|Los mismos datos en dos paneles que comparten el tiempo.]]

En la figura {f:apilado} nadie compara alturas, porque no hay cómo. Se comparan fechas, que es lo único que estos datos permiten. La franja gris ayuda a bajar la vista de un panel al otro. Usa dos ejes cuando tu público los espera y los sabe leer, y escribe de qué lado va cada serie. En los demás casos, dos paneles.

## Compararla con otros países

El tercer gráfico pone a Chile junto al Reino Unido y a Estados Unidos. Aquí son tres países inventados. Cada uno mide la incertidumbre a su manera, contando artículos en diarios distintos, y los números no se parecen: el promedio del País 1 es 6,9, el del País 2 es 33,4 y el del País 3 es 2,6. Eso no dice que el País 2 viva más asustado. Dice que sus diarios escriben más.

La salida es la de Baker, Bloom y Davis. Se elige un período tranquilo y se declara que ahí todos valen 100.

<<paises>>

[[paises|Tres países llevados a la misma base.]]

Ahora 300 significa lo mismo en los tres: tres veces lo normal *para ese país*. La figura {f:paises} muestra que el golpe llegó a la vez y con una fuerza parecida, y que después se separan. Desde la cuarentena, el País 1 pasó 232 días por encima de 200. El País 2, 52, y el País 3, 94. El título sale de esa cuenta.

Hay también un salto que es de uno solo, el del País 3 en el año 5. Tener vecinos en el gráfico sirve para eso, para distinguir lo que le pasó al mundo de lo que le pasó a un país.

**La base es una decisión.** Usamos los años 1 a 7. Si usáramos los once, la crisis entraría en el promedio y todos los países parecerían más tranquilos de lo que estuvieron. Escríbela siempre en el subtítulo.

## ¿Esto causó aquello?

En nuestro país inventado sabemos qué causó cada salto. Pusimos un golpe de cierto tamaño el día 2.830 y lo llamamos "protestas". Con datos reales nunca se tiene esa certeza. El gráfico muestra que dos cosas pasaron a la vez, y el lector completa el resto sin que nadie se lo pida.

No hay que dejar de anotar por eso. Hay que elegir las palabras. "Protestas" junto a la línea es un hecho y una fecha. "Las protestas dispararon la incertidumbre" es una afirmación causal, y necesita algo más que un gráfico. Sagner y Becerra le dedican a ese problema buena parte de su artículo, con un modelo del tipo de cambio.

## Tu versión

Toma una serie que conozcas: el dólar, la inflación, las visitas a una página, los reclamos que recibe una oficina. Antes de abrirla, escribe diez hechos con su fecha. Después dibuja. Cuenta cuántos coinciden con un movimiento y cuántos no, y compáralo con lo que habrías creído. Si el resultado te sorprende, ya tienes el título.

## Antes de entregar

- [ ] ¿La lista de hechos se hizo antes de mirar la serie?
- [ ] ¿Están también los que no movieron nada?
- [ ] ¿El subtítulo dice qué media móvil usé y si mira hacia atrás?
- [ ] ¿Las líneas de las etiquetas no cruzan otros textos?
- [ ] ¿Los períodos son bandas y los días son líneas?
- [ ] ¿El título afirma algo que se puede medir y no una causa que no probé?
- [ ] Si amplié un tramo, ¿se ve de dónde salió y mantuve la escala?
- [ ] Si hay dos ejes, ¿coinciden los ceros y se sabe qué serie va en cuál?
- [ ] Si comparo países, ¿está escrita la base?
- [ ] ¿Está dicho si los datos o los episodios son simulados?

Hasta aquí todos los datos tuvieron un lugar natural: una columna, un día. En el capítulo siguiente eso se acaba. Vamos a dibujar seiscientos puntos que no tienen un lugar propio, solo relaciones entre ellos.

## Ejercicios

1. Cambia la ventana a 7 días y a 90.
    a. ¿Cuántos episodios se siguen distinguiendo en cada caso?
    b. ¿En cuánto cambia el título, medido en días?
2. Agrega a la tabla tres hechos inventados en días al azar. ¿Cuántos parecen tener relación con la serie? ¿Qué te dice eso?
3. Escribe el título de tres maneras, como hecho, como causa y como duda. ¿Cuál puedes defender con lo que muestra el gráfico?
4. En el gráfico de dos ejes, cambia el derecho para que vaya de −12 a 12 y después de −60 a 60. Escribe el título que pondría alguien que solo viera cada versión.
5. Lleva los tres países a base 100 usando los once años. ¿Cuánto cambia el máximo de cada uno?
6. Más difícil: haz que `asignar_pisos` elija sola el día en que las banderas cambian de lado. Pista: prueba todos los días posibles y quédate con el que necesite menos pisos.

## Para seguir leyendo

El artículo de Sagner y Becerra está en inglés y es de acceso abierto. La nota de Datawrapper explica con ejemplos por qué los dos ejes confunden y qué usar en su lugar. ChartAccent estudia qué anotaciones usan los medios y propone una clasificación útil para saber cuál falta.

- Baker, S. R., Bloom, N. y Davis, S. J. (2016). [Measuring Economic Policy Uncertainty](https://doi.org/10.1093/qje/qjw024). *The Quarterly Journal of Economics*, 131(4).
- Becerra, J. S. y Sagner, A. (2023). [Twitter-based economic policy uncertainty index for Chile](https://doi.org/10.4067/S0718-88702023000100041). *Revista de Análisis Económico*, 38(1), 41–69.
- Datawrapper. [Why not to use two axes, and what to use instead](https://www.datawrapper.de/blog/dualaxis).
- Ren, D., Brehmer, M., Lee, B., Höllerer, T. y Choe, E. K. (2017). [ChartAccent: Annotation for Data-Driven Storytelling](https://doi.org/10.1109/PACIFICVIS.2017.8031599). *IEEE PacificVis*.

**Datos.** Simulados para este libro con semilla fija, con el guion [simular.py](https://github.com/sebabecerra/graficos-para-economistas/blob/main/datos/simular.py). Los episodios son inventados.

Código completo: [cap13.R](codigo/cap13.R) y [cap13.py](codigo/cap13.py). Datos: [incertidumbre.csv](datos/incertidumbre.csv), [incertidumbre_paises.csv](datos/incertidumbre_paises.csv) y [actividad.csv](datos/actividad.csv).
