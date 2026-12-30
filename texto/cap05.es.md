# De la API al gráfico {#from-api-to-chart}

¿Cuánto subieron las ventas de los supermercados chilenos en septiembre de 2023? La pregunta parece tener una sola respuesta. El mes ya pasó, las boletas están emitidas y el Instituto Nacional de Estadísticas (INE) hizo la cuenta. En la serie que terminaba en octubre de ese año, el alza respecto de agosto era de 0,7%, ya descontada la temporada.

Quien consulte hoy la serie del mismo INE encontrará otro número para el mismo mes: 2,7%. Casi cuatro veces más. Nadie falsificó nada y nadie se equivocó. Entre una y otra publicación el índice cambió de año base, entraron datos corregidos y se volvió a calcular el ajuste por temporada, que usa toda la serie, también lo que vino después.

En los capítulos anteriores los datos ya estaban ahí, en un archivo que alguien nos entregó. En la práctica hay que ir a buscarlos, y volver a buscarlos cada mes. Este capítulo trata de ese viaje. Vamos a escribir un guion que pide una serie a su fuente, guarda lo que recibió, lo revisa y lo dibuja, de modo que mañana baste con ejecutarlo otra vez. En el camino aprenderemos a desconfiar un poco, porque los datos oficiales también cambian, llegan incompletos o traen errores.

## El pasado también cambia

Empecemos por mirar de cerca el caso de los supermercados. Tenemos la serie en dos versiones, una con datos hasta octubre de 2023 y otra hasta octubre de 2026, y comparamos los mismos meses.

<<comparar>>

[[comparar|La misma variación mensual, según la versión de la serie.]]

En la figura {f:comparar}, el punto gris es lo que se sabía entonces y el naranjo lo que se sabe ahora. En unos pocos meses los dos casi se tocan. En la mayoría hay una distancia, y la más grande es la de septiembre de 2023.

A estos cambios se les llama **revisiones**, y son normales. Una oficina de estadísticas publica primero lo que tiene, porque esperar la cifra perfecta sería inútil para quien debe decidir, y la mejora cuando llega más información. El problema no es que el dato se revise. El problema es no saber qué versión usaste.

De ahí salen dos costumbres. La primera es guardar cada descarga con su fecha. Si alguien pregunta por qué tu informe de 2023 decía 0,7%, puedes mostrar el archivo de ese día. La segunda es comparar la descarga nueva con la anterior. Los datos que se agregan al final son noticia. Los que cambian en el medio son una revisión, y a veces la revisión es la noticia.

Hay un caso en que esto deja de ser prolijidad y pasa a ser justicia. Si evalúas un pronóstico hecho en 2023, compáralo con lo que se sabía entonces. Juzgarlo con la serie corregida de 2026 es exigirle información que nadie tenía.

## Una dirección que responde con datos

Bajar un archivo a mano sirve una vez. Si el gráfico sale todos los meses, la descarga también tiene que ser parte del código, y para eso existen las **API**. Una API es una dirección web hecha para que la use un programa. Le pides algo en un formato fijo y responde con datos, no con una página.

La más sencilla posible es una dirección que siempre entrega el archivo más reciente. Así funciona el índice de estrés financiero de la Office of Financial Research (OFR), una oficina del Tesoro de Estados Unidos. El índice junta 33 indicadores de mercado en un número diario. Cero es el nivel normal, y mientras más alto, más tensión en los mercados. Lo usaremos en el resto del capítulo.

<<datos>>

La función `bajar` hace algo más que bajar. Escribe la fecha en el nombre del archivo y, si ya lo pediste hoy, usa la copia. Con eso cumplimos la primera costumbre y de paso no molestamos al servidor cada vez que cambiamos un color. Para que obtengas exactamente lo mismo que este capítulo, fijamos la fecha en el 29 de diciembre de 2026. Cuando la uses de verdad, quita ese argumento.

Los datos llegaron, así que podemos dibujarlos.

<<primero>>

[[primero|El índice de estrés financiero, sin arreglar.]]

La figura {f:primero} ya deja ver algo interesante, dos picos muy altos separados por más de una década. Quien reciba esta imagen, sin embargo, no sabe qué mide, de quién es ni hasta qué día llega. Y hay algo más inquietante. Si la descarga hubiera fallado a medias, tampoco lo sabríamos nosotros.

