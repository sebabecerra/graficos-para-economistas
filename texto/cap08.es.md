# Relaciones {#relationships}

En octubre de 2012, el *New England Journal of Medicine*, una de las revistas médicas más respetadas del mundo, publicó una nota breve con un gráfico memorable. El cardiólogo Franz Messerli había puesto en un eje cuánto chocolate consume al año cada habitante de 23 países, y en el otro cuántos premios Nobel ha ganado ese país por cada 10 millones de personas. Los puntos se alineaban. La correlación era 0,79, con Suiza arriba en ambas cosas.

Messerli propuso, con algo de humor, que los flavonoides del cacao podrían mejorar la mente de una población. También admitió que podía ser al revés, que la gente más instruida supiera apreciar mejor el chocolate. Cuando le preguntaron a Sven Lidin, que presidía el comité del Nobel de Química, dijo que no veía causa ni efecto y sugirió mirar otra cosa: el PIB. Los países ricos compran más chocolate y también financian más ciencia.

La nota hace sonreír, pero los titulares que la siguieron eran del tipo "comer chocolate ayuda a ganar el Nobel", y con temas menos simpáticos ese salto se da todos los días. Una nube de puntos muestra si dos cosas van juntas. No muestra por qué, ni qué pasaría si cambiáramos una de ellas. En este capítulo aprendemos a dibujarla bien, que tiene su ciencia, y a escribir debajo solo lo que prueba.

## Riqueza y emisiones

Vamos a trabajar con una relación más seria. ¿Los países más ricos emiten más CO₂? Tenemos las emisiones por persona y el PIB per cápita de 164 países, de 1990 a 2022. El PIB está en dólares internacionales de 2011, que descuentan la inflación y las diferencias de precios entre países, para que un dólar compre más o menos lo mismo en todas partes.

<<datos>>

Un detalle de la definición va a importar más adelante. Las emisiones son las que ocurren **dentro del territorio**. Si un país importa el acero, el CO₂ se anota donde se fabricó.

Ponemos un punto por país y una recta que los resuma.

<<primero>>

[[primero|Emisiones y PIB per cápita en 2022, en escala corriente.]]

En la figura {f:primero} hay una relación, pero cuesta verla. La mitad de los países está apretada en la esquina, donde no se distingue uno de otro. Un solo punto a la derecha, Qatar, estira el eje y tira de la recta. Y la recta supone algo raro: que mil dólares más significan lo mismo en Malawi, donde casi duplican el ingreso, que en Suiza, donde no se notan.

## Pasos que multiplican

El problema es que estamos sumando donde habría que multiplicar. En una **escala logarítmica**, cada paso del eje multiplica en vez de sumar, de modo que entre 1.000 y 10.000 hay la misma distancia que entre 10.000 y 100.000. Sirve cuando los valores van de lo muy chico a lo muy grande y la pregunta es de proporciones: ¿cuánto más emite un país 10% más rico?

<<modelo>>

Tomar el logaritmo de las dos variables tiene además un regalo. La pendiente se lee directamente como una relación entre porcentajes, lo que en economía llamamos **elasticidad**. Aquí vale 1,05: un país con un PIB per cápita 1% mayor emite, en promedio, 1,05% más por persona. El intervalo de confianza va de 0,97 a 1,12, así que los datos son compatibles con una relación de uno a uno.

El riesgo de esta escala es que mucha gente no la nota. Una diferencia de diez veces parece un pequeño escalón. Por eso rotulamos el eje con números normales, 1.000, 10.000 y 100.000, nunca con 3, 4 y 5, y además lo decimos en la nota. Tampoco hay que olvidar que el cero no cabe en una escala logarítmica. Los valores nulos o negativos desaparecen en silencio.

## Cuánto mide un país

