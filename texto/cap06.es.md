# Series de tiempo {#time-series}

Dos periodistas reciben el mismo dato. Es la cifra de ventas de supermercados de octubre de 2026, recién publicada por el INE. El primero escribe: "Las ventas de los supermercados crecieron 0,1%". El segundo: "Las ventas de los supermercados cayeron 2,2%". Sus editores se llaman por teléfono, alarmados, y descubren que ninguno se equivocó.

El primero comparó octubre de 2026 con octubre de 2025. El segundo lo comparó con septiembre, después de descontar el efecto de la temporada. La escena es inventada, pero los números son reales, y el malentendido ocurre todos los meses con el empleo, la producción o la actividad económica. La palabra "subió" está incompleta hasta que alguien dice respecto de cuándo.

En el [capítulo 5](#from-api-to-chart) aprendimos a traer una serie y a guardarla. Ahora vamos a leerla. La serie de los supermercados nos servirá para todo el capítulo, porque tiene el problema en su forma más clara, que es diciembre.

## Un índice y sus tres versiones

El INE publica cada mes el Índice de Ventas de Supermercados. Es un índice a **precios constantes**, es decir, sin el efecto de la inflación: si sube, es porque se vendió más y no porque todo esté más caro. La serie parte en 1991 y viene en tres versiones, que usaremos por turnos.

<<datos>>

La columna `original` es lo que ocurrió. La `desestacionalizada` y la `tendencia` son cálculos que el INE hace sobre ella, y en un momento veremos para qué. Partamos por la original, desde 2021.

<<primero>>

[[primero|Ventas de supermercados, serie original.]]

En la figura {f:primero} hay cinco picos y poco más. El ojo se va a diciembre, que es lo único que ya sabíamos antes de mirar. ¿Está creciendo el sector? ¿Se frenó este año? Con este gráfico no se puede responder. Lo que nos interesa está ahí, tapado por algo que se repite.

## Quitar lo que se repite

A ese patrón que vuelve cada año en los mismos meses se le llama **estacionalidad**. Para verlo aislado dividimos cada mes por la tendencia y ponemos los años uno encima de otro, de enero a diciembre.

<<estacional>>

[[estacional|El patrón que se repite cada año. Tendencia = 100.]]

Doce años dibujados en la figura {f:estacional} forman casi una sola línea. Diciembre vende en promedio 22% más que la tendencia, y marzo, con la vuelta a clases, 6% más. El resto del año se mueve poco.

Hay un marzo que se escapa, y es el de 2020, cuando la gente llenó las despensas al comenzar la pandemia. Conviene detenerse en él, porque muestra la diferencia entre una temporada y un episodio. La temporada se repite y se puede anticipar. El episodio ocurre una vez y es justamente lo que queremos detectar.

**Desestacionalizar** es quitar el patrón repetido y dejar todo lo demás. El INE lo hace con un método estándar llamado X-13 ARIMA-SEATS, que descuenta además los efectos del calendario. Si la versión oficial existe, úsala. Un promedio móvil hecho en casa se parece, pero nadie podrá comparar tu cifra con la publicada.

## Tres maneras de decir que algo subió

Con las dos versiones de la serie ya podemos explicar el desacuerdo del comienzo. La tabla {t:medidas} ordena las comparaciones más usadas.

| Medida | Pregunta que responde | Debilidad |
|:--|:--|:--|
| Variación mensual | ¿Qué pasó este mes? | Mezcla la noticia con la temporada |
| Variación en doce meses | ¿Estamos mejor que hace un año? | Tarda en mostrar un giro |
| Mensual desestacionalizada | ¿Qué pasó este mes, sin la temporada? | Ruidosa, y se revisa |

Table: (\#tab:c06medidas) Tres formas de decir que algo subió.

<<variaciones>>

La última fila contiene los dos titulares, y además un tercero que nadie escribió: la variación mensual sin ajustar fue de +3,7%. Un mismo octubre creció 3,7, creció 0,1 y cayó 2,2%.

La fila anterior es todavía más instructiva. En septiembre la serie original cayó 3,4% en el mes, y sin la temporada *subió* 1,6%. ¿Cómo puede caer y subir a la vez? Agosto de 2026 tuvo cinco sábados y cinco domingos, y septiembre cuatro y cuatro, además de los feriados de Fiestas Patrias con el comercio cerrado. Se vendió menos, pero no tanto menos como esos días hacían esperar. El ajuste nos cuenta esa segunda parte.

La **variación en doce meses** evita el problema por otro camino, comparando octubre con octubre. Es intuitiva y se entiende sin explicaciones, y por eso domina en la prensa. Su costo es la lentitud. Lleva dentro todo lo que pasó en el año, de modo que si la actividad se frena en julio, la cifra anual puede seguir positiva durante meses.

::: {.aviso}
**La base de comparación también se mueve.** Una variación anual alta puede venir de un buen mes o de uno muy malo hace un año. Antes de celebrar, mira el nivel de hace doce meses.
:::

Hay una cuarta medida que aparece en algunos países, y es **anualizar**: calcular cuánto crecería la serie en un año si cada mes fuera como este. Con un trimestre se puede discutir. Con un solo mes conviene evitarla, porque multiplica el ruido por doce.

## Una crisis de un mes

El calendario produce sustos. En marzo de 2024 las ventas crecieron 5,5% en doce meses y en abril cayeron 8,1%. Mirado así, algo grave pasó en abril.

Lo que pasó fue la Semana Santa. En 2023 cayó en abril, y en 2024 empezó en marzo, así que las compras se adelantaron. Marzo de 2024 se comparó con un marzo sin Semana Santa y salió favorecido, y con abril ocurrió lo contrario. Un año después se repitió al revés, y abril de 2025 mostró un alza de 5,3%. La economía no hizo nada de eso. Lo hizo el calendario.

Lo mismo pasa con los fines de semana, los feriados y los años bisiestos. Cuando dos meses seguidos se mueven fuerte y en sentido contrario, abre un calendario antes que una planilla.

## Cien no es una cantidad

Los índices traen una confusión más. Nuestra serie dice "2018 = 100", y mucha gente lee el 105 de octubre como si fuera una cantidad de algo. Solo indica qué año se usó como vara. Si cambiamos la vara, cambian todos los niveles y ninguna variación.

<<base>>

El índice de octubre es 105,3 con una base y 146,3 con la otra, y la variación anual es idéntica en ambas. De modo que un país con un índice de 146 no vende más que otro con 105. Puede que solo haya elegido un año de partida más antiguo.

Las oficinas de estadísticas cambian la base cada cierto tiempo, y entonces cambia más que la vara, porque también renuevan la muestra y los productos. Para no perder la historia, las dos series se **empalman**: la antigua se multiplica por un número que la hace calzar con la nueva en el período en que ambas existen. Usa la serie empalmada oficial cuando exista y dilo en la nota. En el [capítulo 10](#inflation-fan) veremos qué ocurre cuando alguien olvida este paso con la inflación. El resultado es un derrumbe de 24% que nunca existió.

## Mezclar meses con trimestres

Muchas veces queremos comparar un dato mensual con otro trimestral, como el PIB. Hay que llevar todo a la frecuencia más lenta, y parece un trámite.

<<trimestre>>

Mira la última fila. El cuarto trimestre de 2026 tiene un solo mes, octubre. Si lo dibujas junto a los demás, estás comparando un mes con trimestres completos, y en una serie donde diciembre pesa tanto el engaño es grande. Cuenta siempre cuántos meses hay en cada grupo, y deja fuera el que está a medias o márcalo como parcial.

También hay que pensar qué operación corresponde. Un índice se promedia. Un **flujo**, como las exportaciones en dólares, se suma. Un **saldo**, como la deuda, se toma al cierre del período. Lo que nunca se hace es ir en la dirección contraria. Repartir un dato trimestral en tres meses iguales no agrega información, la inventa.

## Un mes, cuatro lecturas

Con todo esto podemos volver a octubre de 2026 y mostrarlo entero.

<<final>>

[[final|Ventas de supermercados en cuatro medidas. El punto naranjo es siempre octubre de 2026.]]

La figura {f:final} se lee en orden. Arriba a la izquierda está lo que ocurrió, con sus diciembres. Arriba a la derecha, lo mismo sin la temporada y en la misma escala: ahora sí se puede contestar la pregunta del comienzo, y la respuesta es un avance lento que se frena en 2026. Abajo están las dos variaciones que aparecen en la prensa. En una, el punto naranjo está apenas sobre cero, y en la otra, bien por debajo. Los dos periodistas tenían razón.

En un informe rara vez necesitas los cuatro paneles. Para la noticia del mes, usa la variación desestacionalizada. Para una mirada larga, el nivel. En ambos casos, escribe en el subtítulo cuál usaste, porque el lector no tiene cómo adivinarlo.

Un último cuidado con las palabras. Si una variación pasa de 4 a 5%, subió un **punto porcentual**, no 1%. En términos relativos subió 25%. Las tres frases circulan a diario como si dijeran lo mismo.

## Antes de entregar

- [ ] ¿El subtítulo dice si es nivel, variación mensual o variación en doce meses?
- [ ] Si comparo meses seguidos, ¿usé la serie desestacionalizada?
- [ ] ¿Revisé qué pasó hace un año antes de interpretar la variación anual?
- [ ] ¿Busqué feriados o Semana Santa detrás de un salto raro?
- [ ] ¿La nota dice el año base y si la serie está empalmada?
- [ ] ¿Todos los períodos agrupados están completos?
- [ ] ¿Escribí "puntos porcentuales" cuando correspondía?

Sabemos leer una serie. El paso siguiente es poner varias juntas, y ahí el año base deja de ser un detalle técnico. Si comparamos monedas, bolsas o países partiendo todos en 100, alguien tiene que elegir el día en que todos valen 100. El capítulo que viene muestra que quien elige esa fecha puede estar eligiendo al ganador.

## Ejercicios

1. Con los datos del capítulo, encuentra un mes en que la variación anual sea positiva y la mensual original negativa.
    a. Explícalo en dos frases a alguien que no estudió economía.
    b. ¿Cuál de las dos pondrías en el título de un informe? ¿Por qué?
2. Quita la temporada a mano, dividiendo la serie original por el promedio de cada mes que muestra la salida del código.
    a. ¿Qué tan cerca quedas de la serie del INE?
    b. ¿En qué meses te alejas más? Busca en qué mes cayó la Semana Santa.
3. Repite el gráfico de temporada con la inflación mensual, usando los datos del capítulo 10.
    a. ¿Tiene estacionalidad el IPC? ¿Qué mes suele ser más alto?
    b. ¿Alcanzan cinco años para estar seguro?

## Para seguir leyendo

El libro de Hyndman y Athanasopoulos está disponible completo en internet y es la mejor puerta de entrada al análisis de series de tiempo. Sus primeros capítulos amplían lo que vimos sobre gráficos de temporada, y el resto enseña a proyectar. El boletín del INE sirve para comparar tu lectura con la oficial.

- Hyndman, R. J. y Athanasopoulos, G. (2021). [Forecasting: Principles and Practice](https://otexts.com/fpp3/), 3.ª edición. OTexts.
- INE (2026). [Boletín del Índice de Actividad del Comercio, octubre de 2026](https://www.ine.gob.cl/docs/default-source/actividad-mensual-del-comercio/boletines/2026/bolet%C3%ADn-sectores-econ%C3%B3micos-%C3%ADndice-de-actividad-del-comercio-(iac)-octubre-de-2026.pdf).

**Datos.** INE (2026), [ventas mensuales de supermercados](https://www.ine.gob.cl/estadisticas-por-tema/comercio-y-servicios/ventas-mensuales-de-supermercados), serie mensual empalmada, desestacionalizada y tendencia-ciclo, base 2018, a octubre de 2026. Las cifras recientes son provisorias.

Código completo: [cap06.R](codigo/cap06.R) y [cap06.py](codigo/cap06.py). Datos: [ventas_supermercados.csv](datos/ventas_supermercados.csv).