## Revisar antes de dibujar

Una descarga puede fallar sin avisar. El archivo llega vacío, cortado o con las columnas cambiadas, y el programa dibuja lo que hay. Por eso entre la descarga y el gráfico ponemos una aduana, con cuatro preguntas que tardan un segundo en responderse.

<<revisar>>

Las tres primeras son de sentido común: que no falten valores, que las fechas estén en orden y sin repetirse, y que el último dato sea reciente. La cuarta es la mejor. El índice se divide en cinco partes, como crédito y volatilidad, que deben sumar el total. Si alguien cambió una columna de lugar o se perdió un decimal, la suma deja de cuadrar.

Los datos económicos están llenos de igualdades así. La inflación es la suma ponderada de sus divisiones, el PIB la de sus sectores, y en un balance los activos igualan a los pasivos más el patrimonio. Cuando encuentres una, úsala. Es una prueba que los propios datos te regalan.

La precaución no es teórica. En 2026 la propia OFR avisó que una de sus fuentes había llegado con errores en cuatro días de mayo, y corrigió la serie. Quien bajó el archivo esa semana y no volvió a hacerlo todavía tiene los números malos.

## Cuando la respuesta viene por partes

La OFR entrega todo de una vez. Muchas otras fuentes no. Si pides una serie larga responden con la primera página, igual que un buscador, y esperan que pidas las siguientes. Este es el error más silencioso de todos, porque nada falla: recibes datos correctos, solo que son una parte.

El Banco Mundial es un buen ejemplo para aprender, porque al comienzo de cada respuesta dice cuántas páginas hay en total. Hay que leer ese número y seguir pidiendo hasta llegar.

<<paginas>>

