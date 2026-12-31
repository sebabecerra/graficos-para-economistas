# El desafío del embudo del petróleo {#oil-funnel}

Empieza por el final. Este es el gráfico que vas a hacer.

[[final|El crudo que pasa por Ormuz, desde los países que lo venden hasta los que lo compran.]]

La forma se entiende en un segundo. Hay países que venden, hay países que compran y entre ellos hay una puerta angosta por la que tiene que pasar todo. El ancho de cada cinta dice cuánto. Ninguna función de ggplot2 ni de matplotlib lo dibuja, y no vas a encontrar un `geom_embudo` en ninguna parte.

La idea de que el ancho de una línea sea la cantidad tiene historia. Charles Minard la usaba en sus mapas de mercaderías a mediados del siglo XIX. En 1898 un ingeniero irlandés, el capitán Matthew Sankey, dibujó así el calor de una máquina de vapor: un río que entra ancho a la caldera y pierde un brazo en cada desperdicio. Su apellido le quedó a la familia completa, los **diagramas de Sankey**. El nuestro es un pariente con una garganta al medio.

En los capítulos anteriores mejoramos gráficos que el programa ya sabía hacer. En esta parte del libro cambia el trato: cada capítulo muestra un gráfico terminado, de esos que hacen preguntar *¿y eso cómo se hace?*, y te desafía a construirlo. Todos vienen de proyectos reales. El original de este está [en línea](https://sebabecerra.github.io/oil-price/exports/), programado en otro lenguaje. La forma es la misma y aquí usamos los datos del primer semestre de 2025.

## Qué lo hace difícil

Mira la figura {f:final} como si tuvieras que dictársela a alguien por teléfono. Aparecen cuatro problemas.

1. **La cantidad tiene que estar en el ancho dos veces.** Cada cinta parte ancha arriba y termina angosta en la garganta. Las proporciones deben ser las mismas en los dos lados, o el gráfico miente.
2. **Los bordes son curvas.** Con rectas parece una estrella rota.
3. **Lo de arriba y lo de abajo tienen que calzar.** La garganta mide lo mismo por los dos lados, porque todo lo que entra sale.
4. **Hay quince nombres y poco espacio.** Las cintas de Catar y de "Otros" son más angostas que su propio nombre.

Fíjate en que solo el segundo es un problema de dibujo. Los demás son de aritmética, y se resuelven antes de abrir el gráfico.

## Inténtalo primero

Toma un papel y dibuja una sola cinta. Marca los puntos que necesitarías para que el computador la repita. Después abre las pistas de a una, solo si te trabas.

<details>
<summary>Pista 1: ¿qué es una cinta para el computador?</summary>

Un polígono. Una lista de puntos que baja por el borde izquierdo y vuelve a subir por el derecho. `geom_polygon()` en R y `ax.fill()` en Python rellenan cualquier lista de puntos.

</details>

<details>
<summary>Pista 2: ¿dónde empieza cada cinta?</summary>

Donde terminó la anterior, más un espacio. Es una suma acumulada. Hay que hacerla dos veces, una para el borde ancho y otra para la garganta, donde el espacio es cero.

</details>

<details>
<summary>Pista 3: ¿de dónde sale la curva?</summary>

De cuatro puntos: el de partida, el de llegada y dos que tiran de la línea sin tocarla. Es lo que haces en un programa de dibujo cuando arrastras las manillas de una curva. Se llama **curva de Bézier** y son dos líneas de código.

</details>

## Primero, que las cuentas calcen

La EIA publica el origen y el destino del crudo de seis pasos marítimos. Partimos por uno.

<<datos>>

Los orígenes suman 14,73 millones de barriles diarios y los destinos 14,76. La diferencia es redondeo de la fuente, y en adelante hablamos de 14,7. Es la primera prueba y no es un trámite, porque un embudo con dos totales de verdad distintos no se puede dibujar.

Un detalle que importa: en el [capítulo 9](#interactivity) dijimos que por Ormuz pasaban 20,9 millones. Aquella cifra incluía gasolina, diésel y otros productos. Esta cuenta solo crudo y condensado, que es lo que se puede seguir de país a país.

## La pieza que reparte el ancho

La función que sigue recibe cantidades y devuelve dónde empieza y dónde termina cada una. Las cantidades se reparten lo que queda después de descontar los espacios. La usamos dos veces: 720 unidades de ancho con espacios de 18 para el borde, y 302 unidades sin espacios para la garganta. Las unidades son arbitrarias y solo importa la proporción.

<<repartir>>

La primera fila es el borde izquierdo de cada cinta y la segunda, el derecho. En la garganta, cada cinta empieza justo donde terminó la anterior. Arriba quedan separadas. Con eso los problemas 1 y 3 están resueltos sin haber dibujado nada.

## La pieza que curva

Una curva de Bézier mezcla cuatro puntos con pesos que cambian a medida que avanza `t`, de 0 a 1. Al principio manda el primero y al final manda el último. Los dos del medio tiran.

<<bezier>>

La cinta son dos curvas, una por cada borde, y la segunda se recorre al revés para cerrar la figura. Compara con lo que saldría uniendo los mismos puntos con rectas.

<<curva>>

[[curva|La misma cinta con bordes rectos y con curvas de Bézier. Los puntos amarillos son los cuatro que definen el borde izquierdo.]]

El truco está en los puntos 2 y 3 de la figura {f:curva}. El 2 queda justo debajo del 1 y el 3 justo encima del 4, así que la curva sale vertical y llega vertical. Por eso la cinta parece fluir, y por eso las cintas de arriba y las de abajo se continúan al otro lado de la garganta.

Mueve los valores 0,42 y 0,74 y mira qué pasa. Si los dos se acercan a 0,5 la curva se vuelve abrupta. No hay un valor correcto. Hay que probar.

## La pieza que acomoda los nombres

Queda el cuarto problema. Si cada nombre va centrado sobre su cinta, los de la derecha se enciman. Los corremos lo menos posible: cuando dos vecinos están demasiado cerca, cada uno cede la mitad de lo que falta, y repetimos hasta que nadie choque.

<<separar>>

Es una solución modesta y sirve para muchos gráficos, como los nombres al final de varias líneas. En el [capítulo 14](#fund-network) vuelve la misma idea, empujar lo que está muy cerca, aplicada a cientos de puntos a la vez.

## El embudo completo

Ahora sí, a dibujar. La función recorre los dos lados. Para cada uno reparte los anchos, dibuja las cintas y escribe los nombres. Los destinos son lo mismo que los orígenes, dados vuelta.

<<embudo>>

Con la función lista, el gráfico del comienzo son unas pocas líneas. La mitad se va en el título, el subtítulo y la fuente.

<<final>>

El título es una suma que el lector no tiene por qué hacer. China, India, Corea del Sur, Japón y el resto de Asia y Oceanía compran 13,2 de los 14,7 millones, un 89%. El verde y el rojo separan los dos lados y nada más, y por si alguien no los distingue también están las palabras "origen" y "destino".

[[lado|A la izquierda, el gráfico original. A la derecha, el que produce este código.]]

Ponlos uno al lado del otro. La forma es la misma. Los números cambian un poco porque el original usa el primer trimestre de 2025 y aquí tenemos el semestre. También cambiamos tres cosas a propósito: el orden, que va de mayor a menor para que se note quién manda; el título, que dice la conclusión; y los nombres de las cintas angostas, que en el original se tocan y aquí pasan por `separar`.

## El nivel siguiente: seis embudos

Aquí se paga el trabajo de haber escrito funciones. El [original](https://sebabecerra.github.io/oil-price/chokepoints/) tiene un menú para elegir el paso. En una página impresa los mostramos todos juntos, y basta con llamar seis veces a la misma función.

<<todos>>

[[todos|Origen y destino del crudo en seis pasos marítimos.]]

Seis embudos juntos cuentan algo que uno solo no podía. La mitad del crudo que cruza los estrechos daneses es ruso, y el principal destino de lo que pasa por ahí es India, que está al otro lado del mundo. En los estrechos turcos manda Kazajistán, un país sin salida al océano.

Con seis paneles hubo que renunciar a algo. Solo llevan nombre las cintas de 8% o más, y el subtítulo lo avisa. La versión que se toca no tiene ese límite.

<div class="embudo-vivo"></div>

## Lo que este gráfico no dice

Elige "Suma de los pasos" en el menú. Sale un embudo precioso, y es una trampa.

Muestra la parte de cada paso en el total de los ocho que sigue la EIA. El problema es que ese total no existe. Un barril que sale del golfo Pérsico hacia China cruza Ormuz *y* Malaca, y ahí está contado dos veces. Los porcentajes suman 100 y aun así no son partes del petróleo del mundo. En el capítulo 9 descartamos el árbol de áreas por esta misma razón.

La regla sirve para todos los gráficos de flujo: **el ancho solo significa algo si las cintas se pueden sumar**. En Ormuz se puede, porque cada barril tiene un solo origen y un solo destino. Entre pasos, no.

Hay un segundo límite, más sutil. El embudo dice cuánto sale de Irak y cuánto llega a China. No dice cuánto del crudo de Irak va a China. Para eso habría que cruzar los dos lados, y la fuente no lo publica en este formato. Si alguien pregunta, la respuesta honesta es "con este gráfico no se puede saber".

## Tu versión

El desafío termina cuando hagas uno con otros datos. Sirve cualquier cosa que venga de varios lados, pase por un punto y salga hacia otros: los ingresos y los gastos del Estado, tu sueldo y en qué se va, los fondos de una universidad. Antes de dibujar, comprueba que los dos lados sumen lo mismo. Si no suman, falta una cinta, y suele ser la más interesante. En las cuentas del Estado se llama déficit.

## Antes de entregar

- [ ] ¿Las cintas se pueden sumar, o hay algo contado dos veces?
- [ ] ¿Los dos lados dan el mismo total, y ese total está escrito?
- [ ] ¿El ancho de cada cinta es proporcional en los dos extremos?
- [ ] ¿Se leen todos los nombres, o se avisa cuáles faltan?
- [ ] ¿Se entiende sin distinguir el verde del rojo?
- [ ] ¿El título dice algo que el lector tendría que haber sumado?

La figura de este capítulo tenía quince cintas que repartir. La del próximo tiene un siglo y medio de años, uno por uno, y todos quieren que se lea su nombre.

## Ejercicios

1. Cambia el orden de los países, de mayor a menor, por orden alfabético.
    a. ¿Qué se pierde? ¿Se gana algo?
    b. El original usa el orden alfabético. ¿Para qué lector sería mejor?
2. Dibuja el embudo de los estrechos turcos con la función `embudo` y ponle un título que diga una conclusión.
3. Haz el mismo dato de Ormuz con dos gráficos de barras, orígenes y destinos.
    a. ¿En cuál se comparan mejor Irán y Kuwait? Acuérdate del [capítulo 2](#how-the-eye-reads).
    b. ¿Qué dice el embudo que las barras no dicen? ¿Cuándo elegirías cada uno?
4. Más difícil: colorea de otro tono las cintas de los países de Asia y pon el resto en gris. ¿El título se entiende más rápido?

## Para seguir leyendo

Schmidt cuenta la historia de estos diagramas, de la máquina de vapor a la contabilidad ambiental. El informe de la EIA explica cada estrecho y qué rutas alternativas existen.

- Kennedy, A. B. W. y Sankey, H. R. (1898). [The Thermal Efficiency of Steam Engines](https://doi.org/10.1680/imotp.1898.19100). *Minutes of the Proceedings of the Institution of Civil Engineers*, 134.
- Schmidt, M. (2008). [The Sankey Diagram in Energy and Material Flow Management. Part I: History](https://doi.org/10.1111/j.1530-9290.2008.00004.x). *Journal of Industrial Ecology*, 12(1).

**Datos.** U.S. Energy Information Administration (2026): [World Oil Transit Chokepoints](https://www.eia.gov/international/content/analysis/special_topics/World_Oil_Transit_Chokepoints), figuras 3, 5, 7, 9, 11 y 14, primer semestre de 2025, con seguimiento de barcos de Vortexa. Cada lado muestra los siete lugares mayores y junta el resto en "Otros".

Código completo: [cap11.R](codigo/cap11.R) y [cap11.py](codigo/cap11.py). Datos: [flujos_estrechos.csv](datos/flujos_estrechos.csv).
