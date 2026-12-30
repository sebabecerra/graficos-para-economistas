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
- [ ] ¿Está dicho si los datos o los episodios son simulados?

Hasta aquí todos los datos tuvieron un lugar natural: una columna, un día. En el capítulo siguiente eso se acaba. Vamos a dibujar seiscientos puntos que no tienen un lugar propio, solo relaciones entre ellos.

## Ejercicios

1. Cambia la ventana a 7 días y a 90.
    a. ¿Cuántos episodios se siguen distinguiendo en cada caso?
    b. ¿En cuánto cambia el título, medido en días?
2. Agrega a la tabla tres hechos inventados en días al azar. ¿Cuántos parecen tener relación con la serie? ¿Qué te dice eso?
3. Escribe el título de tres maneras, como hecho, como causa y como duda. ¿Cuál puedes defender con lo que muestra el gráfico?
4. Más difícil: haz que `asignar_pisos` elija sola el día en que las banderas cambian de lado. Pista: prueba todos los días posibles y quédate con el que necesite menos pisos.

## Para seguir leyendo

El artículo de Sagner y Becerra está en inglés y es de acceso abierto. ChartAccent estudia qué anotaciones usan los medios y propone una clasificación útil para saber cuál falta.

- Baker, S. R., Bloom, N. y Davis, S. J. (2016). [Measuring Economic Policy Uncertainty](https://doi.org/10.1093/qje/qjw024). *The Quarterly Journal of Economics*, 131(4).
- Becerra, J. S. y Sagner, A. (2023). [Twitter-based economic policy uncertainty index for Chile](https://doi.org/10.4067/S0718-88702023000100041). *Revista de Análisis Económico*, 38(1), 41–69.
- Ren, D., Brehmer, M., Lee, B., Höllerer, T. y Choe, E. K. (2017). [ChartAccent: Annotation for Data-Driven Storytelling](https://doi.org/10.1109/PACIFICVIS.2017.8031599). *IEEE PacificVis*.

**Datos.** Simulados para este libro con semilla fija, con el guion [simular.py](https://github.com/sebabecerra/graficos-para-economistas/blob/main/datos/simular.py). Los episodios son inventados.

Código completo: [cap13.R](codigo/cap13.R) y [cap13.py](codigo/cap13.py). Datos: [incertidumbre.csv](datos/incertidumbre.csv).
