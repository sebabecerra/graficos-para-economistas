# Un gráfico es un argumento {#a-chart-is-an-argument}

En 1786, un ingeniero y economista escocés llamado William Playfair publicó en Londres un atlas sin mapas. Tenía 44 láminas y casi todas mostraban lo mismo: cómo habían cambiado, año tras año, el comercio y las cuentas de Inglaterra, dibujados como líneas. Hoy nos parece natural que el tiempo avance hacia la derecha y el dinero hacia arriba. En ese momento había que explicarlo.

Una sola lámina era distinta. Playfair quería mostrar el comercio de Escocia, pero no tenía la serie de años. Tenía un año, 1781, y 17 lugares con los que Escocia comerciaba. Sin tiempo no había línea posible, así que dibujó una barra por cada importación y otra por cada exportación. Se la suele considerar el primer gráfico de barras, y nació porque faltaban datos para hacer otra cosa.

La historia tiene una lección que atraviesa este libro. Playfair no partió de un tipo de gráfico, partió de algo que quería mostrar, y la forma vino después. Hoy hacemos lo contrario. El programa ofrece un menú de formas, elegimos una, y recién cuando el gráfico está listo nos preguntamos qué dice. A veces descubrimos que no dice nada.

En este capítulo tomamos una tabla con 16 filas y dos columnas de números, y la mostramos de varias maneras. Los datos no van a cambiar en ningún momento. Lo que va a cambiar, y mucho, es lo que entiende quien los mira.

## Una tabla y sus preguntas

Nuestra tabla es la posición final de la Liga de Primera de Chile en 2026. Elegimos fútbol por una razón práctica: un ranking de equipos tiene la misma estructura que un ranking de bancos por morosidad o de países por inflación, y es más fácil discutirlo sin que la economía se meta en el medio. No hace falta saber de fútbol. Cada equipo jugó 30 partidos y acumuló puntos. El que suma más es el campeón y los dos últimos bajan de división. Si dos equipos empatan en puntos, decide la **diferencia de goles**, es decir, los goles a favor menos los goles en contra.

<<datos>>

Antes de dibujar nada, conviene reconocer lo que la tabla ya hace bien. Si alguien pregunta cuántos puntos obtuvo Coquimbo Unido, la respuesta aparece en un par de segundos y es exacta. Ningún gráfico mejora eso. Las tablas están hechas para **buscar** un valor.

Supongamos ahora que la pregunta es otra: ¿fue parejo el campeonato? La respuesta está en los mismos números, pero para encontrarla habría que restar cada fila de la siguiente y recordar quince resultados. Casi nadie lo hace. Cuando lo que importa es un patrón, una comparación o una excepción, la tabla contiene la respuesta y al mismo tiempo la esconde. Ahí empieza el trabajo de un gráfico.

## El gráfico que sale solo

El camino más corto es entregarle al programa la columna de equipos y la de puntos, y pedirle barras.

<<primero>>

[[primero|Puntos por equipo, con las opciones que trae el programa.]]

El código corre sin errores, y eso suele darnos una confianza que no merece. El programa comprobó que las instrucciones estuvieran bien escritas. No comprobó que alguien pudiera entender el resultado. En la figura {f:primero} los nombres de los equipos se superponen hasta volverse ilegibles. Las barras siguen el orden alfabético, porque el programa no sabe que esto es una competencia, y con eso el ranking desaparece. Tampoco hay título, de modo que un lector que reciba solo la imagen no tiene cómo saber qué se está midiendo ni de qué año se trata.

Son fallas fáciles de corregir. Si ponemos las barras en horizontal, los nombres caben. Si respetamos el orden de la tabla, vuelve el ranking. Y si escribimos cada valor al final de su barra, el eje ya no aporta nada y se puede borrar.

<<neutro>>

[[neutro|Los mismos datos, ordenados y legibles.]]

La figura {f:neutro} es otra cosa. Se lee de arriba abajo sin esfuerzo y no contiene ningún error. Podría ir en un informe y nadie la objetaría.