Todos los puntos de la primera figura pesan lo mismo, y sin embargo uno es India y otro es Luxemburgo. Podemos mostrar la población con el tamaño del círculo. Es una buena idea y tiene una trampa que conocimos de lejos en el [capítulo 2](#how-the-eye-reads).

India tiene 73 veces la población de Chile. Si hacemos el **radio** 73 veces mayor, el área crece más de 5.000 veces, y lo que el ojo compara es el área.

<<circulos>>

[[circulos|Las mismas tres poblaciones, según qué parte del círculo represente el dato.]]

A la izquierda de la figura {f:circulos}, Chile es una mota de polvo y Brasil parece insignificante. A la derecha, las superficies respetan los datos. En ggplot2 esto lo resuelve `scale_size_area()`, y en matplotlib el argumento `s` de `scatter` ya es un área. Aun así, sabemos que la gente estima mal las superficies. El tamaño queda para el dato secundario, y los ejes para lo importante.

## Lo que la recta no sabe

Una recta dibujada con trazo firme transmite una seguridad que no tiene. Conviene acompañarla de una banda, y aquí aparece una confusión muy extendida, porque hay dos bandas posibles y responden preguntas distintas.

<<bandas>>

[[bandas|La banda del promedio y la banda de un país.]]

La banda angosta de la figura {f:bandas} se llama **intervalo de confianza** y dice dónde puede estar la recta, es decir, el *promedio* de los países con un cierto ingreso. La ancha es el **intervalo de predicción** y dice dónde puede caer *un* país. Con el ingreso de Chile el modelo espera 4,8 toneladas por persona. Un país cualquiera con ese ingreso, sin embargo, podría estar entre 1,5 y 15,1. Chile emite 4,2.

La mayoría de los programas dibuja la banda angosta sin avisar. El lector supone que casi todos los puntos deberían caer dentro, ve que no es así y concluye que el modelo está mal o que los países son anómalos. Se evita con una línea en la nota que diga cuál de las dos es. La salida del modelo trae también un **R²** de 0,83, que mide qué tan cerca están los puntos de la recta. No mide si la recta tiene razón.

Hay otra pregunta que hacerle, y es quién la sostiene. Algunos puntos pesan mucho más que otros. La **distancia de Cook** calcula cuánto cambiaría la recta si quitáramos cada uno.

<<influye>>

Son Corea del Norte, la República Democrática del Congo, Suiza, Noruega y Malawi: países muy pobres, muy ricos o muy alejados de los demás. Que un punto influya no es motivo para borrarlo. Es motivo para revisarlo, porque el PIB de Corea del Norte, por ejemplo, es una estimación hecha desde afuera, y para contar qué pasa sin él. En la nota de Messerli ese punto era Suecia, que tenía más del doble de premios de los que le tocaban por su chocolate.

## Una foto no es una película

Llegamos al error más tentador. Si la nube muestra que los países más ricos emiten más, parece seguirse que cuando un país se enriquece sube por la recta. Leemos la figura como una película en que cada país camina hacia la derecha y hacia arriba.

Pero la nube es una foto, un solo año con 164 países distintos. Para ver la película hay que seguir a cada país en el tiempo, y tenemos los datos para hacerlo.

<<sendas>>

[[sendas|El camino de seis países entre 1990 y 2022.]]

En la figura {f:sendas}, China, India y Chile caminan como sugería la foto: más ingreso y más emisiones. El Reino Unido y Suecia van en la dirección contraria. Entre 1990 y 2022 el PIB per cápita británico creció 46% y sus emisiones por persona bajaron 57%. En Suecia fueron 68 y 47%. La relación entre países es cierta, y no describe lo que hizo cada uno.

¿Demuestra esto que crecer baja las emisiones? Tampoco, y sería cometer el mismo error en sentido opuesto. Esos países cambiaron el carbón por otras fuentes, su economía se movió hacia los servicios y una parte de lo que consumen se fabrica ahora en otro lugar, con lo que el CO₂ se anota allá. Aquí es donde la definición del comienzo, dentro del territorio, cambia la lectura.

## Antes de escribir "causa"

Volvamos al chocolate, porque ordena bien las alternativas. Cuando dos cosas A y B van juntas, hay al menos cuatro explicaciones distintas de "A causa B".

Puede ser al revés y que B cause A, como sugirió el propio Messerli. Puede haber un **tercer factor** que mueve a ambas, como el ingreso de los países. Puede ser la **selección**, si solo vemos los casos que entraron a la muestra: 23 países elegidos porque había datos de chocolate no son el mundo. Y puede ser la casualidad, sobre todo si alguien probó veinte relaciones y mostró la única que funcionó.

Descartarlas es el trabajo de la econometría, y un gráfico no lo reemplaza. Lo que sí podemos hacer es cuidar el verbo. "Genera", "provoca" e "impulsa" afirman una causa. "Va junto con" y "es mayor en" describen lo que se ve. En el [capítulo 3](#choosing-the-form) hicimos lo mismo con la brecha de ingresos y las horas de trabajo.

Con las series de tiempo el cuidado es doble, porque casi todo lo que crece se correlaciona con cualquier otra cosa que crezca. En el [capítulo 7](#comparing-assets-and-countries), el petróleo y la corona noruega pasaron de 0,54 a 0,14 cuando dejamos de comparar niveles y comparamos cambios.

## La nube completa

Reunimos las decisiones del capítulo en una sola figura.

<<final>>

[[final|Emisiones de CO₂ e ingreso en 164 países, 2022.]]

En la figura {f:final} las dos escalas son logarítmicas, el área de cada círculo es la población y la recta con su banda queda en gris, detrás, porque es la referencia y no la noticia. Los nombres están solo donde ayudan: los países grandes, los que se alejan de la recta y Chile, en naranjo. Rotular los 164 sería no rotular ninguno.

Mira a Sudáfrica y a Suiza. Sudáfrica tiene menos de un quinto del ingreso suizo y emite casi el doble por persona. Entre dos países de ingreso parecido caben diferencias de varias veces, y por eso el título termina en "con diferencias enormes". Un título que dijera "el crecimiento aumenta las emisiones" tendría la misma evidencia que el del chocolate.

## Antes de entregar

- [ ] ¿Los ejes tienen nombre y unidad?
- [ ] Si la escala es logarítmica, ¿los rótulos son números normales y la nota lo dice?
- [ ] ¿El tamaño de los círculos representa el dato con el área?
- [ ] ¿Dije si la banda es para el promedio o para un caso?
- [ ] ¿Sé qué puntos sostienen la recta y probé sin ellos?
- [ ] ¿La recta termina donde terminan los datos?
- [ ] ¿El texto evita verbos que afirman causas?
- [ ] ¿Nombré los casos que se escapan?

Con 164 países, cada lector querrá buscar el suyo, y solo pudimos escribir unos pocos nombres. Es el tipo de problema para el que existen los gráficos que se pueden tocar. ¿Bastaría con pasar el cursor sobre cada círculo? El capítulo siguiente muestra que a veces sí, y que muchas veces nadie lo hace.

## Ejercicios

1. Quita los cinco países más influyentes y calcula de nuevo la pendiente.
    a. ¿Cambia la historia?
    b. ¿Los quitarías del gráfico? ¿Qué escribirías en la nota?
2. Repite la regresión con los datos de 1990.
    a. ¿La pendiente era mayor o menor?
    b. Propón dos razones, y di qué dato necesitarías para distinguir entre ellas.
3. Busca una noticia que diga que algo "aumenta" otra cosa a partir de una correlación.
    a. ¿Cuál de las cuatro alternativas te parece más probable?
    b. Reescribe el titular para que sea cierto.
4. El Banco Mundial publica indicadores parecidos. Usa la función del capítulo 5 para repetir el ejercicio y compara la pendiente.

## Para seguir leyendo

La nota de Messerli (2012) tiene tres páginas y se disfruta. Léela con las cuatro alternativas a la vista. El comentario de Kayser (2013) la resume y muestra qué ocurre al quitar a Suecia.

- Kayser, M. (2013). [Editors' pick: Christmas is coming, time for chocolate to get ready for your Nobel Prize](https://pmc.ncbi.nlm.nih.gov/articles/PMC3544694). *Investigative Genetics*.
- Messerli, F. H. (2012). [Chocolate Consumption, Cognitive Function, and Nobel Laureates](https://doi.org/10.1056/NEJMon1211064). *New England Journal of Medicine*, 367, 1562-1564. Las declaraciones de Sven Lidin están en [CBS News](https://www.cbsnews.com/news/eating-chocolate-may-help-you-win-nobel-prize).

**Datos.** Global Carbon Project y Maddison Project, reunidos por Our World in Data: [datos de CO₂ y gases de efecto invernadero](https://github.com/owid/co2-data), licencia CC BY.

Código completo: [cap08.R](codigo/cap08.R) y [cap08.py](codigo/cap08.py). Datos: [co2_pib.csv](datos/co2_pib.csv).
