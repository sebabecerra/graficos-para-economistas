# El desafío de un año contra todos los anteriores {#year-against-years}

En abril de 2023 circuló por el mundo un gráfico de la temperatura del mar. Tenía más de cuarenta líneas, una por año, casi todas grises y apretadas unas contra otras. Encima de todas iba una sola línea oscura, la de ese año, que se había salido del grupo. La superficie de los océanos marcaba 21,1 grados, una décima más que el récord anterior. Una décima dicha en una frase no le quita el sueño a nadie. Dibujada contra cuarenta años de historia, no hacía falta explicarla.

La pregunta que responde ese gráfico es de las más comunes en economía: **¿es raro lo que está pasando?** Este capítulo la hace para el petróleo.

[[final|El año 2026 del petróleo contra los treinta y ocho anteriores.]]

La forma viene de [Macro Plots](https://sebabecerra.github.io/macro-plots/), un proyecto del autor de este libro que la usa con materias primas y monedas. Los datos de este capítulo son reales y públicos.

## Qué lo hace difícil

1. **Son treinta y nueve líneas.** El consejo habitual es no pasar de cinco.
2. **Cada año parte de un precio distinto.** Diez dólares en un año, cien en otro. Hay que llevarlos a una base común, y elegir la base cambia el resultado.
3. **Los años no tienen los mismos días.** Los feriados y fines de semana caen distinto, y el primer lunes de abril nunca es el mismo día.
4. **El título afirma un récord.** Hay que comprobarlo con números, porque a ojo es fácil equivocarse.

## Inténtalo primero

Antes de seguir, escribe en una frase qué va en cada eje de la figura {f:final}. Después piensa cómo harías para que treinta y ocho líneas sean fondo y una sea el tema.

<details>
<summary>Pista 1: ¿qué va en el eje horizontal?</summary>

No es la fecha, porque cada año ocuparía un lugar distinto. Es el número de día dentro del año: el primer día en que hubo precio, el segundo, el tercero. Así todos parten del mismo punto.

</details>

<details>
<summary>Pista 2: ¿y en el vertical?</summary>

Cuánto ha cambiado el precio desde que terminó el año anterior. Todos los años parten cerca de cero, valga el barril lo que valga.

</details>

<details>
<summary>Pista 3: ¿cómo se callan treinta y ocho líneas?</summary>

Con el mismo color para todas, muy delgadas y casi transparentes. Donde se juntan muchas, la transparencia se acumula y aparece sola la zona de lo normal.

</details>

## Llevar los años a la misma partida

El archivo trae el precio diario de dos petróleos, el Brent y el WTI, y el valor del dólar en reales y en yenes, desde diciembre de 1987. Por ahora usaremos solo el Brent.

<<datos>>

La función hace tres cosas. Busca el último precio de cada año, calcula la variación de cada día respecto del último precio del año *anterior* y numera los días desde el uno.

<<preparar>>

El Brent cerró 2025 en 61,35 dólares. El 7 de abril de 2026 llegó a 138,21, un 125% más. En diciembre estaba en 93,05.

¿Por qué el cierre del año anterior y no el primer día del año? Porque el primer día ya trae un cambio. Si el precio salta un 5% el 2 de enero, partir de ahí borra ese salto. Con la otra base, el máximo de 2026 sería 123% y no 125%. Aquí la diferencia es chica y en 2009 es enorme: ese año el precio subió tanto en la primera jornada que su mejor momento pasa de 120% a 83% según la base. **Las dos son válidas. Elige una, úsala con todos los años y escríbela en el subtítulo.**

## El primer intento

Lo que sale al pedirle a cualquier programa "una línea por año" es esto.

<<espagueti>>

[[espagueti|El mismo gráfico con un color por año.]]

Están todos los datos y no hay ningún mensaje. Nadie puede distinguir treinta y nueve colores ni ir y volver de la leyenda. A este gráfico le dicen *espagueti*, con razón.

El consejo de no pasar de cinco líneas vale cuando el lector tiene que seguirlas una por una. Aquí no tiene que hacerlo. Los años anteriores son **una sola cosa**, el rango de lo que suele pasar, y dibujarlos a todos es la manera más honesta de mostrar ese rango. Un promedio con una banda ocuparía menos tinta, pero escondería que 2020 cayó más de 80% o que 1999 terminó más que duplicado.

## Comprobar el récord

El ojo ve la línea ámbar por encima del montón en abril. Eso no basta para escribir "nunca". La cuenta pregunta en qué lugar está 2026 entre todos los años, a la misma altura del calendario, en cuatro momentos distintos.

<<lugar>>

Cada línea muestra el día, el lugar de 2026, su variación y el mejor de los años anteriores. En el día 20 era el quinto. En el día 66 iba primero, y el que lo seguía estaba en 41%. No es un récord por poco, es tres veces el anterior.

Mira ahora las dos últimas. En el día 150 había bajado al cuarto lugar y al final del año está quinto. **El récord es verdadero y tiene fecha.** Un título que dijera "2026, el año en que más subió el petróleo" sería falso: 1999 llegó a 151%. Por eso el nuestro dice "a esa altura del año".

::: {.aviso}
**Desconfía de los porcentajes que parten de abajo.** El año 1999 tiene la línea más alta del gráfico y no fue un año de petróleo caro. El Brent había cerrado 1998 en 10,54 dólares, y desde ahí cualquier recuperación es un porcentaje gigante. Pasa lo mismo con 2009. Un gráfico de variaciones muestra cuánto cambió algo, nunca cuánto vale.
:::

## Fondo y figura

Ahora se dibuja. Primero el fondo, después la línea del cero y al final el año que importa. La función recibe el color y los límites porque la vamos a usar de nuevo.

<<dibujar>>

El eje está en días de operación, pero nadie piensa en "el día 66". Los nombres de los meses van en el primer día de operación que tuvo cada mes en 2026. Para otros años ese día se corre un poco. El día 66 cayó entre el 2 y el 10 de abril según el año, y es un error que el lector no nota y que conviene decir en la nota al pie.

<<final>>

De los treinta y ocho años del fondo solo tres llevan nombre: los dos que terminaron por encima de 2026 con más distancia y el que terminó más abajo. Son los que cualquiera va a preguntar. Los demás se quedan anónimos a propósito.

## Tócalo tú

En papel hay que elegir un año. En pantalla puede elegirlo el lector. Pon 2020 y mira la caída de la pandemia, o pon 2008 y sigue cómo un año que iba subiendo terminó siendo el peor de todos.

<div class="anio-vivo"></div>

El botón dibuja el año día por día. Es más que un adorno, porque obliga a ver la línea sin saber cómo termina, igual que la vio quien estaba ahí. Úsalo en una presentación y deja el gráfico quieto en un informe.

## ¿Fue raro para todo?

Un gráfico contesta si el petróleo tuvo un año raro. Cuatro contestan si el año fue raro. Como la función ya está hecha, cuesta poco averiguarlo.

<<paneles>>

[[paneles|La misma pregunta para dos petróleos y dos monedas.]]

Los dos petróleos cuentan la misma historia. Las dos monedas pasan el año entero dentro del montón gris. Sin los paneles de abajo sería fácil escribir que 2026 "sacudió los mercados". Con ellos, la frase correcta habla del petróleo.

Cada fila tiene su propia escala. Si todo compartiera la del petróleo, las monedas serían rayas planas. La regla es que los paneles que se comparan entre sí, los de una misma fila, deben tener la misma, y el subtítulo avisa del resto.

Hay un caso que se sale del marco. El 20 de abril de 2020 el WTI cerró a −36,98 dólares: había que pagar para que alguien se llevara el barril. En porcentaje es una caída de 160%, algo que en principio no puede existir. Estirar el eje para mostrarlo aplastaría todo lo demás. Lo cortamos y lo decimos en la nota.

## Tu versión

Este gráfico sirve para cualquier cosa que se repita cada año: la inflación acumulada mes a mes, las ventas de una tienda, la lluvia, los turistas que llegan, el gasto de un ministerio. Elige una con al menos diez años y ponla con el año en curso encima. Antes de dibujar, anota si crees que este año es normal. Después cuenta el lugar que ocupa y compara.

## Antes de entregar

- [ ] ¿Todos los años usan la misma base, y está escrita en el subtítulo?
- [ ] ¿Está dicho cómo se alinearon los días?
- [ ] ¿Se distingue el año que importa a dos metros de distancia?
- [ ] ¿Comprobé el récord con una cuenta y no solo a ojo?
- [ ] ¿El título dice en qué momento del año fue verdad?
- [ ] ¿Avisé si un porcentaje alto viene de una base muy baja?
- [ ] ¿Está dicho qué datos quedaron fuera del marco?

Con esto terminan los cinco desafíos. Vistos de lejos, los cinco se resolvieron igual. Ninguno salió de un botón. Se hizo una pregunta, se eligió qué dejar al fondo, se escribió una regla para lo que el programa no sabía hacer y se comprobó el título con una cuenta. Falta lo último, que es sacar el gráfico de tu computador. Un gráfico que se hace una vez es una imagen. Uno que se puede volver a hacer mañana, sin errores y con permiso, es un trabajo publicado.

## Ejercicios

1. Cambia la base al primer día de cada año.
    a. ¿En qué lugar queda 2026 en el día 66?
    b. ¿Qué año cambia más en el gráfico final?
2. Reemplaza las líneas grises por una banda entre el percentil 10 y el 90 de cada día. ¿Qué se gana y qué se pierde?
3. Destaca 2020 en vez de 2026 y escribe un título que sea verdadero durante todo el año.
4. Alinea por fecha del calendario en vez de día de operación. ¿Cambia el lugar de 2026 el 7 de abril?
5. Más difícil: haz el gráfico de una serie mensual, con doce puntos por año. ¿Qué parte de la función deja de servir?

## Para seguir leyendo

El artículo de Live Science muestra el gráfico del océano y explica su récord. Tufte, en el capítulo sobre múltiplos pequeños, da la razón de fondo para repetir una misma forma en varios paneles.

- Live Science (2023). [Ocean surface temperature record](https://www.livescience.com/ocean-surface-temperature-record).
- Tufte, E. R. (1990). *Envisioning Information*. Graphics Press.
- Wilke, C. O. (2019). [Handling overlapping points](https://clauswilke.com/dataviz/overlapping-points.html), en *Fundamentals of Data Visualization*. O'Reilly.

**Datos.** Petróleo: U.S. Energy Information Administration. Monedas: Reserva Federal, publicación H.10. Ambos son de dominio público y se tomaron de las copias de [Data Packaged Core Datasets](https://github.com/datasets) el 30 de diciembre de 2026.

Código completo: [cap15.R](codigo/cap15.R) y [cap15.py](codigo/cap15.py). Datos: [precios_diarios.csv](datos/precios_diarios.csv).