Tampoco la recordaría nadie. Su título, "Puntos por equipo", es el nombre de una columna. Las 16 barras tienen el mismo color y la misma importancia, de modo que el gráfico entrega los datos ordenados y le deja al lector el trabajo de descubrir si ahí hay algo interesante. Vamos a llamar **neutro** a este tipo de gráfico. Es útil para explorar, cuando somos nosotros quienes todavía buscamos. Como forma de comunicar se queda a mitad de camino, y una buena parte de los informes económicos se detiene justamente en este punto.

## Los mismos datos, tres lectores

Lo que le falta a la figura {f:neutro} no está en el código. Le falta decidir para quién es.

Pensemos en tres personas que la reciben. Un hincha quiere saber quién ganó y por cuánto. Para él la noticia está en la primera fila: Colo Colo terminó con 65 puntos, 8 más que Universidad de Chile. Quien organiza el campeonato mira el conjunto, porque un torneo en que todos tienen opciones hasta el final llena más estadios. A esa persona le interesan las distancias entre equipos. Un periodista, en cambio, va a buscar la historia en el fondo de la tabla, donde se decide quién desciende.

| Quién mira | Qué se pregunta | Qué podría decir el gráfico |
|:--|:--|:--|
| Hincha | ¿Quién ganó? | Colo Colo fue campeón con 8 puntos de ventaja |
| Organizador del torneo | ¿Fue parejo? | Tres equipos jugaron otro campeonato |
| Periodista | ¿Cuál es la historia? | Unión La Calera descendió con los mismos puntos que Cobresal |

