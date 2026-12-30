# Cómo lee el ojo {#how-the-eye-reads}

A comienzos de los años ochenta, los estadísticos William Cleveland y Robert McGill hicieron un experimento que cualquiera podría repetir en una sala de clases. Tomaron conjuntos de cinco números y dibujaron cada uno dos veces, una como torta y otra como barras. Después se los mostraron a 54 personas y les pidieron que dijeran cuál de los cinco valores era el más grande y qué porcentaje de ese valor representaba cada uno de los demás.

Los números eran los mismos en ambas versiones, así que un lector perfecto habría respondido igual. Las personas no lo hicieron: se equivocaron bastante más con las tortas. El resultado se publicó en 1984 y cambió la forma en que se discute este tema, porque hasta entonces la elección entre una torta y unas barras era asunto de gustos. Desde ahí hay evidencia.

En el capítulo anterior dejamos una pregunta pendiente. Supusimos que el lector ve en las barras lo mismo que nosotros. Ahora vamos a revisar ese supuesto. Un gráfico convierte números en formas, y quien lo mira tiene que hacer el camino de vuelta, desde la forma hasta el número. Hay formas que permiten un regreso casi exacto y otras que pierden el dato en el trayecto.

## Cinco bancos y una torta

Para juzgar un gráfico conviene conocer la respuesta de antemano. Por eso en este capítulo usamos datos inventados: cinco bancos, del Banco 1 al Banco 5, con cuotas de mercado parecidas.

<<datos>>

Las diferencias son de uno o dos puntos. Es el caso difícil y también el más común, porque en economía casi todo lo interesante ocurre en diferencias pequeñas: una tasa que sube un cuarto de punto, un desempleo que pasa de 8,5 a 8,9%.

Las cuotas suman 100, son partes de un total, y la costumbre dice que eso se dibuja con una torta.

<<primero>>

[[primero|Cuota de mercado de cinco bancos, como torta.]]

Intenta responder con la figura {f:primero} quién es más grande, el Banco 1 o el Banco 4. La diferencia es de un punto y la torta no la deja ver. Para buscarla tuviste que mirar un color, ir a la leyenda, volver a la torta, repetir todo con el segundo banco y recién entonces comparar dos ángulos que apuntan en direcciones distintas. Son cuatro trabajos para una pregunta, y al final queda la duda.

Los cinco colores tampoco ayudaron. El color es el recurso más llamativo que tenemos, y aquí lo gastamos en repetir lo que ya decía la letra.

## Una escala de precisión

Cleveland y McGill compararon también otras formas, y con sus resultados y lo que se sabía de percepción propusieron un orden, de la más precisa a la menos precisa. En 2010, Jeffrey Heer y Michael Bostock repitieron parte del trabajo con participantes en línea y obtuvieron un orden muy parecido. La tabla {t:rank} lo resume.

| Lugar | Cómo se muestra el número | Dónde aparece |
|--:|:--|:--|
| 1 | Posición en una misma escala | Puntos, líneas |
| 2 | Largo | Barras, barras apiladas |
| 3 | Ángulo | Tortas |
| 4 | Área | Burbujas, mapas de árbol |
| 5 | Intensidad del color | Mapas de calor |

