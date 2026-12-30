# Proyecto final {#final-project}

Este capítulo no enseña una técnica nueva. Te pide algo que quizá todavía no has hecho, un informe completo y tuyo. Tiene **una página**, y no es por comodidad. En una página no hay dónde esconder un gráfico que no aporta.

Este es el resultado al que apuntamos. Está hecho solo con datos que ya aparecieron en el libro.

[[pagina|Un informe de una página, generado completo por un programa.]]

El tuyo no tiene que parecerse. Puede tratar de tu ciudad, tu carrera, un equipo de fútbol o el precio del pan. Tiene que cumplir tres condiciones: que responda una pregunta, que se pueda rehacer con un solo comando y que lo entienda alguien que no estudió economía.

## La pregunta

Casi todos empiezan por los datos que tienen a mano, y el resultado es una colección de gráficos sin relación. Empieza por una pregunta que a alguien le importe. La nuestra fue: *el petróleo subió mucho en 2026, ¿qué tan raro fue y a qué estaba conectado?*

Una buena pregunta para un proyecto así se reconoce fácil. Se puede escribir en una línea, tiene una respuesta que podría salir de dos maneras y hay datos públicos para contestarla. "La economía chilena" no es una pregunta. "¿Subieron más los arriendos que los sueldos?" sí lo es.

Antes de escribir código, anota también **qué respuesta esperas**. Al final te servirá para saber si aprendiste algo.

## Tres mensajes

En una página caben tres ideas. Escríbelas como frases completas, con verbo, antes de dibujar. Son los títulos de tus gráficos. Estos fueron los nuestros.

1. Ningún año había partido así desde 1988.
2. La inflación en Chile salió del rango.
3. El paso de barcos expuesto era uno de los más grandes del mundo.

Ahora haz la prueba que más informes salva. Lee solo las tres frases, en orden. ¿Cuentan algo? ¿Sobra una? Al armar esta página dejamos fuera el dólar en reales y en yenes, que tiene un gráfico interesante en el capítulo 15 y no ayuda a contestar esta pregunta. Sacar un gráfico que costó trabajo duele, y casi siempre mejora la página.

## Los datos, y las cifras aparte

Cada mensaje necesita su fuente. Anota de dónde viene cada archivo, hasta qué fecha llega y si puedes publicarlo.

<<datos>>

Después, un paso que ahorra muchos errores. Calculamos **en un solo lugar** todas las cifras que van a aparecer en la página. El resto del programa las toma de ahí, y si algo parece extraño se sabe dónde mirar.

<<cifras>>

El precio promedio pasó de 69 a 96 dólares. Eso respalda la palabra "caro" del titular. Un titular también es una afirmación, y necesita su número aunque no lo muestre.

Falta comprobar las dos frases que dicen "más que" y "la más alta desde".

<<comprobar>>

En ningún año anterior el Brent había subido más de 72,4% dentro de los primeros 66 días de operación, y en 2026 llegó a 125%. La última vez que la inflación estuvo en 4,8% o más fue en marzo de 2025. Las dos frases se sostienen.

## La página

Primero en papel. Dibuja un rectángulo y reparte el espacio según la importancia de cada mensaje. En la nuestra el primero ocupa casi la mitad y los otros dos comparten lo que queda. Las tres cifras grandes de arriba son para quien solo va a mirar cinco segundos.

En el código, primero las piezas que se repiten.

<<piezas>>

Y después el montaje. Es largo, pero no tiene nada que no hayamos visto: las líneas grises del capítulo 15, la banda de la meta del 10 y las barras del 3.

<<pagina>>

Los colores hacen un trabajo aquí. El naranjo es el petróleo, el azul es la inflación y el negro es Ormuz, en la cifra de arriba y en su gráfico de abajo. El lector une las dos partes sin leer una leyenda.

Mira la nota al pie. Dice que el petróleo y la inflación se muestran *juntos, no como causa y efecto*. Poner dos gráficos en la misma página sugiere que uno explica al otro. Puede que sea cierto, porque el petróleo mueve el precio de la bencina. Pero este informe no lo demuestra, y la inflación chilena depende también del dólar, de los alimentos y de la demanda. Lo honesto es decirlo ahí mismo.