La instrucción `banco_mundial("NY.GDP.PCAP.PP.KD", "CHL")` pide el PIB per cápita de Chile. Probamos la función con una respuesta simulada de tres páginas, que sigue el formato de la documentación. La primera vez que la uses con datos reales, compara un par de valores con los que muestra el sitio, como hicimos con la encuesta de ingresos en el [capítulo 3](#choosing-the-form).

## Leer la documentación sin perderse

Cada API tiene su manual, y suelen ser largos. Por suerte casi todo lo que necesitas saber cabe en cinco preguntas. ¿Cuál es la dirección, y qué parte cambia según la serie y las fechas? ¿Pide clave? Si la pide, va fuera del código, como en el [capítulo 4](#setting-up-the-workshop). ¿En qué formato responde? Un CSV se lee directo, mientras que un JSON trae los datos dentro de varias capas que hay que abrir. ¿Cuánto entrega de una vez? Y por último, ¿qué permite hacer con los datos? Bajarlos no siempre significa poder publicarlos.

La tabla {t:fuentes} responde lo principal para las fuentes que aparecen en este libro. Las condiciones cambian, así que revisa siempre la documentación vigente.

| Fuente | Clave | Formato | Ojo con |
|:--|:--|:--|:--|
| Banco Central de Chile | Sí | JSON | Los días sin dato vienen marcados "ND" |
| CMF | Sí | JSON, XML | Los números traen coma decimal |
| Superintendencia de Pensiones | No tiene API | Archivos | Cambian de estructura entre años |
| INE | No tiene API | Excel | Las notas al pie vienen dentro de la tabla |
| Banco Mundial | No | JSON, XML | Responde por páginas |
| FRED | Sí | JSON, XML | Condiciones de uso: lee las de cada serie |
| OFR | No | CSV, JSON | Aviso de correcciones en la página |

Table: (\#tab:c05fuentes) Fuentes que aparecen en este libro.

Los "ND" de la primera fila esconden una trampa clásica. Un día sin dato no es un cero. Si el programa los convierte en ceros, un feriado se verá como un derrumbe. FRED, el portal de la Reserva Federal de San Luis, merece también una aclaración. Reparte series de muchas instituciones, y la fuente que hay que citar es la que produce el dato, casi nunca FRED. Este libro no incluye sus datos. Si quieres una serie de ahí, bájala con tu propia clave.

## Un gráfico que se escribe solo

Ya tenemos la descarga, la copia con fecha y la revisión. Falta el dibujo, y con él un problema nuevo. En el [capítulo 1](#a-chart-is-an-argument) dijimos que el título debe afirmar algo. ¿Qué afirma el título de un gráfico que se va a rehacer mañana con un dato que todavía no conocemos?

La respuesta es que el título también tiene que depender del dato. La función recibe la tabla y la fecha de descarga, mira el último valor y elige la frase.

<<final>>

[[final|El índice de estrés financiero de la OFR. El código escribe el título, el último valor y las fechas.]]

Vale la pena separar lo que en la figura {f:final} está escrito a mano de lo que no. Los nombres de los dos episodios históricos sí lo están, porque ya ocurrieron: el máximo de 29,3 en octubre de 2008, en plena crisis financiera, y el salto a 10,3 en marzo de 2020, al comenzar la pandemia. El último valor, −2,4, las fechas de la nota y el título los decide el dato. Si un día el índice pasa a positivo, el título cambia. Un gráfico automático con un título fijo termina, tarde o temprano, afirmando algo falso.

Con el guion listo solo falta que alguien lo ejecute. En tu computador lo hace el programador de tareas del sistema, que se llama `cron` en Mac y Linux y Programador de tareas en Windows. En la web lo hace un servicio como GitHub Actions. En cualquier caso conviene fijar una regla antes: si las pruebas fallan, el gráfico viejo se queda donde está y te llega un aviso. Es mejor un gráfico de ayer con su fecha a la vista que uno de hoy con datos rotos.

## Antes de entregar

- [ ] ¿El guion baja, guarda, revisa y dibuja, en ese orden?
- [ ] ¿Cada descarga queda guardada con su fecha?
- [ ] ¿Sé cuántas filas y hasta qué día debían llegar?
- [ ] ¿Hay al menos una prueba que use una suma o igualdad de los datos?
- [ ] Si algo falla, ¿el gráfico anterior se conserva?
- [ ] ¿La nota dice hasta cuándo llegan los datos y cuándo se bajaron?
- [ ] ¿El título seguirá siendo cierto si cambia el último dato?
- [ ] ¿Revisé las condiciones de uso antes de publicar?

Volvamos un momento a los supermercados. Dijimos que las ventas subieron "respecto de agosto" y "descontada la temporada", como si las dos expresiones fueran obvias. No lo son. En octubre de 2026 la misma serie subió y cayó a la vez, según cómo se la mire. El capítulo siguiente explica por qué, y cómo elegir la comparación.

## Ejercicios

1. Baja una misma serie dos veces, con un mes de diferencia.
    a. ¿Cambió algún dato del pasado? ¿De qué meses?
    b. Escribe una función que reciba las dos versiones y entregue solo los cambios.
2. Rompe la revisión a propósito.
    a. Borra una columna del archivo, repite una fecha y cambia un valor, cada cosa por separado. ¿Cuál de las cuatro pruebas detecta cada caso?
    b. Suma un punto al total y también a una de sus partes. ¿Alguna prueba lo nota? ¿Qué agregarías?
3. Escribe `bajar`, `revisar` y `actualizar` para una serie que uses en tu trabajo o en un curso.
    a. ¿Qué igualdad puedes comprobar?
    b. ¿Cuáles son los dos o tres títulos posibles, y qué dato decide entre ellos?

## Para seguir leyendo

FRED mantiene un sitio hermano llamado ALFRED que guarda las versiones antiguas de cada serie. Es la mejor manera de ver revisiones famosas, como las del PIB de Estados Unidos. La página de la OFR explica cómo se construye el índice y publica sus correcciones.

- Banco Mundial. [Estructura de las consultas a la API](https://datahelpdesk.worldbank.org/knowledgebase/articles/898581).
- FRED. [Condiciones de uso de la API](https://fred.stlouisfed.org/docs/api/terms_of_use.html) y [diferencias entre FRED y ALFRED](https://fred.stlouisfed.org/docs/api/fred/fred_vs_alfred.html).
- Office of Financial Research (2026). [OFR Financial Stress Index](https://www.financialresearch.gov/financial-stress-index/).

**Datos.** Índice de estrés financiero de la OFR al 25 de diciembre de 2026. INE (2026), [ventas mensuales de supermercados](https://www.ine.gob.cl/estadisticas-por-tema/comercio-y-servicios/ventas-mensuales-de-supermercados), series empalmadas con base 2014 y 2018.

Código completo: [cap05.R](codigo/cap05.R) y [cap05.py](codigo/cap05.py).
