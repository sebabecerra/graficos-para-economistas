# El desafío del mapa de retornos por empresa {#returns-map}

En 1990, en un laboratorio de la Universidad de Maryland, varias personas compartían un disco duro de 80 megabytes, y Ben Shneiderman quería saber quién lo estaba ocupando. Un árbol de carpetas no servía, porque mostraba dónde estaba cada archivo y no cuánto pesaba. Se le ocurrió repartir la pantalla completa: un rectángulo por carpeta, adentro uno por archivo, y el tamaño de cada uno según lo que ocupaba. Lo llamó *treemap*, mapa de árbol. En 1998 Martin Wattenberg usó la misma idea para mostrar la bolsa en la página de SmartMoney, con el precio de cada empresa cambiando de color en vivo. Desde entonces es la manera más conocida de ver un mercado entero de una mirada.

[[lado|A la izquierda, el gráfico del autor. A la derecha, el que sale del código de este capítulo.]]

El de la izquierda de la figura {f:lado} viene de [*What Does the S&P 500 Really Tell You?*](https://sebabecerra.github.io/sp500/market-map/), uno de los proyectos del autor. Cada caja es una empresa. El área es su peso en el índice y el color es cuánto subió o bajó. Las cajas se agrupan por industria y las industrias por sector. El desafío es construirlo entero, incluida la parte que casi siempre se le deja a un paquete: decidir dónde va cada caja.

::: {.aviso}
**Los datos del gráfico de la derecha son simulados.** Son 240 empresas inventadas, con nombres como Empresa 1. Los sectores, los pesos y el tamaño de los movimientos se parecen a los de una bolsa real, y nada más.
:::

## Qué lo hace difícil

1. **Hay tres niveles.** Una empresa va dentro de una industria, que va dentro de un sector. Las tres cajas tienen que calzar sin dejar huecos.
2. **El área está fija y la forma no.** Una caja de 100 puede medir 10 por 10 o 100 por 1. Las dos son correctas y solo una se puede leer.
3. **El color tiene que aguantar escalas muy distintas.** En un día una empresa se mueve 1%. En diez años, 400%.
4. **El texto no cabe.** Hay 240 nombres y la mayoría de las cajas son más chicas que una uña.

## Inténtalo primero

Dibuja en un papel un rectángulo de 6 por 4. Repártelo entero en siete cajas de áreas 6, 6, 4, 3, 2, 2 y 1. Trata de que ninguna quede como una tira. Anota en qué orden las pusiste y cuándo decidiste empezar una fila nueva.

<details>
<summary>Pista 1: ¿por cuál se empieza?</summary>

Por la más grande. Las chicas caben en cualquier hueco y las grandes no.

</details>

<details>
<summary>Pista 2: ¿a lo largo de qué lado se pone la primera fila?</summary>

Del más corto. Si apilas las cajas contra el lado corto, quedan más anchas y menos estiradas.

</details>

<details>
<summary>Pista 3: ¿cuándo se cierra una fila?</summary>

Prueba a meter la caja que sigue. Si la más estirada de la fila mejora, déjala. Si empeora, sácala y empieza otra fila en el espacio que queda.

</details>

## Paso 1: del precio al retorno

El archivo trae una fila por empresa: su código, a qué sector e industria pertenece, cuánto vale hoy en la bolsa y su precio en seis fechas.

<<datos>>

El retorno compara el precio de hoy con el de cada fecha. Son cinco plazos y la cuenta es la misma, así que va en una sola línea. El peso es la parte de la empresa en el valor total.

<<retornos>>

La última línea cuenta los datos que faltan. Ocho empresas no existían hace cinco años y 28 no existían hace diez. No las botamos. En el mapa van a ir en gris, porque una caja que desaparece deja un hueco que nadie sabe explicar.

## Paso 2: la cuenta antes del dibujo

Un mapa con 240 cajas entrega la impresión de que uno ya entendió. Conviene saber la respuesta antes de mirarlo.

<<cuenta>>

Ese día subieron 134 de las 240 empresas y el retorno promedio fue de 0,19%. El índice, sin embargo, cayó 0,39%. No hay error. **El índice no es el promedio de las empresas, es un promedio en que cada una pesa lo que vale.** Diez empresas suman 30,9% del total y le quitaron 0,34 puntos. Las otras 230, todas juntas, le quitaron 0,05.

El retorno del índice se calcula con el valor de ayer. Para cada empresa buscamos cuánto valía antes del movimiento, sumamos y comparamos los dos totales. Usar los pesos de hoy es un error común y pequeño en un día. En diez años es enorme.

Ya hay un título, y es de los que un gráfico de barras no puede mostrar: *subió la mayoría y el índice bajó*.

## Paso 3: repartir un rectángulo

Esta es la pieza central. Shneiderman cortaba en tiras, primero a lo largo y después a lo ancho. Es fácil de programar y deja cajas como hilos. En 2000, Mark Bruls, Kees Huizing y Jarke van Wijk propusieron la regla de las tres pistas, que busca cajas casi cuadradas.

<<cuadrar>>

El resultado es el ejercicio del papel. Cada fila tiene la posición, el ancho y el alto de una caja. Compáralo con tu dibujo. Las dos primeras, de área 6, quedaron apiladas a la izquierda y miden 3 por 2.

La función `peor` mide cuánto se estira la caja más fea de la fila. Un cuadrado vale 1. Una caja de 10 por 1 vale 10. El resto del código pregunta, antes de aceptar una caja más, si ese número baja.

¿Vale la pena tanto trabajo? Mira el sector tecnología repartido de las dos maneras.

<<tiras>>

[[tiras|Las mismas 32 empresas en tiras y en cajas casi cuadradas.]]

En la figura {f:tiras}, las dos mitades muestran lo mismo. En la izquierda se comparan bien las primeras cinco y el resto es una persiana. En la derecha caben los nombres. Hay un costo, y es que las cajas ya no comparten una base. Como vimos en el [capítulo 2](#how-the-eye-reads), el ojo compara mal las áreas. Este gráfico no sirve para saber si una empresa pesa 1,5% o 1,6%.

## Paso 4: cajas dentro de cajas

Con la función hecha, los tres niveles salen de un truco. Repartimos la pantalla entre los sectores. Después tomamos la caja de cada sector y la repartimos entre sus industrias, con la misma función. Y otra vez, para las empresas.

<<anidar>>

`anidar` se llama a sí misma con un nivel menos cada vez. Se detiene cuando ya no quedan niveles. Antes de bajar, reserva una franja arriba para el nombre: 22 puntos para el sector y 14 para la industria, igual que el original.

Esa franja tiene un efecto que hay que conocer. Le quita área a las empresas, y más a las de las industrias chicas. Por eso una caja de Materiales mide cerca de 20% menos que una de Tecnología con el mismo peso. Es el precio de los nombres. Por eso cada caja lleva su número escrito, y el tamaño queda como una primera impresión.

## Paso 5: el color

El verde sube y el rojo baja. Falta decidir qué tan fuerte. El color parte oscuro, casi como el fondo, y llega a su máximo en un tope que depende del plazo. Para un día el tope es 3%. Para diez años, 300%.

<<color>>

Sin un tope, una sola empresa que sube 40% en un día dejaría a las demás del mismo tono. Con el tope, todo lo que pasa de 3% se ve igual, y la nota al pie tiene que decirlo.

El rojo y el verde son la peor pareja posible para quien no los distingue, cerca de uno de cada doce hombres. Aquí se mantienen porque es la costumbre del oficio y porque el mapa no depende solo de ellos. Cada caja con espacio lleva el retorno escrito, **con su signo**. En los ejercicios los cambias por azul y naranja.

## Paso 6: que la letra quepa

Un tamaño fijo de letra no funciona. Si es grande, se sale de las cajas chicas. Si es chico, TEC1 parece una hormiga en un estadio. La regla es que la letra crezca con la caja hasta un máximo, y que desaparezca cuando ya no se podría leer.

<<letra>>

El primer caso llega al máximo. El segundo no cabe y devuelve cero, que significa *sin nombre*. Dejar cajas mudas no es un defecto. Quien busca una empresa chica la va a buscar en la versión interactiva, y en papel un nombre ilegible solo ensucia.

## El gráfico, paso a paso

La función que dibuja recorre las cajas. A cada una le pone su color, su nombre y su número, si caben. La tinta es clara sobre los tonos oscuros y negra sobre los claros, con la idea del [capítulo 12](#histogram-of-years).

<<dibujar>>

<<pasos>>

[[pasos|Las cuatro capas del mapa.]]

Los tres primeros paneles de la figura {f:pasos} son la misma función aplicada tres veces. El cuarto agrega el color. Si algo sale mal en tu versión, dibuja las capas por separado y vas a ver en cuál se rompió.

## Todo junto

Primero el mapa de los pesos, con un color por sector. Es el que explica cómo está hecha la bolsa.

<<peso>>

[[peso|Cuánto pesa cada empresa, con un color por sector.]]

Aquí el color solo separa sectores, y por eso puede haber once. No hay que ir y volver de una leyenda, porque el nombre está escrito encima de cada grupo.

Ahora las mismas cajas, en el mismo lugar, con el retorno del día.

<<final>>

[[final|El retorno de un día en cada empresa.]]

La figura {f:final} muestra lo que calculamos en el paso 2. Hay más cajas verdes que rojas y, aun así, el mapa se ve rojo, porque el rojo está en las grandes. El lector ve la contradicción y su explicación en el mismo lugar. Las barras del promedio por sector habrían mostrado una de las dos.

Que las cajas no se muevan entre un mapa y otro es una decisión. Si las ordenáramos por retorno, cada día sería un mapa nuevo y habría que aprenderlo otra vez.

## Tócalo tú

El original permite cambiar de plazo, buscar una empresa y acercarse a un sector. Este también. Pasa por los cinco plazos sin mover la vista de TEC1. Después toca el nombre de un sector para entrar en él.

<div class="mapa-vivo"></div>

## El mapa verde

En papel hay que elegir un plazo, o ponerlos todos en pequeño.

<<horizontes>>

[[horizontes|Las mismas empresas en cuatro plazos.]]

En la figura {f:horizontes} el mapa se pone más verde mientras más atrás empieza. A un año sube 77% de las empresas y a diez, 94%. Se puede leer como una lección de paciencia: el que espera, gana. Es una lectura falsa, y el gráfico la invita.

**El mapa muestra las empresas que están hoy.** Las que quebraron, las que se achicaron y las que salieron del índice en estos diez años no tienen caja. Las grandes son grandes justamente porque subieron. Si se sacara la foto de hace diez años y se siguiera a *esas* empresas, habría mucho más rojo. Se llama **sesgo de supervivencia** y aparece en cualquier gráfico que elige a sus protagonistas al final de la historia.

El mapa de un día no tiene ese problema, porque casi nadie quiebra entre ayer y hoy. Mientras más largo el plazo, más grande debe ser la advertencia.

## Cuándo no usarlo

Un mapa así ocupa toda la pantalla y contesta preguntas de conjunto: dónde está el peso, dónde está el movimiento, si coinciden. Para saber cuál sector subió más, once barras ordenadas contestan mejor y más rápido. Para seguir a una empresa en el tiempo hace falta una línea. Y con menos de treinta elementos casi siempre gana una lista.

## Tu versión

Busca algo que tenga partes adentro de partes y además un cambio: el presupuesto de tu país por ministerio y programa, los gastos de tu casa por tipo y tienda, las exportaciones por sector y producto. El área es el monto de este año y el color, cuánto varió. Haz antes la cuenta del paso 2. Si el total y la mayoría dicen cosas distintas, tienes un título.

## Antes de entregar

- [ ] ¿Las áreas suman el total y ninguna caja quedó fuera?
- [ ] ¿Las cajas se quedan en su lugar cuando cambia el color?
- [ ] ¿Está dicho en qué valor llega el color a su máximo?
- [ ] ¿El signo está escrito, para quien no distingue rojo de verde?
- [ ] ¿Las empresas sin dato aparecen en gris y está explicado?
- [ ] ¿El retorno del total usa los pesos del comienzo y no los del final?
- [ ] Si el plazo es largo, ¿avisé que solo están las que sobrevivieron?

Con esto terminan los siete desafíos. Vistos de lejos, los siete se resolvieron igual. Ninguno salió de un botón. Se hizo una pregunta, se eligió qué dejar al fondo, se escribió una regla para lo que el programa no sabía hacer y se comprobó el título con una cuenta. Falta lo último, que es sacar el gráfico de tu computador. Un gráfico que se hace una vez es una imagen. Uno que se puede volver a hacer mañana, sin errores y con permiso, es un trabajo publicado.

## Ejercicios

1. Cambia el tope del día de 3% a 1% y después a 10%.
    a. ¿Cuántas empresas quedan con el color al máximo en cada caso?
    b. ¿Cuál de los tres mapas asusta más? ¿Cambió algún dato?
2. Reemplaza el verde y el rojo por azul y naranja. ¿Qué se pierde para un lector de finanzas? ¿Quién gana?
3. Dibuja el mapa con todas las cajas del mismo tamaño. ¿Qué título pondrías ahora?
4. Calcula el retorno del índice a diez años de dos maneras, con los pesos de hoy y con los de hace diez años. Explica la diferencia en una frase.
5. Más difícil: escribe la versión en tiras y mide, con la función `peor`, cuánto se estira en promedio cada caja en los dos métodos.

## Para seguir leyendo

El artículo de Bruls, Huizing y van Wijk son diez páginas y trae el ejemplo de las siete cajas dibujado paso a paso. La historia de Observable muestra el camino desde el disco duro hasta la bolsa.

- Bruls, M., Huizing, K. y van Wijk, J. J. (2000). [Squarified Treemaps](https://doi.org/10.1007/978-3-7091-6783-0_4). *Data Visualization 2000*. Springer.
- Observable. [La historia de los treemaps](https://observablehq.com/blog/treemaps-history).
- Wattenberg, M. [Map of the Market](https://bewitched.com/marketmap.html). El mapa de la bolsa de 1998.

**Datos.** Simulados para este libro con semilla fija. El guion que los genera es [simular.py](https://github.com/sebabecerra/graficos-para-economistas/blob/main/datos/simular.py). Las empresas no existen.

Código completo: [cap17.R](codigo/cap17.R) y [cap17.py](codigo/cap17.py). Datos: [bolsa.csv](datos/bolsa.csv).