::: {.aviso}
**La página tiene un defecto que dejamos a propósito.** Las cifras cambian solas cuando llegan datos nuevos, pero "7 de abril", "marzo de 2025" y "en febrero" están escritos a mano en el texto. El mes que viene podrían ser falsos. Con las funciones del [capítulo 17](#publish-it-well) sabes arreglarlo, y es el primer ejercicio.
:::

## La revisión

Antes de mostrarlo, revísalo tú con esta pauta. Junta lo que importa de las listas de todos los capítulos. Pon de 0 a 2 puntos en cada fila.

| | 0 | 1 | 2 |
|:--|:--|:--|:--|
| **Mensaje** | Los títulos nombran temas | Algunos afirman algo | Los tres se leen seguidos y cuentan algo |
| **Forma** | El gráfico más a mano | Funciona | Es el que mejor contesta *esa* pregunta |
| **Datos** | Sin fuente o sin fecha | Con fuente | Con fuente, fecha de cierre y permiso |
| **Honestidad** | Sugiere más de lo que prueba | Correcto si se lee con cuidado | Dice lo que no se sabe |
| **Lectura** | Hay que explicarlo | Se entiende con esfuerzo | Se entiende solo, también en blanco y negro |
| **Código** | Hay pasos a mano | Corre en mi computador | Corre en el de otra persona |

Con 9 puntos o más, publícalo. Si alguna fila tiene cero, arregla esa antes de mejorar las otras.

Después viene la revisión que no puedes hacer tú. Dale la página a alguien que no sea economista, espera un minuto, quítasela y pregúntale qué decía. Lo que te cuente es tu informe. Lo que tú creías haber escrito ya no importa.

## Cinco minutos

Tarde o temprano hay que presentarlo. Sirve un orden simple.

1. **La respuesta**, en la primera frase. "El año partió como ninguno en casi cuatro décadas de datos."
2. **Cómo se lee** el gráfico principal, antes de decir qué muestra. "Cada línea gris es un año. La naranja es este."
3. **La evidencia**, un gráfico por mensaje, un minuto cada uno.
4. **Lo que no sabemos.** Dicho por ti suena serio. Dicho por alguien del público, no.
5. **Qué cambiaría** la conclusión, o qué hay que mirar el próximo mes.

No leas la lámina. Quien escucha la lee más rápido que tú.

## Antes de entregar

- [ ] ¿La pregunta cabe en una línea?
- [ ] ¿Cada gráfico contesta una parte y ninguno sobra?
- [ ] ¿Todas las cifras de la página salen del mismo lugar?
- [ ] ¿Comprobé cada "más que", "nunca" y "desde"?
- [ ] ¿La página se rehace con un solo comando?
- [ ] ¿Alguien que no es economista me contó los tres mensajes?

## Para terminar

Empezamos este libro diciendo que un gráfico es un argumento. Hemos visto líneas, puntos, mapas, abanicos, embudos y redes, y ninguno de ellos era lo importante. Lo que se repitió en cada capítulo fue una manera de trabajar. Primero la pregunta. Después la forma que la contesta, la cuenta que comprueba el título y el cuidado de decir lo que no se sabe.

Los programas van a cambiar. Buena parte del código de estas páginas se escribirá de otro modo en unos años, o lo escribirá una máquina. Decidir qué vale la pena mostrar y responder por ello va a seguir siendo tu trabajo.

Ahora cierra el libro y haz uno.

## Ejercicios

1. Cambia los mensajes de las tres cifras para que las fechas también salgan de los datos. Pruébalo sacando el último mes de la inflación.
2. Haz una segunda versión de la página con la mitad de los elementos. ¿Cuál prefiere un amigo?
3. Escribe el mismo informe para un niño de doce años. ¿Qué gráfico sobrevive?
4. **El proyecto.** Entrega una carpeta con los datos, un programa, la página y un archivo de texto con la pregunta, las fuentes y lo que no pudiste averiguar. Pídele a otra persona que lo ejecute sin ayuda.

## Para seguir leyendo

Dos libros para tener cerca cuando este se quede corto. El primero trata de contar con datos en el trabajo, y el segundo es la referencia más clara que conocemos sobre qué hace bueno a un gráfico. Schwabish escribió su artículo pensando en economistas.

- Knaflic, C. N. (2015). *Storytelling with Data*. Wiley.
- Schwabish, J. A. (2014). [An Economist's Guide to Visualizing Data](https://doi.org/10.1257/jep.28.1.209). *Journal of Economic Perspectives*, 28(1).
- Wilke, C. O. (2019). [Fundamentals of Data Visualization](https://clauswilke.com/dataviz/). O'Reilly.

**Datos.** Petróleo y estrechos: EIA. Inflación: INE.

Código completo: [cap18.R](codigo/cap18.R) y [cap18.py](codigo/cap18.py). Datos: [precios_diarios.csv](datos/precios_diarios.csv), [ipc_chile.csv](datos/ipc_chile.csv) y [estrechos.csv](datos/estrechos.csv).
