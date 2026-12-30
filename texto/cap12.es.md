# El desafío del histograma de años {#histogram-of-years}

En 1914 el genetista Albert Blakeslee formó a 175 estudiantes de una escuela agrícola de Connecticut en un campo, cada uno en la fila que correspondía a su estatura, y les sacó una fotografía. Las filas más largas quedaron al medio y las cortas en los extremos. Era un histograma hecho de personas. Quien mira la foto ve la forma del conjunto y, si se acerca, las caras.

Un histograma común guarda la forma y bota las caras. Dice que hubo 36 años con un retorno entre 0% y 10%, y no dice cuáles. Este devuelve los nombres.

[[final|Cada año de un índice bursátil inventado, en la columna de su retorno.]]

Desde lejos se lee como cualquier histograma. De cerca, el lector busca un año y lo encuentra: el 95 y el 125 fueron los peores, el 10 y el 141 los mejores. El desafío de este capítulo es construirlo.

::: {.aviso}
**Estos datos son simulados.** El [gráfico original](https://sebabecerra.github.io/sp500/histogram/) muestra 151 años del S&P 500. Para que puedas trabajar sin descargar nada, aquí usamos un índice inventado, con años numerados del 1 al 150 y una distribución parecida a la de una bolsa. Ningún valor corresponde a un año real.
:::

## Qué lo hace difícil

1. **El programa entrega la barra, no lo que hay adentro.** Un histograma cuenta y olvida. Necesitamos recordar qué año ocupa cada lugar.
2. **Hay que decidir dónde corta cada columna.** El ancho del tramo cambia la forma, y el cero no puede quedar en la mitad de una columna.
3. **Las fichas tienen las esquinas redondas** y no hay función que las haga con el texto adentro.
4. **Son 150 textos sobre nueve colores.** El negro que se lee bien sobre amarillo se pierde sobre azul oscuro.

## Inténtalo primero

Antes de programar, hazlo con papel. Anota doce números cualquiera, dibuja columnas de diez en diez y ve poniendo cada número en su columna, uno sobre otro. Fíjate en qué te preguntas antes de poner cada uno. Esas preguntas son el código.

<details>
<summary>Pista 1: ¿qué necesita saber cada ficha?</summary>

Dos cosas: en qué columna va y cuántas fichas había ya en esa columna. Con eso tiene coordenadas.

</details>

<details>
<summary>Pista 2: ¿cómo se redondea hacia el tramo correcto?</summary>

Divide por 10, baja al entero de abajo y multiplica por 10. Ojo con los negativos. Un retorno de −3% va en la columna que parte en −10, no en la que parte en 0. `floor()` lo hace bien, y truncar los decimales lo hace mal.

</details>

<details>
<summary>Pista 3: ¿cómo se dibuja una esquina redonda?</summary>

Es un cuarto de círculo. Una ficha son cuatro, uno en cada esquina, y un polígono que los une.

</details>

## Lo que entrega el programa

<<datos>>

El promedio es 8,4%, solo 16 años quedaron a menos de dos puntos de él y 73% terminó con ganancias. Guarda esos tres números. Uno de ellos va a ser el título.

<<primero>>

[[primero|El histograma automático, con treinta tramos.]]

La figura {f:primero} no está mal hecha y sirve de poco. Las barras se ven irregulares, los bordes caen en cualquier parte y no se puede saber si una columna mezcla años buenos con malos, porque el cero quedó adentro de una barra.

## Cada año, a su lugar

La función que sigue es el corazón del capítulo y tiene dos decisiones. La primera calcula la columna. La segunda cuenta, dentro de cada columna y en orden de año, cuántas fichas van.

<<fichas>>

El año 150 cayó en la columna del 0 y es la ficha número 35, contando desde cero. Como ordenamos por año antes de contar, los años antiguos quedan abajo y los nuevos arriba. Es un detalle que nadie nota y que permite encontrar un año sin leerlos todos.

Este truco de numerar dentro de un grupo vale por sí solo. Sirve para apilar fichas, para poner los tres mayores de cada país o para numerar los reclamos de cada cliente.

## ¿De a cuánto?

El ancho del tramo es una decisión tuya, no del programa. Mira lo que pasa con los mismos 150 años.

<<anchos>>

[[anchos|El ancho de la columna cambia lo que se ve.]]

Con tramos de 5 puntos aparecen varios picos, y uno se pone a buscarles explicación. Con tramos de 20 todo parece una torre. Con 10 se ven la subida, la cola de los años malos y el corte en cero. Existen fórmulas para elegir el ancho, como la de Freedman y Diaconis, y son un buen punto de partida. La prueba final es otra: cambia el ancho, y si la historia que vas a contar desaparece, no era una historia.

En la columna de −20% a −10% hay 16 años y en la siguiente, 14. ¿Son dos cerros, uno de años malos y otro de años buenos? Con tan pocas fichas de diferencia no se puede decir. A la foto de los estudiantes le pasó lo mismo. Se veían dos cumbres, y mucho después un grupo de estadísticos mostró que las muestras chicas y los tramos bastan para fabricarlas.

## La ficha

El programa sabe dibujar rectángulos con esquinas rectas. La esquina redonda se arma con cuatro cuartos de círculo. Trabajamos en unidades de la propia ficha, 84 de ancho por 38 de alto, como si fueran milímetros de una pieza que vamos a cortar.

<<esquinas>>

Son 32 puntos, ocho por esquina. Con más se vería igual.

## La tinta

Queda elegir los colores. Van del rojo al azul pasando por el amarillo, igual que en el original, y cambian de amarillo a verde justo en el cero. No cargan solos con el mensaje, porque la posición de la columna ya lo dice. Quien no distingue el rojo del verde lee el gráfico igual.

El problema es el texto. Podríamos decidir a ojo dónde va el negro y dónde el blanco, pero hay una manera de calcularlo. La luminosidad de un color no es el promedio de sus componentes, porque el ojo es mucho más sensible al verde que al azul. La función usa los pesos del estándar de accesibilidad web.

<<colores>>

Solo las dos columnas de los extremos necesitan tinta blanca. Guarda la función `tinta`. Sirve en mapas de calor, en tablas con color y en cualquier barra con el número adentro.

## Todo junto

<<final>>

La ficha del último año no lleva el color de su columna. Es oscura, con borde claro, y es lo primero que busca quien abre el gráfico. ¿Cómo nos fue *este* año comparado con todos? Es la misma pregunta que va a ocupar el [capítulo 15](#year-against-years).

Los números del eje van en los **bordes** de las columnas y no en el centro. Parece menor. Si escribieras "0%" debajo del centro, el lector no sabría si esa columna va de 0 a 10 o de −5 a 5.

El título usa lo que calculamos al comienzo. Todo el mundo repite que la bolsa rinde "un 8% al año en promedio", y al mirar las fichas se ve que un año de 8% es una rareza. Un gráfico que solo mostrara el promedio habría escondido lo único que un inversionista va a vivir de verdad.

## Lo que se paga

Este gráfico es alto. Con 150 años ocupa una página entera, y con mil no funciona. Sirve cuando los casos son decenas o pocos cientos, cuando cada uno tiene un nombre que el lector reconoce y cuando ese nombre es corto. Los años cumplen las tres condiciones. Mil empresas no cumplen ninguna, y para ellas está el histograma de siempre.

También hay algo que las fichas no muestran, el orden. Los años malos ¿vinieron juntos o repartidos? Con esfuerzo se puede deducir mirando los números, pero una línea lo diría de inmediato.

## Tu versión

Busca una lista de unas cien cosas con nombre corto y un número. Pueden ser los meses de inflación de los últimos años, las comunas de tu región o los países de América y su crecimiento. Decide el ancho del tramo, pon el corte importante en un borde y destaca una sola ficha. Si dudas de cuál destacar, piensa en quién va a mirar el gráfico y qué va a buscar primero.

## Antes de entregar

- [ ] ¿El cero, o el valor que importa, cae en el borde de una columna?
- [ ] ¿Probé otros anchos y la historia se mantiene?
- [ ] ¿Los números del eje están en los bordes?
- [ ] ¿Todas las fichas se leen, también en las columnas oscuras?
- [ ] ¿El orden dentro de cada columna ayuda a encontrar un caso?
- [ ] ¿Está dicho si los datos son simulados?

Aquí los años perdieron su orden para mostrar su forma. El próximo desafío es el contrario: una serie que avanza día a día, con una pregunta escrita en cada salto. *¿Qué pasó ahí?*

## Ejercicios

1. Cambia el tramo a 5 puntos en el gráfico final.
    a. ¿Qué hay que ajustar además del ancho?
    b. ¿Cuál de los dos le mostrarías a alguien que va a jubilar pronto? ¿Por qué?
2. Pasa las fichas de una columna a orden de retorno, de menor a mayor, en vez de orden de año. ¿Qué pregunta responde mejor cada orden?
3. Un retorno de exactamente 10% ¿en qué columna cae? Decide si te parece bien y escríbelo en la nota del gráfico.
4. Más difícil: hazlo con la bolsa de verdad. El economista Robert Shiller publica una serie mensual del S&P 500 desde 1871 en [su página](https://shillerdata.com/). Calcula la variación de diciembre a diciembre, revisa las condiciones de uso antes de publicar y compara la forma con la del índice inventado.

## Para seguir leyendo

Schilling, Watkins y Watkins parten de las fotos de estudiantes para explicar por qué vemos dos cumbres donde hay una. Es una lectura corta que cambia la manera de mirar un histograma.

- Freedman, D. y Diaconis, P. (1981). [On the histogram as a density estimator: L2 theory](https://doi.org/10.1007/BF01025868). *Zeitschrift für Wahrscheinlichkeitstheorie und verwandte Gebiete*, 57.
- Schilling, M. F., Watkins, A. E. y Watkins, W. (2002). [Is Human Height Bimodal?](https://doi.org/10.1198/00031300265) *The American Statistician*, 56(3).
- W3C. [Relative luminance](https://www.w3.org/TR/WCAG21/#dfn-relative-luminance), en las pautas de accesibilidad WCAG 2.1.

**Datos.** Simulados para este libro con semilla fija. El guion que los genera es [simular.py](https://github.com/sebabecerra/graficos-para-economistas/blob/main/datos/simular.py).

Código completo: [cap12.R](codigo/cap12.R) y [cap12.py](codigo/cap12.py). Datos: [retornos.csv](datos/retornos.csv).
