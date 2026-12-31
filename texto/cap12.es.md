# El desafío del histograma de años {#histogram-of-years}

En 1914 el genetista Albert Blakeslee formó a 175 estudiantes de una escuela agrícola de Connecticut en un campo, cada uno en la fila que correspondía a su estatura, y les sacó una fotografía. Las filas más largas quedaron al medio y las cortas en los extremos. Era un histograma hecho de personas. Quien mira la foto ve la forma del conjunto y, si se acerca, las caras.

Un histograma común guarda la forma y bota las caras. Dice que hubo 32 años con un retorno entre 0% y 10%, y no dice cuáles. El del autor devuelve los nombres.

[[lado|A la izquierda, el gráfico del autor. A la derecha, el que sale del código de este capítulo.]]

El de la izquierda de la figura {f:lado} se llama [*151 Years of S&P 500 Returns*](https://sebabecerra.github.io/sp500/histogram/) y es uno de los proyectos del autor. Desde lejos se lee como cualquier histograma. De cerca, el lector busca un año y lo encuentra. El desafío es llegar a ese gráfico partiendo de una lista de precios, sin saltarse nada.

::: {.aviso}
**Los datos del gráfico de la derecha son simulados.** Es un índice inventado, con 151 años y una distribución parecida a la real. Los años van de 1875 a 2025 para que las fichas se vean como en el original, pero son solo etiquetas: aquí 1939 fue el mejor año porque así salió en el sorteo.
:::

## Qué lo hace difícil

1. **El dato no es el retorno.** Lo que existe es el precio de cada mes, y el retorno anual hay que calcularlo sin equivocarse de base.
2. **El programa entrega la barra, no lo que hay adentro.** Un histograma cuenta y olvida. Necesitamos recordar qué año ocupa cada lugar.
3. **No hay una función para dibujar esas fichas.** Tienen las esquinas redondas y el año escrito adentro.
4. **Son 151 textos sobre diez colores.** El negro que se lee bien sobre amarillo se pierde sobre azul oscuro.

## Inténtalo primero

Antes de programar, hazlo con papel. Anota doce números cualquiera, dibuja columnas de diez en diez y ve poniendo cada número en su columna, uno sobre otro. Fíjate en qué te preguntas antes de poner cada uno. Esas preguntas son el código.

<details>
<summary>Pista 1: ¿qué necesita saber cada ficha?</summary>

Dos cosas: en qué columna va y cuántas fichas hay debajo. Con eso tiene coordenadas.

</details>

<details>
<summary>Pista 2: ¿cómo se redondea hacia la columna correcta?</summary>

Divide por 10, baja al entero de abajo y multiplica por 10. Ojo con los negativos. Un retorno de −3% va en la columna que parte en −10, no en la que parte en 0.

</details>

<details>
<summary>Pista 3: ¿cómo se dibuja una esquina redonda?</summary>

Es un cuarto de círculo. Una ficha son cuatro, uno en cada esquina, y un polígono que los une.

</details>

## Paso 1: del precio al retorno

El archivo trae el nivel del índice al cierre de cada mes. Son 1.813 filas, desde diciembre de 1874.

<<datos>>

El retorno de un año compara un diciembre con el diciembre anterior. Por eso la serie parte en 1874: sin ese mes no habría retorno para 1875. Nos quedamos con los diciembres y dividimos cada uno por el que lo precede.

<<retornos>>

Aquí hay dos errores comunes. Uno es comparar enero con diciembre del mismo año, que deja un mes afuera. El otro es sumar los doce retornos mensuales, que no da lo mismo porque cada mes crece sobre el anterior. Dividir los dos extremos evita los dos.

<<resumen>>

Quedaron 151 retornos, entre −45,7% y 54,9%. El promedio es 11,1%, solo 13 años quedaron a menos de dos puntos de él y 75% terminó con ganancias. Uno de esos números va a ser el título.

## Paso 2: ver lo que hace el programa solo

<<primero>>

[[primero|El histograma automático, con treinta tramos.]]

La figura {f:primero} no está mal hecha y sirve de poco. Los bordes caen en cualquier parte, el cero quedó adentro de una barra y no hay cómo saber qué años son.

## Paso 3: a cada año, su columna

<<columnas>>

La función divide, baja al entero y vuelve a multiplicar. La primera línea del resultado la prueba con cuatro casos: 14,7 va a la columna del 10, 3 a la del 0, −3 a la del −10 y −44 a la del −50. Probar los negativos antes de seguir ahorra un error que después no se ve.

La otra decisión es topar los extremos. Todo lo que pase de 50% va a la última columna y todo lo que baje de −50% iría a la primera. Así el gráfico tiene siempre once columnas, aunque llegue un año excepcional.

El ancho de diez puntos también es una decisión, y conviene mirarla antes de casarse con ella.

<<anchos>>

[[anchos|El ancho de la columna cambia lo que se ve.]]

En la figura {f:anchos}, con columnas de 5 puntos aparecen varios picos, y uno se pone a buscarles explicación. Con columnas de 20 queda una torre. Con 10 se ven la subida, las dos colas y el corte en cero. Si al cambiar el ancho desaparece la historia que ibas a contar, no era una historia.

## Paso 4: a cada año, su fila

Falta la altura. Ordenamos los años por columna y, dentro de cada una, de peor a mejor retorno. Después los numeramos.

<<filas>>

Son los siete años de la columna del 40. El peor de ellos, con 40,1%, queda abajo en la fila 0, y el mejor, con 45,3%, arriba. Este orden viene del original y agrega información: la altura de una ficha dentro de su columna también dice algo. El truco de numerar dentro de un grupo vale por sí solo. Sirve para quedarse con los tres mayores de cada país o para numerar los reclamos de cada cliente.

Con la columna y la fila calculamos dónde va la ficha en el papel. Usamos las medidas del original, 84 de ancho, 38 de alto y 4 de separación.

<<coordenadas>>

El año 2025 quedó en la columna del 10, con 26 años debajo. Su esquina está en el punto (528, 1092). Puedes comprobarlo a mano: es la séptima columna, así que hay seis fichas de 88 a su izquierda.

## Paso 5: la ficha

El programa sabe dibujar rectángulos con esquinas rectas. La esquina redonda se arma con un cuarto de círculo, y la ficha con cuatro.

<<esquinas>>

[[ficha|Los puntos que forman una ficha.]]

La figura {f:ficha} muestra lo que hay detrás. Son ocho puntos por esquina, y el polígono los une. Los lados rectos salen solos, porque entre una esquina y la siguiente no hay puntos. Con más puntos se vería igual.

Ahora la repetimos 151 veces, una por año, cada una en su lugar.

<<cuerpo>>

## Paso 6: el color y la tinta

Los colores son los del original. Van del rojo al azul pasando por el amarillo, un color para cada columna, salvo las dos primeras, que comparten el rojo oscuro. No cargan solos con el mensaje, porque la posición ya lo dice. Quien no distingue el rojo del verde lee el gráfico igual.

El problema es el texto. Hay una manera de calcular si conviene negro o blanco. La luminosidad de un color no es el promedio de sus componentes, porque el ojo es mucho más sensible al verde que al azul. La función usa los pesos del estándar de accesibilidad web.

<<colores>>

En el original todos los años van en negro, y en las columnas oscuras cuesta leerlos. La función corrige eso: le da tinta blanca a las tres columnas de la izquierda y a la última. Guárdala, porque sirve en mapas de calor y en cualquier barra con el número adentro.

La ficha del último año es la excepción. Va oscura y con borde claro, porque es la primera que busca quien abre el gráfico.

<<pintar>>

## El gráfico, paso a paso

Antes de armar la versión final, mira cómo se suman las piezas. Cada panel agrega una sola cosa al anterior.

<<pasos>>

[[pasos|Las cuatro capas del gráfico.]]

En el primer panel de la figura {f:pasos} ya está todo lo difícil, que es saber dónde va cada año. Los otros tres son dibujo. Si algo sale mal en el tuyo, vuelve a los puntos: casi siempre el error está ahí.

## Todo junto

<<final>>

[[final|Cada año de un índice inventado, en la columna de su retorno.]]

La figura {f:final} agrega los números del eje, el título y la nota. En el original, el número va al centro de la columna y dice dónde **parte**: 10% significa de 10 a 20. Un lector podría entender otra cosa, así que la nota lo explica.

El título usa lo que calculamos en el paso 1. Todo el mundo habla del retorno promedio de la bolsa, y al mirar las fichas se ve que un año promedio es una rareza. Un gráfico que solo mostrara el promedio habría escondido lo que un inversionista va a vivir de verdad.

## Lo que se paga

Este gráfico es alto. Con 151 años ocupa una página entera, y con mil no funciona. Sirve cuando los casos son decenas o pocos cientos y cada uno tiene un nombre corto que el lector reconoce.

También hay algo que las fichas no muestran, el orden en el tiempo. Los años malos ¿vinieron juntos o repartidos? Con esfuerzo se puede deducir mirando los números, pero una línea lo diría de inmediato.

## Tu versión

Busca una lista de unas cien cosas con nombre corto y un número. Pueden ser los meses de inflación de los últimos años, las comunas de tu región o los países de América y su crecimiento. Decide el ancho de la columna, pon el corte importante en un borde y destaca una sola ficha.

## Antes de entregar

- [ ] ¿Calculé el retorno de diciembre a diciembre?
- [ ] ¿Probé la función de las columnas con números negativos?
- [ ] ¿El cero, o el valor que importa, cae en el borde de una columna?
- [ ] ¿Está dicho qué significa el número de cada columna?
- [ ] ¿Todas las fichas se leen, también en las columnas oscuras?
- [ ] ¿Está dicho si los datos son simulados?

Aquí los años perdieron su orden para mostrar su forma. El próximo desafío es el contrario: una serie que avanza día a día, con una pregunta escrita en cada salto. *¿Qué pasó ahí?*

## Ejercicios

1. Cambia la columna a 5 puntos en el gráfico final.
    a. ¿Qué hay que ajustar además del ancho?
    b. ¿Cuál de los dos le mostrarías a alguien que va a jubilar pronto? ¿Por qué?
2. Ordena las fichas de cada columna por año en vez de por retorno. ¿Qué pregunta responde mejor cada orden?
3. Calcula el retorno sumando los doce meses y compáralo con el correcto. ¿En qué años se equivoca más?
4. Pon los números del eje en los bordes de las columnas en vez del centro. ¿Se entiende sin la nota?
5. Más difícil: hazlo con la bolsa de verdad. El economista Robert Shiller publica una serie mensual del S&P 500 desde 1871 en [su página](https://shillerdata.com/). Revisa las condiciones de uso antes de publicar y compara la forma con la del índice inventado.

## Para seguir leyendo

Schilling, Watkins y Watkins parten de las fotos de estudiantes para explicar por qué a veces vemos dos cumbres donde hay una. Es una lectura corta que cambia la manera de mirar un histograma.

- Freedman, D. y Diaconis, P. (1981). [On the histogram as a density estimator: L2 theory](https://doi.org/10.1007/BF01025868). *Zeitschrift für Wahrscheinlichkeitstheorie und verwandte Gebiete*, 57.
- Schilling, M. F., Watkins, A. E. y Watkins, W. (2002). [Is Human Height Bimodal?](https://doi.org/10.1198/00031300265) *The American Statistician*, 56(3).
- W3C. [Relative luminance](https://www.w3.org/TR/WCAG21/#dfn-relative-luminance), en las pautas de accesibilidad WCAG 2.1.

**Datos.** Simulados para este libro con semilla fija. El guion que los genera es [simular.py](https://github.com/sebabecerra/graficos-para-economistas/blob/main/datos/simular.py).

Código completo: [cap12.R](codigo/cap12.R) y [cap12.py](codigo/cap12.py). Datos: [indice_mensual.csv](datos/indice_mensual.csv).