Table: (\#tab:c01msj) Una tabla de datos, tres públicos, tres mensajes.

Las frases de la última columna de la tabla {t:msj} se parecen en algo. Son oraciones completas, tienen verbo y podrían ser falsas. "Puntos por equipo" no puede ser falso, y por eso mismo no informa. A una frase así, que afirma algo discutible y lo acompaña de evidencia, la llamamos **argumento**, y de ahí viene el título del capítulo. Un gráfico terminado es un argumento cuya evidencia está a la vista.

De esto sale una prueba que usaremos muchas veces. Antes de seguir afinando un gráfico, escribe en una frase lo que quieres que alguien recuerde de él. Esa frase será el título. Si no logras escribirla, el problema no es de diseño: todavía no sabes qué encontraste, y conviene volver a los datos.

Puedes comprobarlo aquí. Los datos son siempre los mismos y solo cambia la pregunta.

<div class="argumento-vivo"></div>

## Dirigir la mirada

Una vez que sabemos qué decir, hay que lograr que se vea. El recurso más rápido es el color, y funciona por contraste: una barra azul se distingue de inmediato entre barras grises, y se pierde entre barras de 16 colores. Por eso conviene proceder en dos pasos. Primero se apaga todo y después se enciende solo aquello que sostiene la frase.

Como vamos a repetir la operación con distintos mensajes, la escribimos una sola vez como función. Recibe los equipos que queremos destacar, sus colores, el título y una bajada, que es la línea más pequeña bajo el título.

<<funcion>>

Empecemos por el mensaje del organizador. Queremos que se vea que los tres primeros se separaron del resto.

<<lideres>>

[[lideres|El mensaje para quien organiza el torneo.]]

Las barras de la figura {f:lideres} miden exactamente lo mismo que las del gráfico neutro. Cambiaron una frase y el color de tres rectángulos, y sin embargo ahora lo primero que se percibe es el escalón entre Universidad Católica, con 55 puntos, y Everton, con 44.

La bajada agrega algo que era difícil notar en la tabla. Entre el tercero y el cuarto hay 11 puntos, y entre el cuarto y el decimoquinto hay otros 11. Un solo paso del ranking equivale a los once siguientes juntos. Este tipo de hallazgo es frecuente: uno cree que dibuja para mostrar lo que ya sabía, y al buscar la frase precisa termina entendiendo mejor los datos.

Es tentador aprovechar el impulso y marcar también a los equipos que descendieron. No conviene. Con dos mensajes en la misma figura la mirada va de uno a otro y no se queda con ninguno. Si hay dos cosas que decir, es mejor hacer dos gráficos.

## Poner la evidencia a la vista

El mensaje del periodista es más exigente. Cobresal y Unión La Calera terminaron con 33 puntos, uno se mantuvo en la división y el otro bajó. Si nos limitamos a pintar las dos barras, el lector verá dos rectángulos idénticos bajo un título que afirma que corrieron suertes distintas. El gráfico plantearía una pregunta sin responderla.

La respuesta está en la columna que hasta ahora no habíamos usado. Cobresal terminó con una diferencia de goles de −11 y Unión La Calera con −16. Cinco goles, repartidos en 30 partidos, separaron a uno del otro. Si el título depende de ese dato, el dato tiene que aparecer, y el mejor lugar es junto a las barras, donde el ojo ya va a estar.

<<final>>

[[final|El mensaje para el periodista, con la evidencia que lo sostiene.]]

En la figura {f:final} usamos dos colores y no uno, porque los dos equipos tuvieron destinos distintos y el color ayuda a separarlos. Universidad de Concepción también descendió, con 26 puntos, y quedó en gris porque el título habla del empate. Sigue en el gráfico, eso sí, y cualquiera puede verla. Destacar algo no obliga a esconder el resto.

Vale la pena volver un momento a la figura {f:primero}. Entre esa imagen y esta no hay un solo dato nuevo ni una técnica sofisticada. Hay una decisión sobre qué decir, tomada antes de tocar los colores.

## Argumentar no es manipular

Llegados aquí es razonable tener una duda. Si con los mismos datos se pueden contar tres historias, ¿qué impide contar una falsa?

Consideremos un truco muy común. En la figura {f:eje} las barras son las mismas y los números escritos son correctos. Lo único distinto es que, en el panel de la derecha, el eje parte en 25 y no en cero.

<<eje>>

[[eje|El primero y el último de la tabla, con el eje desde cero y con el eje cortado.]]

Colo Colo obtuvo 65 puntos y Universidad de Concepción 26, es decir, el campeón sumó dos veces y media los puntos del último. A la izquierda, las barras respetan esa proporción. A la derecha, una mide 40 unidades y la otra apenas 1, así que el ojo ve una diferencia de cuarenta veces. Nadie escribió una cifra falsa, y aun así el dibujo miente. En el [capítulo 2](#how-the-eye-reads) veremos por qué el ojo cree antes en el largo que en el número.

La diferencia entre argumentar y manipular está en lo que el lector puede comprobar. Elegir un mensaje es parte del oficio, y todo gráfico lo hace, incluso el que se declara neutral, que simplemente eligió no decir cuál es el suyo. Lo que no es legítimo es impedir que otro llegue a una conclusión diferente. Destacar tres equipos y dejar a los otros trece a la vista es argumentar. Eliminarlos porque debilitan la historia es manipular. Lo mismo ocurre con un título que afirma más de lo que muestran los datos, o con una figura que no dice de dónde salieron.

Una forma de ponerse a prueba es imaginar que el gráfico lo recibe la persona que más en desacuerdo está con nosotros. Esa persona puede discutir la conclusión, y está en su derecho. Lo que no debería poder decir es que le ocultamos algo.

En economía esto importa más que en el fútbol. Un ranking de bancos mal dibujado puede inquietar a los depositantes de una institución sana, y una inflación con el eje cortado puede parecer una crisis o parecer calma, según convenga. Volveremos sobre ese límite en el capítulo 10, cuando el gráfico trate de un futuro que nadie conoce, y en el 16, cuando el problema sea lo que no se puede mostrar.

## Cuándo no hace falta un gráfico

El primer mensaje de la tabla {t:msj} quedó sin dibujar, y fue a propósito. "Colo Colo fue campeón con 8 puntos de ventaja" se entiende completo al leerlo. Un gráfico ocuparía media página para repetirlo.

Con lo visto en el capítulo se puede plantear una regla sencilla. Un número solo se escribe en una frase. Un conjunto de valores exactos que alguien va a consultar se entrega en una tabla. Cuando lo que importa es la relación entre los valores, un patrón, una comparación o una excepción, se hace un gráfico. En un informe corto suelen convivir las tres cosas, y parte del trabajo consiste en repartirlas bien.

## Antes de entregar

Estas preguntas resumen el capítulo. Las usaremos como lista de revisión en el resto del libro, y en cada capítulo agregaremos algunas propias del tema.

- [ ] ¿Puedo decir el mensaje en una frase con verbo, y esa frase es el título?
- [ ] ¿Sé quién lo va a mirar y qué tiene que decidir?
- [ ] ¿Hay una sola idea, marcada con color, y el resto queda en segundo plano?
- [ ] ¿El orden ayuda a comparar?
- [ ] ¿Todo lo que afirma el título se puede comprobar en la figura?
- [ ] ¿Están la unidad, la fuente y la fecha?
- [ ] ¿Una frase o una tabla no lo harían mejor?

Hay una pregunta que la lista todavía no incluye. Supusimos que el lector ve en las barras lo mismo que nosotros, y que distingue un azul de un naranjo aunque el informe se imprima en blanco y negro. No siempre es así. El capítulo siguiente trata de cómo lee el ojo, qué compara bien y en qué se equivoca.

## Ejercicios

1. Busca un gráfico en la prensa económica de hoy.
    a. Escribe su conclusión en una frase con verbo. ¿Coincide con el título?
    b. ¿Para quién parece estar hecho? ¿Qué cambiarías si lo fuera a leer otra persona?
    c. ¿Hay algo que el título afirme y que no se pueda comprobar en la figura?
2. Ñublense terminó octavo, en la mitad superior de la tabla, con una diferencia de goles de −7.
    a. Dibuja la diferencia de goles de los 16 equipos. ¿Qué haces con el cero?
    b. Escribe un título para lo que encuentres y destaca lo que haga falta.
    c. Everton y Coquimbo Unido empataron en 44 puntos. ¿Es una historia tan buena como la de Cobresal y Unión La Calera? ¿Por qué?
3. Imagina que los 16 equipos son bancos y que los puntos miden su solvencia.
    a. Escribe un título para un regulador, uno para un inversionista y uno para un cliente.
    b. ¿Cuál de esos gráficos no publicarías, aunque los datos fueran correctos?

## Para seguir leyendo

El artículo de Schwabish (2014) está escrito para economistas y es la mejor continuación de este capítulo: toma gráficos ya publicados y los rediseña. El libro de Tufte (2001) es el clásico sobre la honestidad de los gráficos y de ahí viene buena parte de lo que hoy se considera buen gusto en el tema, aunque algunas de sus recomendaciones son más estrictas de lo que un informe necesita. Knaflic (2015) trabaja con ejemplos de empresas y desarrolla con más detalle la idea de decidir el mensaje antes que la forma.

- Knaflic, C. N. (2015). *Storytelling with Data*. Wiley.
- Schwabish, J. A. (2014). [An Economist's Guide to Visualizing Data](https://doi.org/10.1257/jep.28.1.209). *Journal of Economic Perspectives*, 28(1), 209-234.
- Tufte, E. R. (2001). *The Visual Display of Quantitative Information*, 2.ª edición. Graphics Press.

**Fuentes de los datos y de la historia.** Tabla final de la Liga de Primera 2026: [La Tercera](https://www.latercera.com/el-deportivo/noticia/quien-descendio-que-equipos-van-a-copas-interncionales-revisa-como-quedo-la-tabla-de-la-liga-de-primera/) y [Pasión de Hincha](https://pasiondehincha.cl/resultados-fecha-30-asi-termino-la-liga-de-primera-2026/). Sobre Playfair: [M. Friendly, *HistDataVis*, capítulo 5](https://friendly.github.io/HistDataVis/ch05-playfair.html), y [Wikipedia, William Playfair](https://en.wikipedia.org/wiki/William_Playfair).

Código completo: [cap01.R](codigo/cap01.R) y [cap01.py](codigo/cap01.py). Datos: [liga_2026.csv](datos/liga_2026.csv).
