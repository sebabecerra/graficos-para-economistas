# Prefacio {- #index}

<img class="tapa" src="img/tapa.jpg" width="800" height="1131" alt="Tapa del libro Visualizar la economía, de Sebastián Becerra">

[Un libro para aprender a hacer gráficos de economía que se entienden. Es para estudiantes, analistas en su primer trabajo y cualquiera que use datos y nunca tuvo un curso de esto. Se lee gratis en línea.]{.entrada}

[Empezar a leer](#a-chart-is-an-argument){.boton} [Comprar en Amazon (Kindle, en inglés)](https://www.amazon.com/dp/B0HYP1YRC6){.boton .suave} [Código y datos](https://github.com/sebabecerra/graficos-para-economistas){.boton .suave}

Los economistas pasamos años aprendiendo a estimar y casi nada aprendiendo a mostrar. En la carrera se discute con cuidado si un coeficiente está bien identificado, y después el resultado se pega en una lámina con los colores que trae el programa. El problema aparece en el primer trabajo. Quien lee un informe, una noticia o una presentación no revisa la regresión: mira los gráficos, lee los títulos y decide. Si el gráfico no se entiende, el análisis que hay detrás no llega a existir para esa persona.

Este libro trata de ese último tramo, el que va desde un resultado correcto hasta alguien que lo comprende. Lo recorremos con problemas de economía y con datos reales o parecidos a los reales: la inflación y su meta, la brecha salarial, el precio del petróleo, las emisiones de CO₂, los fondos que invierten en otros fondos. En cada caso partimos de los datos tal como suelen llegar, hacemos el gráfico que cualquiera haría primero, miramos por qué no alcanza y lo mejoramos hasta que diga algo.

![Inflación de un país inventado y su proyección, con datos simulados. Construimos este gráfico en el [capítulo 10](#inflation-fan).](img/cap10-final-r.png){width=100%}

Esta figura muestra hacia dónde vamos. A primera vista es una línea y una mancha azul, pero cada elemento responde a una decisión. El título dice una conclusión y no el nombre de la serie. La línea negra se detiene donde terminan los datos observados. La mancha se ensancha porque la incertidumbre crece con el tiempo, y sus tres tonos indican cuánta confianza merece cada tramo. La nota al pie avisa que los datos son simulados y separa lo que proyecta el banco central de lo que calculamos nosotros. A medida que avances podrás tomar esas decisiones por tu cuenta, y también discutir las que tomaron otros.

## Para quién es {-}

Escribimos pensando en quienes están empezando: estudiantes de economía, analistas en su primer trabajo y personas que ya trabajan con datos y nunca tuvieron un curso de esto. Suponemos que sabes qué es una variación porcentual y un promedio. No suponemos que sabes programar bien, aunque ayuda haber abierto R o Python alguna vez. El [capítulo 4](#setting-up-the-workshop) explica cómo preparar el computador desde cero.

Todos los gráficos se construyen en los dos lenguajes y puedes elegir uno para todo el libro. El código acompaña al texto, no lo reemplaza. Si en una primera lectura prefieres saltarte los bloques, el argumento se sigue igual.

## Cómo está organizado {-}

Los primeros cuatro capítulos son los cimientos. Empezamos por la pregunta que casi siempre se omite, qué quiere decir un gráfico ([capítulo 1](#a-chart-is-an-argument)). Seguimos con la manera en que el ojo lee largos, ángulos y colores ([capítulo 2](#how-the-eye-reads)), y con eso ya podemos elegir la forma adecuada para cada pregunta ([capítulo 3](#choosing-the-form)). El capítulo 4 ordena el taller, para que otra persona pueda rehacer nuestro trabajo.

La segunda parte se ocupa de los datos que un economista usa todos los días. Aprendemos a traerlos desde su fuente y a desconfiar de ellos ([capítulo 5](#from-api-to-chart)), a leer una serie que sube y baja con las estaciones ([capítulo 6](#time-series)), a comparar cosas medidas en unidades distintas ([capítulo 7](#comparing-assets-and-countries)) y a mirar relaciones sin confundirlas con causas ([capítulo 8](#relationships)). El [capítulo 9](#interactivity) pregunta cuándo vale la pena que un gráfico se pueda tocar, y el [capítulo 10](#inflation-fan) dibuja lo que todavía no ocurre.

La tercera parte es un desafío. Son seis gráficos que se ven difíciles, y lo son: un embudo con el petróleo que cruza Ormuz ([capítulo 11](#oil-funnel)), un histograma hecho de años ([capítulo 12](#histogram-of-years)), una serie con sus episodios anotados ([capítulo 13](#series-with-episodes)), una red de cientos de fondos ([capítulo 14](#fund-network)), un año contra todos los anteriores ([capítulo 15](#year-against-years)) y una curva de tasas que se da vuelta ([capítulo 16](#yield-curve)). Vienen de proyectos del autor. En cada uno ves primero el gráfico terminado, intentas resolverlo con pistas y después lo construimos por partes.

La última parte trata de lo que pasa después de hacer un buen gráfico: hacer muchos con el mismo estilo, rehacerlos cuando cambian los datos y no revelar lo que no se debe ([capítulo 18](#publish-it-well)). El libro termina con un proyecto en que haces tu propio informe de una página ([capítulo 19](#final-project)).

Los capítulos están pensados para leerse en orden, porque las ideas y varios datos vuelven. El petróleo que comparamos con las monedas en el capítulo 7, por ejemplo, es el mismo que recorre los estrechos del mapa del capítulo 9. Aun así, si buscas algo puntual puedes entrar directamente ahí.

## Convenciones del libro {-}

El código aparece en recuadros con dos pestañas, R y Python. Si eliges una, el resto del libro se abre en ese lenguaje. Debajo del código, con una línea gris a la izquierda, va el resultado que deberías ver en tu pantalla. Los nombres de archivos, funciones y columnas se escriben `así`.

Las figuras llevan el número de su capítulo, de modo que la figura 3.2 es la segunda del capítulo 3. Casi todos los capítulos terminan con una lista para revisar tus propios gráficos y con ejercicios.

## Sobre los datos {-}

La mayoría de las cifras viene de fuentes públicas y cada figura cita la suya. Los capítulos 2, 4, 10, 12, 13, 14, 16 y 17 y secciones del 15 y del 18 usan datos simulados, parecidos a los reales, y lo dicen. Los bancos, fondos y empresas de esos datos son inventados. También avisamos cuando una cifra es un cálculo nuestro. Las opiniones no representan a ninguna institución.

Puedes leer el libro completo aquí y usar su código para aprender. Todo está en el [repositorio de GitHub](https://github.com/sebabecerra/graficos-para-economistas). El texto y las figuras son © Sebastián Becerra, y para volver a publicarlos hay que pedir permiso. Cada dato mantiene las condiciones de uso de su fuente.

## Qué está listo {-}

Los diecinueve capítulos están completos. El libro se sigue corrigiendo con lo que encuentran sus lectores.

## Comentarios y errores {-}

Si encuentras un error, un código que no corre o una explicación que no se entiende, cuéntanos [abriendo un comentario en GitHub](https://github.com/sebabecerra/graficos-para-economistas/issues/new). Indica el capítulo y, si es sobre código, el mensaje que te apareció. Se necesita una cuenta gratuita de GitHub y el comentario queda a la vista de todos.
