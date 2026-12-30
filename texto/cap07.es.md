# Comparar activos y países {#comparing-assets-and-countries}

Al 22 de diciembre de 2026, el real brasileño había subido 9,1% frente al dólar. Al mismo 22 de diciembre de 2026, el real había bajado 9,0%. Ambas afirmaciones usan los datos de la Reserva Federal de Estados Unidos, miden lo mismo y están bien calculadas.

La diferencia está en el punto de partida. La primera cuenta desde el último día de 2024. La segunda, desde el 7 de abril de 2026, el día en que el petróleo tocó su máximo. Un exportador, un turista y un político pueden escoger cada uno su fecha y contar tres historias de la misma moneda sin decir una sola mentira.

En el [capítulo 6](#time-series) vimos que "subió" necesita un "respecto de cuándo". Cuando se comparan varias series a la vez ese detalle se vuelve decisivo, porque la fecha que elijamos no solo cambia los números: puede cambiar quién va ganando. En este capítulo comparamos ocho monedas y un barril de petróleo, y buscamos una manera de hacerlo que podamos defender.

## Nueve series y ninguna unidad en común

Las monedas vienen de la publicación H.10 de la Reserva Federal. El petróleo es el Brent, que sirve de referencia para gran parte del comercio mundial y cuyo precio publica la EIA, la agencia de energía de Estados Unidos. Son datos diarios, desde fines de 2024 hasta el 22 de diciembre de 2026.

<<datos>>

Antes de cargar la tabla dejamos solo los días en que hay dato para las nueve series. Los feriados de cada mercado son distintos, y si no se igualan se termina comparando el lunes de uno con el martes de otro. El peso chileno no aparece en la H.10. Lo publica el Banco Central de Chile y se agrega como una columna más, que es lo que propone el ejercicio 2.

Dibujemos todo junto, a ver qué pasa.

<<primero>>

[[primero|Ocho monedas y el petróleo, cada uno en su unidad.]]

El yen vale unos 160 por dólar y el euro 0,9, así que en la figura {f:primero} el yen vuela por arriba y el euro parece no existir. El gráfico ordenó las series por su unidad de medida, que no le importa a nadie. Hay que llevarlas a una vara común.

## Que subir signifique lo mismo

La vara más usada es partir todas en 100 y ver hasta dónde llega cada una. Antes hay que resolver un asunto menos visible. La Reserva Federal informa cuántas unidades de moneda local cuesta un dólar. Si ese número sube, la moneda *pierde* valor. Con el petróleo pasa lo contrario. En el mismo gráfico, una línea que sube sería una buena noticia para el petróleo y una mala para el real.

Lo arreglamos dando vuelta las monedas, para que todas digan cuántos dólares vale una unidad. Después dividimos por el valor de la fecha de partida y multiplicamos por 100. Eso se llama **base 100**.

<<invertir>>

Ahora subir significa lo mismo en todas las líneas: vale más dólares. La función se preocupa además de un caso molesto. Si la fecha elegida fue feriado y no hay dato, se detiene y avisa, en lugar de entregar un gráfico vacío.

Alguien podría pensar que bastaba con cambiarle el signo a la variación. Con movimientos chicos casi no se nota la diferencia, y con los grandes sí. Si el dólar sube 25% frente a una moneda, esa moneda no pierde 25%. Pierde 20%, porque 1/1,25 es 0,80. En una devaluación fuerte el error llega a los titulares.

## La fecha que elige al ganador

Ya podemos comparar. Falta decidir desde cuándo, y probamos cuatro partidas que cualquiera consideraría razonables: fin de 2024, doce meses atrás, fin de 2025 y el máximo del petróleo.

<<partidas>>

Recorre la fila del real. Sube 9,1% desde fines de 2024, baja 3,4% en lo que va de 2026 y baja 9,0% desde abril. La corona noruega gana 14,5% o pierde 2,9%. Ninguna cifra está mal, y cualquiera de ellas podría encabezar una nota de prensa.

En vez de discutir una fecha podemos probarlas todas. En la figura {f:fechas} el eje horizontal tiene un significado poco habitual y conviene leerlo despacio: es la **fecha de partida**. La altura dice cuánto ganó cada moneda desde ese día hasta el final. Por eso todas las líneas terminan en cero, ya que quien parte el último día no gana ni pierde.

<<fechas>>

[[fechas|Ganancia de cada moneda frente al dólar, según desde cuándo se cuente.]]

El gráfico separa dos tipos de afirmación. El yuan es la mejor de las ocho monedas en 404 de las 485 fechas de partida posibles. Son más de ocho de cada diez. Se puede decir que fue la que más ganó del grupo y sostenerlo, con una salvedad que conviene escribir: si se cuenta desde los primeros meses de 2025, le gana la corona noruega. Lo que digas del real, en cambio, depende de cuándo empieces a contar, y un lector tiene derecho a saberlo.

¿Qué fecha se puede defender? Una fecha de calendario que usarías siempre, como el cierre del año o doce meses atrás. Un hecho que sea el tema del gráfico, si lo escribes en el subtítulo. O el promedio de un período largo, para que no mande un solo día. La que no se defiende es la que se eligió después de mirar el resultado.

También hay que decir cuánto dura la ventana. "En el año" y "en doce meses" suenan parecido, y en diciembre casi coinciden: 51,7 y 49,5% para el Brent. En marzo, la primera cubre tres meses y la segunda doce. Si comparas dos países, usa la misma ventana y el mismo último día para ambos.

## Dos ejes, cualquier historia

Hay una solución que parece ahorrarnos todo esto. Cuando dos series tienen unidades distintas, los programas ofrecen darle un eje a cada una, el de la izquierda para la primera y el de la derecha para la segunda. Es muy popular en la prensa financiera. Veamos qué pasa con el petróleo y la moneda de un país que lo exporta, Noruega.

<<doble>>

[[doble|Brent y corona noruega, con dos elecciones distintas del eje derecho.]]

Los dos paneles de la figura {f:doble} tienen exactamente los mismos datos. Solo cambian los límites del eje derecho. En uno, el petróleo y la corona van de la mano, y casi se puede oír la explicación. En el otro no tienen nada que ver. Quien dibuja decide la conclusión, y quien lee no se entera de que hubo una decisión. Es un problema peor que el del eje cortado del [capítulo 2](#how-the-eye-reads), porque ahí al menos el lector podía notar el corte.

Si la pregunta es si dos series se mueven juntas, hay que responderla con un cálculo. La **correlación** va de −1 a 1 y mide eso. Entre los niveles de ambas series es 0,54, que parece bastante. Entre sus cambios diarios es apenas 0,14. La primera cifra dice que en estos dos años tuvieron altos y bajos parecidos. La segunda, que saber lo que hizo el petróleo hoy casi no ayuda a saber lo que hizo la corona. Volveremos a esta diferencia en el [capítulo 8](#relationships), donde hay un ejemplo con chocolate.

## La misma escala para todos

En lugar de amontonar nueve líneas podemos dar a cada serie su propio panel. A esa técnica se le llama **múltiplos pequeños**, y funciona porque el lector aprende a leer uno y ya sabe leerlos todos. Pero pide una condición.

<<escala>>

[[escala|Petróleo y dos monedas en 2026, con una escala común.]]

En la figura {f:escala} los tres paneles comparten el eje vertical, y por eso se ve lo importante. El petróleo llegó a más del doble de su precio inicial, y al lado de eso las monedas casi no se movieron. En 2026 el conflicto en el estrecho de Ormuz sacudió el mercado petrolero, y a eso volveremos en el [capítulo 9](#interactivity).

Si cada panel eligiera su propia escala, los tres parecerían igual de agitados. Las escalas libres sirven cuando queremos ver la forma de cada serie y no su tamaño. En ese caso hay que decirlo en el subtítulo, porque el lector va a suponer lo contrario.

## Ocho monedas, una comparación justa

La última figura dejó claro que el petróleo aplasta a las monedas. No tiene caso obligarlos a compartir página: qué pasó con el petróleo es otra pregunta. Nos quedamos con las ocho monedas y reunimos las decisiones que tomamos. Todas suben cuando ganan valor. La partida es el cierre de 2025, una fecha de calendario. La escala es común. Y los paneles van ordenados, desde la que más ganó hasta la que más perdió.

<<final>>

[[final|Ocho monedas frente al dólar en 2026.]]

Cada panel de la figura {f:final} muestra una moneda en azul y las otras siete en gris. Es el recurso del capítulo 1, apagar todo y encender una sola cosa, repetido ocho veces. Así se puede seguir a cada moneda sin perder de vista al grupo.

El yuan ganó 4,3% y la corona noruega 1,6%. Las otras seis perdieron, y el peso mexicano fue el que más cayó, con 9,7%. El título dice "casi todas estas monedas" con cuidado, porque son ocho y no el mundo entero.

Una advertencia final sobre lo que significa un 104. No dice que el yuan sea una moneda más fuerte que el real, sino que subió más desde la partida. Los índices comparan trayectorias, nunca niveles. Y si alguna vez comparas inversiones en países distintos, llévalas a la misma moneda o descuenta la inflación. Una bolsa que sube 30% donde los precios suben 40% no fue una buena inversión.

## Antes de entregar

- [ ] ¿Todas las series suben cuando ganan valor?
- [ ] ¿El subtítulo dice qué fecha vale 100, y puedo explicar por qué esa?
- [ ] ¿Probé al menos otra fecha de partida, y la conclusión se sostiene?
- [ ] ¿Todas las series terminan el mismo día?
- [ ] ¿Hay un solo eje vertical?
- [ ] ¿Los paneles comparten escala, o el subtítulo dice que no?
- [ ] ¿Los paneles están ordenados por el dato?

El petróleo y la corona nos dejaron una pregunta abierta. Dos cosas pueden ir juntas sin que una mueva a la otra, y también pueden ir juntas por una razón que no aparece en el gráfico. ¿Cómo se dibuja una relación sin afirmar de más? De eso trata el capítulo siguiente.

## Ejercicios

1. Mueve la fecha base hasta que gane una moneda distinta del yuan.
    a. ¿Qué fecha encontraste? ¿Podrías defenderla ante un editor?
    b. Escribe el titular tramposo y el honesto para esa misma moneda.
2. Baja el dólar observado del Banco Central de Chile y suma el peso a la tabla.
    a. ¿Qué haces con los feriados que no coinciden?
    b. Rehaz el gráfico final. ¿En qué lugar queda el peso? ¿Y si la partida fuera el fin de 2024?
3. Busca en la prensa un gráfico con dos ejes verticales.
    a. Rehazlo en base 100 y luego con dos paneles.
    b. ¿Se mantiene lo que decía el título?

## Para seguir leyendo

El artículo de Schwabish que recomendamos en el capítulo 1 dedica una parte a los gráficos con demasiadas líneas y muestra cómo pasarlos a paneles. Para profundizar en los múltiplos pequeños, la referencia clásica es Tufte.

- Schwabish, J. A. (2014). [An Economist's Guide to Visualizing Data](https://doi.org/10.1257/jep.28.1.209). *Journal of Economic Perspectives*, 28(1), 209-234.
- Tufte, E. R. (1990). *Envisioning Information*. Graphics Press.

**Datos.** Reserva Federal (2026), [H.10, tipos de cambio](https://www.federalreserve.gov/releases/h10/), obtenido de la copia pública en [github.com/datasets/exchange-rates](https://github.com/datasets/exchange-rates). U.S. Energy Information Administration (2026), [precio spot del Brent](https://www.eia.gov/dnav/pet/hist/RBRTED.htm), obtenido de [github.com/datasets/oil-prices](https://github.com/datasets/oil-prices). Las variaciones y la base 100 son cálculo propio.

Código completo: [cap07.R](codigo/cap07.R) y [cap07.py](codigo/cap07.py). Datos: [monedas_petroleo.csv](datos/monedas_petroleo.csv).
