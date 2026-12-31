# El desafío de la curva que se da vuelta {#yield-curve}

El 14 de agosto de 2019, el índice Dow Jones cayó 800 puntos, su mayor baja en lo que iba del año. Dos semanas antes la Reserva Federal había bajado las tasas, una medida que suele alegrar a la bolsa. Lo que asustó al mercado fue un cruce de líneas. Por un momento, prestarle al gobierno de Estados Unidos a diez años pagó menos que prestarle a dos, algo que no pasaba desde 2007.

Lo normal es lo contrario. Quien presta su plata por más tiempo suele pedir más. Si se dibuja la tasa de interés según el plazo del préstamo, sale una línea que sube, y se la llama **curva de rendimiento** o *yield curve*. En los años ochenta, Campbell Harvey mostró en su tesis doctoral que en Estados Unidos esa curva se daba vuelta antes de las recesiones. Desde entonces hay gente que la mira todas las mañanas.

[[final|Tres curvas, lo que cada una espera del futuro y veinte años en un solo mapa.]]

La figura {f:final} viene de un proyecto del autor, un [terminal que estima curvas de tasas en el navegador](https://sebabecerra.github.io/yield_curve/). Se lee de arriba hacia abajo. Primero tres momentos, después lo que cada uno dice del futuro y al final la historia completa. El desafío es llegar hasta ahí partiendo de una tabla de nueve columnas.

::: {.aviso}
**Estos datos son simulados.** Son 240 meses de un país inventado, con tasas de tamaño y ruido parecidos a los reales. Las construimos sumando tres movimientos lentos y un error al azar en cada plazo. Por eso el modelo de este capítulo calza tan bien. Con datos de verdad calza un poco peor.
:::

## Qué lo hace difícil

1. **Hay pocos puntos y se quiere una curva.** El mercado muestra nueve plazos, y alguien va a preguntar por la tasa a siete años.
2. **El eje engaña.** Entre 1 y 3 meses hay dos meses. Entre 5 y 10 años hay sesenta. En la tabla son columnas vecinas.
3. **Unir los puntos no basta.** Dos curvas que se ven iguales pueden esperar futuros muy distintos.
4. **La curva se mueve.** Cada mes hay una nueva, y doscientas cuarenta líneas encima no se pueden leer.

## Inténtalo primero

Mira de nuevo la figura {f:final}. ¿Cómo harías pasar una línea por esos puntos sin decidir a mano cada tramo? ¿Y cómo mostrarías veinte años sin hacer una película?

<details>
<summary>Pista 1: ¿cuántas formas distintas ves?</summary>

Una curva puede estar más arriba o más abajo, más o menos inclinada, y puede tener una joroba al medio. Con esas tres cosas se describe casi todo lo que hace.

</details>

<details>
<summary>Pista 2: ¿cómo se convierte eso en una cuenta?</summary>

Si cada forma es una función fija del plazo, la curva es una suma de tres columnas con distinto peso. Encontrar los pesos es una regresión con nueve datos.

</details>

<details>
<summary>Pista 3: ¿y los veinte años?</summary>

Una curva mirada desde arriba, con color en lugar de altura, ocupa una franja muy delgada. Caben doscientas cuarenta, una al lado de la otra.

</details>

## Nueve líneas que cuentan lo mismo

Cada fila es un mes y cada columna un plazo, en meses. Miremos los tres momentos del gráfico final.

<<datos>>

Hoy, en el mes 240, prestar a 1 mes paga 4,34% y a 10 años 5,60%. En el mes 209 era al revés, 9,05 contra 5,41%.

El primer impulso es dibujar las nueve columnas en el tiempo.

<<crudo>>

[[crudo|Las nueve tasas mes a mes.]]

La figura {f:crudo} muestra que las tasas suben y bajan juntas, y se intuye que a veces cambia el orden de los colores. Ese cambio de orden es la noticia, y el lector tiene que descubrirlo entre nueve líneas. El problema es que la pregunta trata del plazo, y el plazo quedó escondido en la leyenda. Hay que llevarlo al eje.

## El plazo es un número

Tomamos un solo mes, el 170, y ponemos el plazo en el eje horizontal. Hay dos maneras.

<<eje>>

[[eje|Los mismos nueve datos con dos ejes.]]

A la izquierda de la figura {f:eje}, el programa recibió los plazos como etiquetas y los puso a la misma distancia. La curva parece casi una recta. A la derecha están donde corresponde, y se ve que la tasa sube rápido al comienzo y después se aplana. Es la forma verdadera. Las planillas de cálculo hacen lo primero sin avisar cuando se pide un gráfico de líneas.

Queda un hueco grande entre 60 y 120 meses. La recta que lo cruza es una suposición, y no la hicimos nosotros. La hizo el programa.

## Tres piezas

En 1987 Charles Nelson y Andrew Siegel propusieron una forma de llenar los huecos con muy poco. Toda curva es la suma de tres piezas, cada una con su peso:

$$y(\tau) = \beta_1 + \beta_2 \, \frac{1 - e^{-\lambda \tau}}{\lambda \tau} + \beta_3 \left( \frac{1 - e^{-\lambda \tau}}{\lambda \tau} - e^{-\lambda \tau} \right)$$

Aquí $\tau$ es el plazo en meses, $y(\tau)$ la tasa a ese plazo y $\lambda$ un número que decide dónde va la joroba. La fórmula asusta más que el dibujo.

<<cargas>>

<<piezas>>

[[piezas|Las tres piezas del modelo.]]

En la figura {f:piezas}, la primera pieza vale lo mismo en todos los plazos. Si crece, la curva entera sube, y por eso se la llama **nivel**. La segunda pesa mucho en los plazos cortos y casi nada en los largos, así que inclina la curva. Es la **pendiente**. La tercera pesa sobre todo en el medio y hace la joroba. Es la **curvatura**.

El valor $\lambda = 0{,}0609$ viene de Diebold y Li, que lo eligieron para que la joroba quede en los 30 meses. Podríamos estimarlo cada mes. Dejarlo fijo hace que las piezas sean siempre las mismas y que los tres pesos se puedan comparar entre fechas.

Con las piezas fijas, buscar los pesos es una regresión común.

<<ajuste>>

Cada mes de nueve datos quedó resumido en tres números. La pendiente tiene un signo que confunde: es **negativa cuando la curva sube**, porque resta en los plazos cortos. En el mes 209 vale 3,72, positiva, y la curva está al revés. El error típico es de 0,05 puntos y el peor de los 2.160 datos se equivoca en 0,23.

## ¿Por qué no pasar por todos los puntos?

Un error de cero suena mejor que uno de 0,05. Existe una herramienta para eso, el **spline cúbico**, que une los puntos con curvas suaves y no falla ninguno. El terminal original ofrece las dos cosas. Para elegir hay que preguntarle a cada curva qué espera del futuro.

Si un préstamo a un año paga 4% y uno a dos años paga 5%, el segundo año tiene que pagar cerca de 6% para que las cuentas cuadren. Nadie firmó ese 6%, pero está adentro de las otras dos tasas. Se llama **tasa forward**, y se puede calcular para cualquier momento hacia adelante.

<<forward>>

[[forward|La misma información ajustada de dos maneras.]]

En el panel izquierdo de la figura {f:forward} las dos curvas casi se tapan. En el derecho parecen de países distintos. Según el spline, la tasa sube a 6,1% en menos de cuatro años, a los cinco baja a 5,1% y termina en 7,1%. No hay ninguna historia detrás de ese vaivén. Es el ruido de cada punto, que la forward multiplica porque depende de la inclinación de la curva y no de su altura.

Nelson y Siegel fallan por poco en cada punto y a cambio cuentan un futuro creíble. **Pasar por todos los puntos es obedecer también al error.** La lección sirve para cualquier línea suave que dibujes sobre datos con ruido.

## Una pieza más

En 1994 Lars Svensson agregó una cuarta pieza, otra joroba con su propio $\lambda$. Sirve cuando la curva se dobla dos veces, y varios bancos centrales la usan. El terminal original la pone en $\lambda_2 = 0{,}2$, muy cerca del comienzo.

<<svensson>>

El error típico baja de 0,046 a 0,041. ¿Es mejor, entonces? Con más piezas el error siempre baja, así que ese número no puede contestar. Hay que hacer una prueba más dura: esconder un plazo, ajustar con los otros ocho y ver cuánto se equivoca el modelo en el que no vio.

<<prueba>>

[[prueba|El error en los puntos que cada método vio y en el que no.]]

En la figura {f:prueba} las líneas se cruzan. El spline no se equivoca nunca en lo que ya sabe y es el peor cuando tiene que adivinar. Svensson le gana a Nelson-Siegel en los puntos que vio y pierde por poco en los que no. Estos datos se fabricaron con tres piezas, y la cuarta se dedica a perseguir ruido. Con otros datos el resultado puede ser distinto, y la prueba es la misma.

## Un modelo con memoria

Hasta aquí cada mes se ajusta solo, como si el anterior no existiera. Pero si la curvatura estaba en −1,5 el mes pasado, es raro que hoy esté en 2. Un salto así probablemente es ruido.

Lo primero es medir la memoria. Para cada peso preguntamos cuánto del valor de un mes pasa al siguiente. Es otra regresión, del mes con el anterior.

<<memoria>>

El primer grupo de números es la memoria. La pendiente conserva 99% de un mes a otro y la curvatura 85%. El segundo es cuánto se mueve cada peso por sorpresa en un mes. El tercero es el ruido de cada plazo.

Con eso se puede armar un **filtro de Kalman**. El nombre viene de Rudolf Kalman, que lo publicó en 1960, y la idea es la de cualquier persona sensata cuando recibe una noticia. Espera algo, mira el dato, mide la sorpresa y corrige su opinión solo en parte. Corrige más si el dato es confiable y menos si suele venir con ruido.

<<kalman>>

Los cuatro primeros pasos van hacia adelante, mes a mes. El quinto vuelve atrás, porque lo que supimos en marzo ayuda a entender febrero. El resultado son los mismos tres pesos, pero más tranquilos.

<<factores>>

[[factores|Los tres pesos, con una regresión por mes y con memoria.]]

En la figura {f:factores} el nivel y la pendiente apenas cambian. La curvatura, que era la más nerviosa, se movía 0,54 puntos por mes y ahora 0,41. No perdimos los giros grandes. Perdimos parte del temblor.

## ¿Y el próximo año?

La memoria también sirve hacia adelante. Si sabemos cuánto conserva cada peso de un mes a otro, lo repetimos doce veces y armamos la curva con los pesos que resulten. La duda crece en cada paso, y se puede llevar la cuenta.

<<proyeccion>>

<<abanico>>

[[abanico|Dos tasas y lo que el modelo espera de ellas.]]

La línea central de la figura {f:abanico} es aburrida. De 4,32 pasa a 4,22%. El dato importante es la franja, que va de 2,59 a 5,85%. La tasa a diez años tiene una franja más angosta, de 4,41 a 6,42%, porque depende casi solo del nivel. La de un mes suma las sorpresas del nivel y las de la pendiente. Quien muestre solo la línea está ocultando lo que de verdad sabe el modelo, que es poco. Lo vimos con la inflación en el [capítulo 10](#inflation-fan).

## El terminal

Ya tenemos todas las piezas del proyecto original: el modelo, la forward, el filtro, la comparación entre fechas y la proyección. Falta ponerlas juntas.

<<terminal>>

[[lado|A la izquierda, el terminal original alimentado con los datos simulados de este capítulo. A la derecha, el que produce este código.]]

[[terminal|Hoy contra hace un año, y lo que viene.]]

Para que la figura {f:lado} compare lo mismo, cargamos en el terminal nuestros 240 meses, les pusimos fechas y proyectamos de a un mes. También hubo que escribir $\lambda$ de otra manera. El terminal mide los plazos en años, y 0,0609 por mes es 0,7308 por año. **Un parámetro sin su unidad es media información.** Con el número equivocado el programa no avisa, y dibuja una curva suave y falsa.

En la figura {f:terminal} las dos filas usan la misma escala. Se ve que en un año las tasas cortas bajaron y las largas subieron un poco, y que la proyección espera una curva casi igual, algo más baja.

## Comprobar el título

Antes de dibujar el gráfico final hay que saber qué dice. Restamos la tasa a 1 mes de la tasa a 10 años y contamos los meses seguidos en que el resultado es negativo.

<<titulo>>

Hubo dos episodios, uno de 25 meses y otro de 37, que terminó en el mes 225. El peor momento fue el 209, con 3,64 puntos de diferencia. Hoy la diferencia es de 1,26 a favor del plazo largo. El título sale de ahí, y usa la tasa observada, no la del modelo.

## Todo junto

<<final>>

Los colores hacen un solo trabajo en toda la figura. El ámbar es hoy, el blanco es la curva al revés y el azul la empinada. Las mismas tres marcas aparecen sobre el mapa, y el lector puede ubicar cada curva en su mes sin leer una leyenda.

El mapa es la curva vista desde arriba. Cada columna es un mes, la altura es el plazo y la claridad es la tasa. Con un solo tono de oscuro a claro basta, porque la tasa es una magnitud, como vimos en el [capítulo 2](#how-the-eye-reads). Una columna normal se aclara hacia arriba. En los dos episodios pasa lo contrario, y el brillo se junta abajo. La franja blanca lo confirma para quien no lo note.

No esperes leer una tasa exacta en el mapa. Para eso están los paneles de arriba. El mapa contesta cuántas veces pasó, cuánto duró y si lo de hoy se parece a algo.

## La película

El proyecto original se puede mover. Se elige la fecha, el modelo y con qué comparar, y hay una animación con todos los meses. En papel nos quedamos con la figura {f:terminal}. En la pantalla puedes manejar el tuyo.

La animación sirve para una cosa muy concreta, que es ver *cómo* se da vuelta la curva. Pon la película desde el mes 176.

<div class="curva-viva"></div>

Fíjate en qué extremo se mueve más. El plazo largo se mueve mucho menos. El corto sube y baja como si la curva fuera una regla sujeta por la punta. La curva no se da vuelta porque caigan las tasas largas, sino porque las cortas suben hasta pasarlas. Las líneas tenues son los doce meses anteriores. Después detente en el 209, cambia el modelo a spline y mira solo el panel de la derecha.

## ¿Esto anuncia una recesión?

En nuestro país inventado, no. No le pusimos recesiones, y una curva al revés no anuncia nada.

En el mundo real la relación existe y se ha estudiado mucho para Estados Unidos. Aun así, el gráfico no la muestra. Después de aquel agosto de 2019 hubo una recesión, que empezó en febrero de 2020 y la trajo una pandemia. ¿Cuenta como acierto? Depende de a quién le preguntes, y el gráfico no puede decidirlo.

Lo que sí puedes escribir debajo es lo que la curva contiene. En el mes 209 las tasas forward bajaban de casi 9% a cerca de 5% en dos años. Eso dice que quienes prestaban a plazos largos aceptaban tasas mucho más bajas que las de ese día. Una parte es lo que esperan y otra es lo que cobran por el riesgo de esperar. Separarlas exige otro modelo.

## Tu versión

El Tesoro de Estados Unidos publica su curva todos los días y sus datos son públicos. Baja un año, ajusta las tres piezas y elige tres fechas. Antes de dibujar, escribe qué esperas encontrar en cada una. Si prefieres otro tema, busca una medida que dependa de un número y cambie en el tiempo: el salario según la edad, el consumo de luz según la hora, el precio de un auto según sus años de uso. Todas son curvas que se mueven.

## Antes de entregar

- [ ] ¿El plazo está en el eje como número, con sus distancias verdaderas?
- [ ] ¿Se ven los datos observados además de la línea del modelo?
- [ ] ¿Dije qué modelo es y cuánto se equivoca?
- [ ] ¿Miré la tasa forward antes de confiar en una curva suave?
- [ ] ¿Probé el modelo en datos que no había visto?
- [ ] Si proyecté, ¿se ve la franja y no solo la línea?
- [ ] ¿Cada parámetro tiene su unidad?
- [ ] ¿El mapa usa un solo tono y cada fecha destacada se encuentra en él?
- [ ] ¿El título sale de los datos observados y se puede contar?
- [ ] ¿Evité anunciar una recesión que el gráfico no muestra?
- [ ] ¿Está dicho que los datos son simulados?

Hasta aquí el tiempo estuvo en casi todos los desafíos. El último lo deja a un lado. Es una bolsa completa mirada en un solo día, con cientos de empresas que caben en una pantalla porque cada una ocupa justo lo que pesa.

## Ejercicios

1. Repite el ajuste con $\lambda = 0{,}03$ y con $\lambda = 0{,}12$.
    a. ¿En qué plazo queda la joroba en cada caso?
    b. ¿Cambia el error típico? ¿Y la tasa forward de hoy?
2. Quita el dato a 120 meses y vuelve a ajustar el mes 240 con los dos métodos. ¿Qué tasa a 10 años predice cada uno?
3. Dibuja en el tiempo los tres pesos en vez de las nueve tasas.
    a. ¿Se ven los dos episodios?
    b. ¿A quién le mostrarías este gráfico y a quién el del capítulo?
4. Cambia el eje vertical del mapa a escala logarítmica. ¿Qué plazos ganan espacio y qué parte de la historia se ve mejor?
5. Prueba Svensson con otros valores de $\lambda_2$, de 0,01 a 0,5.
    a. ¿Alguno le gana a Nelson-Siegel en el punto escondido?
    b. Con 0,01, mira los cuatro pesos del mes 240. ¿Se pueden seguir leyendo como nivel y pendiente?
6. Más difícil: proyecta doce meses desde el mes 200 y compara con lo que pasó. ¿La tasa a 1 mes quedó dentro de la franja? Repite desde otros meses y cuenta cuántas veces acierta.

## Para seguir leyendo

El artículo de Diebold y Li explica por qué las tres piezas se pueden leer como nivel, pendiente y curvatura, y las usa para proyectar. El de Diebold, Rudebusch y Aruoba le agrega el filtro de Kalman. El de Alfaro, Becerra y Sagner aplica el mismo modelo a Chile.

- Alfaro, R., Becerra, S. y Sagner, A. (2011). [Estimación de la estructura de tasas nominales de Chile: aplicación del modelo dinámico Nelson-Siegel](https://ideas.repec.org/a/chb/bcchec/v14y2011i3p57-74.html). *Economía Chilena*, 14(3), 57–74.
- Diebold, F. X. y Li, C. (2006). [Forecasting the term structure of government bond yields](https://www.nber.org/papers/w10048). *Journal of Econometrics*, 130(2), 337–364.
- Diebold, F. X., Rudebusch, G. D. y Aruoba, S. B. (2006). [The macroeconomy and the yield curve: a dynamic latent factor approach](https://www.nber.org/papers/w10616). *Journal of Econometrics*, 131(1-2), 309–338.
- Estrella, A. y Mishkin, F. S. (1998). [Predicting U.S. Recessions: Financial Variables as Leading Indicators](https://doi.org/10.1162/003465398557320). *The Review of Economics and Statistics*, 80(1).
- Nelson, C. R. y Siegel, A. F. (1987). [Parsimonious Modeling of Yield Curves](https://doi.org/10.1086/296409). *The Journal of Business*, 60(4).
- Svensson, L. E. O. (1994). [Estimating and Interpreting Forward Interest Rates: Sweden 1992-1994](https://www.nber.org/papers/w4871). NBER, documento de trabajo 4871.

**Fuentes de la historia.** La caída del 14 de agosto de 2019: [PBS NewsHour](https://www.pbs.org/newshour/economy/dow-slumps-800-points-as-bond-yield-spooks-investors). La tesis de Harvey: [NPR](https://www.npr.org/sections/money/2018/08/09/637226188/the-og-yield-curve-whisperer).

**Datos.** Simulados para este libro con semilla fija, con el guion `simular.py`. No describen a Chile ni a ningún otro país.

Código completo: [cap16.R](codigo/cap16.R) y [cap16.py](codigo/cap16.py). Datos: [tasas.csv](datos/tasas.csv).