Table: (\#tab:c02rank) De la lectura más precisa a la menos precisa. Versión simplificada de Cleveland y McGill (1984).

La primera fila habla de **posición en una misma escala**. Es lo que haces al leer un termómetro: miras dónde está la marca, y todas las marcas comparten la misma regla. La segunda habla de **largo**, que es lo que comparas cuando pones dos lápices uno junto al otro. Las barras que parten de una línea común ofrecen las dos cosas a la vez, porque basta ver dónde termina cada una. En una barra apilada solo el tramo de abajo conserva esa ventaja. Los demás flotan, y del largo hay que hacerse una idea sin tener dónde apoyarlo.

Más abajo, la lectura se vuelve aproximada. Notamos que un círculo es mayor que otro, pero nos cuesta decir si es el doble o el triple. Con los tonos de un color ocurre algo parecido: vemos que uno es más oscuro y nada más.

El orden no prohíbe ninguna forma. Un mapa de calor sirve para encontrar una zona caliente entre 300 celdas, y 300 barras no logran eso. Lo que se desprende de la tabla es una prioridad: **el dato más importante va en la forma más precisa que podamos darle**, y las formas menos precisas quedan para lo secundario.

No tienes por qué creerlo. Abajo hay una versión breve del experimento. Verás dos formas, nueve veces, y tendrás que estimar qué porcentaje de la grande representa la chica. Al final aparece tu error en cada tipo.

<div class="ojo-vivo"></div>

Si tu error con los círculos fue mayor que con las barras, te pasó lo mismo que a la mayoría. Si no, tampoco es raro, porque nueve respuestas son pocas y el azar pesa. El ejercicio 3 vuelve sobre eso.

## Por qué creemos en el largo

En el [capítulo 1](#a-chart-is-an-argument) vimos que cortar el eje de unas barras engaña aunque los números estén bien escritos. Ahora podemos decir por qué. La barra comunica por su largo, y el largo se percibe de un vistazo. El rótulo del eje hay que leerlo, y se lee después, si es que se lee. Para entonces la impresión ya está formada.

Con los bancos se ve bien, porque el corte parece inofensivo. Alguien quiere que se noten las diferencias, así que hace partir el eje en 16.

<<cortado>>

[[cortado|Las mismas cinco cuotas, con el eje cortado y desde cero.]]

En el panel izquierdo de la figura {f:cortado}, la barra del Banco 2 mide siete veces la del Banco 3. En los datos es apenas 1,35 veces mayor, como muestra el panel derecho. El primero cuenta que hay un banco dominante y uno que casi desaparece. El segundo, que son cinco bancos de tamaño parecido. Un regulador que recibiera uno u otro tomaría decisiones distintas.

De aquí sale una de las pocas reglas sin excepciones de este libro: las barras parten de cero. La regla no se extiende a todos los gráficos. Una línea y un punto comunican por posición y no por largo, de modo que pueden usar otro rango si la escala está clara. Es más, a veces conviene. Una inflación que se mueve entre 3 y 5%, dibujada desde cero, puede verse plana justo cuando está pasando algo.

::: {.aviso}
**Si es una barra, desde cero. Si es una línea, con criterio.** Cuando una serie no parte de cero, pregúntate si el rango elegido exagera un movimiento normal o esconde uno importante, y rotula la escala para que el lector también pueda preguntárselo.
:::

## Los tres trabajos del color

El color aparece último en la escala cuando se usa para medir, y sin embargo es lo primero que se ve. Por eso hay que decidir para qué está. Casi siempre cumple uno de tres trabajos, y cada uno pide una paleta distinta.

El primero es **distinguir categorías**, como bancos o países. Aquí queremos tonos diferentes, sin que uno parezca mayor que otro, y pocos. Pasados cinco o seis, el lector deja de recordar cuál era cuál. El segundo es **mostrar una magnitud**, por ejemplo la tasa de desempleo de cada región. Entonces conviene un solo tono que va de claro a oscuro, porque el orden se entiende sin leyenda. El tercero es **mostrar un desvío**, como estar sobre o bajo la meta de inflación. Para eso sirven dos tonos que se alejan de un centro neutro.

El error más conocido es usar los colores del arcoíris para una magnitud. Fue durante años la opción que traían muchos programas, y todavía se ve en mapas y en mapas de calor. Para entender qué tiene de malo necesitamos una herramienta: una función que tome un color y nos diga cómo se ve en una impresión en gris, y otra que haga lo mismo para una persona con daltonismo.

<<colores>>

La última línea prueba la función con un rojo y un verde. Para mucha gente son dos colores opuestos. Para quien no distingue bien el verde, terminan en dos tonos casi iguales de café. Volveremos a esto en un momento.

Antes, el arcoíris. Los cuatro paneles de la figura {f:mapa} muestran la misma superficie, que sube suavemente desde las esquinas hacia el centro. Piensa en un cerro visto desde arriba.

<<mapa>>

[[mapa|Una superficie suave, con arcoíris y con un solo tono, en color y en gris.]]

En el arcoíris aparecen anillos, como si el cerro tuviera escalones. No los tiene. El ojo ve un borde donde el color cambia de nombre, de celeste a amarillo o de amarillo a rojo, aunque el número haya cambiado muy poco. En gris es peor todavía: el centro, que es el máximo, queda tan oscuro como las esquinas, que son el mínimo. Alguien que imprima el informe en blanco y negro leerá un cerro como si fuera un cráter.

Con un solo tono, más oscuro significa más, en la pantalla y en el papel. En la práctica es una prueba útil para cualquier figura: conviértela a gris y mira si el mensaje sobrevive.

## Que lo vean todos

Cerca de 8% de los hombres y 0,4% de las mujeres de origen europeo tienen dificultad para distinguir el rojo del verde (Birch, 2012). En otras poblaciones la proporción cambia, pero el problema también existe. En una sala con 25 hombres, lo esperable es que haya uno o dos. Si presentas ante un comité, es probable que alguno de los presentes no vea tus colores como tú, y que no lo diga.

<<daltonismo>>

[[daltonismo|Dos series, con dos pares de colores, vistas con y sin deuteranopía simulada.]]

La fila de abajo de la figura {f:daltonismo} simula la **deuteranopía**, que es la falta de los conos sensibles al verde. Con rojo y verde no hay manera de saber cuál serie sube y cuál baja. Con azul y naranja se siguen distinguiendo, y por eso esos dos colores aparecen en todo este libro. La simulación es aproximada. Sirve para detectar problemas, no para saber qué siente otra persona.

Aun así, cambiar de par de colores es la mitad de la solución. La otra mitad, que es mejor, consiste en no depender del color. Si el nombre de cada serie está escrito junto a su línea, el gráfico funciona para todos y además nos ahorramos la leyenda, que obligaba al lector a ir y volver.

## De vuelta a los bancos

Ya podemos juzgar la torta con algo más que una opinión. Dibujamos las cinco cuotas de cuatro maneras, con un solo color y siempre del Banco 1 al Banco 5, para no dar pistas con el orden.

<<final>>

[[final|Los mismos cinco números, leídos por ángulo, área, color y largo.]]

Busca el segundo banco más grande en cada panel de la figura {f:final}. En las barras tardas un instante: es el Banco 4. En la torta, en los círculos y en los colores tienes que ir comparando de a pares, y quizás no quedas seguro. Las cifras son idénticas en los cuatro. Lo único que cambió es el camino de vuelta.

¿Hay que desterrar la torta? No. Funciona con dos o tres partes muy distintas, como 75 y 25%, cuando lo que importa es la idea de un total repartido. Las burbujas también tienen su momento, cuando el tamaño acompaña a otras dos variables, y las usaremos así en el [capítulo 8](#relationships). Lo que no conviene es pedirles que muestren diferencias de un punto.

Tampoco ayuda agregar una tercera dimensión de adorno. La perspectiva agranda lo que está adelante y achica lo de atrás, es decir, altera justamente los largos y los ángulos que el lector necesita comparar.

## Antes de entregar

A la lista del capítulo 1 le sumamos las preguntas de este:

- [ ] ¿El dato más importante está en posición o en largo?
- [ ] ¿Todas las barras parten de cero?
- [ ] Si usé áreas, ¿el número es proporcional al área y no al radio?
- [ ] ¿La paleta corresponde al trabajo: categorías, magnitud o desvío?
- [ ] ¿Se entiende en gris?
- [ ] ¿Se entiende sin distinguir el rojo del verde?
- [ ] ¿Los nombres están junto a los datos, y no en una leyenda lejana?

Sabemos qué formas se leen bien. Falta decidir cuál usar. Las barras ganaron en este capítulo porque la pregunta era quién es más grande, pero no todas las preguntas son esa. ¿Qué hacemos si queremos saber cómo cambió algo, o cómo se reparte entre las personas? El capítulo siguiente toma un solo tema, la brecha de ingresos entre mujeres y hombres, y le hace cinco preguntas distintas.

## Ejercicios

1. Toma un gráfico tuyo, o uno de un informe, y conviértelo a gris con la función del capítulo.
    a. ¿Qué dejó de entenderse?
    b. Arréglalo sin agregar colores nuevos.
    c. ¿La versión arreglada es mejor también en color? ¿Por qué?
2. Busca en un informe una torta con cinco partes o más.
    a. Dibújala con barras ordenadas. ¿Qué diferencia aparece que antes no se veía?
    b. ¿Se perdió algo al dejar la torta? ¿Cómo lo recuperarías?
3. Haz la prueba del capítulo tres veces y anota tu error en cada tipo de forma. Pídeselo también a dos personas.
    a. ¿Se mantiene el orden de Cleveland y McGill?
    b. Cleveland y McGill trabajaron con decenas de personas. ¿Por qué no te basta con tus nueve respuestas?
4. Dibuja una inflación que se mueve entre 3 y 5% durante dos años, con el eje desde cero y con el eje entre 2 y 6.
    a. ¿Cuál usarías si la meta es 3%?
    b. ¿Qué escribirías en la nota para que nadie te acuse de exagerar?

## Para seguir leyendo

El artículo original de Cleveland y McGill (1984) se lee sin dificultad y vale la pena por cómo está planteado el experimento. Heer y Bostock (2010) muestran que se puede repetir en internet a bajo costo. Borland y Taylor (2007) reúnen los argumentos contra el arcoíris en cuatro páginas, útiles si necesitas convencer a alguien.

- Birch, J. (2012). [Worldwide prevalence of red-green color deficiency](https://doi.org/10.1364/josaa.29.000313). *Journal of the Optical Society of America A*.
- Borland, D. y Taylor, R. M. (2007). [Rainbow Color Map (Still) Considered Harmful](https://doi.org/10.1109/mcg.2007.323435). *IEEE Computer Graphics and Applications*.
- Cleveland, W. S. y McGill, R. (1984). [Graphical Perception: Theory, Experimentation, and Application to the Development of Graphical Methods](https://doi.org/10.1080/01621459.1984.10478080). *Journal of the American Statistical Association*.
- Heer, J. y Bostock, M. (2010). [Crowdsourcing graphical perception](https://doi.org/10.1145/1753326.1753357). *CHI 2010*.
- Machado, G. M., Oliveira, M. M. y Fernandes, L. A. F. (2009). [A Physiologically-based Model for Simulation of Color Vision Deficiency](https://doi.org/10.1109/tvcg.2009.113). *IEEE Transactions on Visualization and Computer Graphics*. De aquí sale la matriz de deuteranopía.

**Datos.** Las cuotas de los bancos y las series de los ejemplos son inventadas. El diseño del experimento de 1984 se resume también en estas [láminas de la Universidad de Cornell](https://info3312.infosci.cornell.edu/slides/04-graphical-perception.html).

Código completo: [cap02.R](codigo/cap02.R) y [cap02.py](codigo/cap02.py).
