# Elegir la forma {#choosing-the-form}

"Las mujeres ganan 21,7% menos que los hombres." La frase es correcta. Sale de la encuesta de ingresos que el Instituto Nacional de Estadísticas (INE) hizo en 2025, y resume en un número lo que ganan millones de personas. Se puede citar en una noticia, en un discurso o en un informe, y nadie tendrá que corregirla.

Ahora imagina que debes hacer algo con ella. Si trabajas en un ministerio, querrás saber si la brecha viene bajando. Si diriges una universidad, si es distinta entre quienes estudiaron más. Si diseñas un subsidio, si golpea a quienes ganan poco o a quienes ganan mucho. La cifra es una sola, y las tres preguntas son diferentes. Ninguna se responde con el mismo gráfico.

En el capítulo anterior vimos qué formas lee bien el ojo. Queda por decidir cuál corresponde en cada caso, y aquí es donde muchos empiezan al revés, preguntándose si harán barras o líneas. Nuestro camino será otro. Tomaremos un solo tema, la brecha de ingresos entre mujeres y hombres, y le haremos cinco preguntas. Cada una va a pedir su forma, y la última nos llevará a un resultado que el promedio no deja sospechar.

## Una encuesta que representa a un país

La Encuesta Suplementaria de Ingresos (ESI) pregunta cada año, entre octubre y diciembre, cuánto ganan las personas ocupadas en Chile. Usamos un extracto de la base pública de 2025, con 38.729 personas y siete columnas. El ingreso es el neto mensual de la ocupación principal, es decir, lo que queda después de los descuentos.

<<datos>>

La columna `factor` merece atención. En Chile trabajan varios millones de personas y la encuesta habló con unas 39 mil, así que cada una representa a muchas otras. El **factor de expansión** dice a cuántas. Si lo olvidas y calculas un promedio simple, describes a la muestra y no al país.

Con el factor obtenemos 1.062.864 pesos para los hombres y 832.566 para las mujeres. Son las mismas cifras que publica el INE, y no las buscamos por curiosidad. Reproducir un número oficial antes de graficar es la revisión más barata que existe: si no coincide, hay un filtro o un factor mal puesto, y es mejor saberlo ahora.

## Dos barras que no dicen nada

Tenemos dos grupos y un número para cada uno. La costumbre sugiere dos barras.

<<primero>>

[[primero|Ingreso promedio de hombres y mujeres ocupados, 2025.]]

Con lo que sabemos del capítulo 2, la figura {f:primero} está bien hecha: usa largo, parte de cero y no miente. Pero ocupa media página para mostrar dos números que caben en una frase, y no dice si la brecha cambió, dónde es mayor ni a quiénes toca. El problema no está en las barras. Está en que elegimos la forma sin haber hecho una pregunta.

## Primero la pregunta

Vale la pena escribir la pregunta de verdad, con signos de interrogación. Suena escolar y funciona, porque el verbo que uses te lleva a la forma. La tabla {t:mapa} reúne los casos más comunes en economía.

| Si preguntas... | Estás viendo... | Parte con... |
|:--|:--|:--|
| ¿Cuánto es? | Una cifra | El número, sin gráfico |
| ¿Cómo cambió? | Una serie | Línea |
| ¿Dónde es mayor? | Una comparación | Barras o puntos, ordenados |
| ¿Cómo se reparte? | Una distribución | Histograma, percentiles |
| ¿De qué se compone? | Partes de un todo | Barra apilada al 100% |
| ¿Se mueven juntas? | Una relación | Dispersión ([capítulo 8](#relationships)) |

Table: (\#tab:c03mapa) De la pregunta a la forma.

La tabla es un punto de partida y no una ley. Aquí puedes recorrerla con la brecha: toca una pregunta y mira cómo cambia el gráfico.

<div class="forma-vivo"></div>

En lo que sigue construimos cada uno y leemos lo que dice.

## ¿Cómo cambió?

Cuando la pregunta es por el tiempo, la respuesta es una línea. El tiempo avanza en orden y la línea conecta cada año con el siguiente, de modo que la pendiente queda a la vista.

<<serie>>

[[serie|La brecha de ingresos promedio, 2018 a 2025.]]

En la figura {f:serie} la brecha está dibujada como un número negativo, lo que falta para llegar a la igualdad, que es el cero de arriba. Entre 2018 y 2025 pasó de 27,1 a 21,7%. El INE considera que esa baja es estadísticamente significativa, o sea, difícil de atribuir solo al azar de a quién se encuestó.

La tentación está en el último tramo. La línea mejora entre 2024 y 2025, y dan ganas de titular con eso. El mismo INE advierte que esa diferencia no es significativa. Una línea que termina mejorando invita a celebrar, así que conviene revisar ese último paso antes de escribir el título. En este caso podemos hablar de siete años, no del último.

## ¿Dónde es mayor?

La segunda pregunta compara grupos, y para eso sirven barras o puntos. Queremos saber si la brecha es distinta según el nivel de educación. Usamos el ingreso por hora de las personas asalariadas, para que no se mezcle con el hecho de que unas trabajen más horas que otras.

<<orden>>

[[orden|Ingreso por hora de mujeres y hombres asalariados según educación, 2025.]]

La figura {f:orden} descansa en dos decisiones. La primera es el **orden**. Las filas van por tamaño de la brecha, y con eso el patrón aparece sin buscarlo. Si estuvieran en orden alfabético, el lector tendría que hacer el ranking en la cabeza. La segunda es la barra gris que une los dos puntos de cada fila. El dato que nos importa no es cuánto gana cada grupo sino la distancia entre ambos, y la barra convierte esa distancia en un largo, la forma que mejor leemos junto a la posición.

Hay que tener cuidado con lo que mide ese largo. En pesos, la brecha de quienes tienen postgrado parece enorme al lado de la de enseñanza media. En porcentaje es 23,4 contra 15,1: mayor, aunque no tanto como sugiere el dibujo. Una misma cantidad de pesos pesa distinto en un sueldo alto que en uno bajo. Por eso el porcentaje va escrito junto a cada fila.

Fíjate además en que no unimos los niveles de educación con una línea. Entre "técnica" y "universitaria" no hay valores intermedios, y una línea los sugeriría.

## ¿Cómo se reparte?

Hasta aquí todo ha sido promedios. Un **promedio** resume a millones de personas en un punto, y ese resumen puede esconder casi cualquier cosa. Para ver a las personas detrás, contamos cuántas hay en cada tramo de ingreso. Eso es un **histograma**.

<<distribucion>>

[[distribucion|Cómo se reparten las personas ocupadas según su ingreso mensual, 2025.]]

La mayor parte de las barras de la figura {f:distribucion} se amontona a la izquierda, y hacia la derecha queda una cola larga y baja. La última barra vuelve a subir, pero es un efecto nuestro: reúne a todas las personas que ganan 3 millones o más. Agrupar la cola es legítimo siempre que el eje lo diga.

Con una forma así, el promedio y la **mediana** se separan. La mediana es el ingreso de la persona que queda justo en la mitad de la fila. La mitad de las mujeres gana 600.253 pesos o menos, y la mitad de los hombres, 701.985 o menos. En ambos grupos el promedio es bastante mayor, porque unos pocos ingresos muy altos lo empujan hacia arriba.

La consecuencia es incómoda. Medida en el promedio la brecha es 21,7%, y medida en la mediana es 14,5%. Las dos cifras son correctas. La primera compara la suma de todo lo que gana cada grupo, repartida en partes iguales. La segunda compara a la persona del medio. Quien cite una debería decir cuál es.

Mira ahora las dos primeras barras de cada panel. Bajo 400 mil pesos está 24% de las mujeres y 14% de los hombres. ¿Por qué hay tantas mujeres en los tramos bajos?

## ¿De qué se compone?

Una pista está en las horas. Dividimos a cada grupo según cuánto trabaja a la semana, y como las partes suman 100, usamos una barra apilada.

<<partes>>

[[partes|Personas ocupadas según horas de trabajo a la semana, 2025.]]

Trabaja 30 horas o menos 26% de las mujeres y 15% de los hombres. La figura {f:partes} pone ese tramo en naranjo y pegado al borde izquierdo, y no es casualidad. En el capítulo 2 vimos que en una barra apilada solo el tramo que toca la línea común se compara bien. El tramo más importante va ahí.

Es verdad que son partes de un todo, y alguien preguntará por la torta. Se justifica cuando hay un solo total, dos o tres partes y una diferencia evidente. Aquí tenemos dos totales, y dos tortas lado a lado obligan a comparar ángulos entre círculos distintos.

## La pregunta que faltaba

Las cuatro respuestas anteriores dejan una sospecha. Hay más mujeres con ingresos bajos y hay más mujeres con jornadas cortas. ¿Será la brecha la misma para quienes ganan poco y para quienes ganan mucho?

Para averiguarlo hacemos un ejercicio mental. Ponemos a todas las mujeres en una fila, de menor a mayor ingreso, y a los hombres en otra. Después comparamos a quienes ocupan el mismo lugar en cada fila. Ese lugar se llama **percentil**: el percentil 10 es la persona que gana más que 10% de su grupo, y el 50 es la mediana que ya conocemos.

<<final>>

[[final|La brecha en cada lugar de la fila de ingresos, para todas las personas ocupadas y para quienes trabajan más de 30 horas.]]

Empecemos por la línea gris de la figura {f:final}, que incluye a todas las personas ocupadas. En el percentil 10 la brecha es 50%: esa mujer gana la mitad que el hombre que ocupa el mismo lugar. Hacia el medio baja a 14,5%, y en el percentil 95 vuelve a subir, a 24%. La línea punteada es el promedio de 21,7% con que abrimos el capítulo. Casi nadie vive esa brecha.

La línea naranja deja solo a quienes trabajan más de 30 horas a la semana. A la izquierda, la brecha del percentil 10 se desploma de 50 a 6,5%. A la derecha casi no se mueve: en el percentil 95 sigue en 20%. Son dos brechas distintas con el mismo nombre. La de los ingresos bajos se relaciona sobre todo con las horas de trabajo pagado. La de los ingresos altos no.

Para quien diseña políticas la diferencia es enorme, porque una medida que ayude a ampliar jornadas tocaría la primera y dejaría intacta la segunda. Ninguno de los gráficos anteriores lo mostraba, y el promedio menos que ninguno.

## Lo que la figura no dice

Un resultado llamativo es el mejor momento para enfriar la cabeza y revisar qué estamos afirmando.

La figura no compara puestos iguales. Mezcla oficios, sectores y edades, y por lo tanto no prueba que a dos personas les paguen distinto por hacer lo mismo. Las horas, además, no son una explicación neutra. Trabajar menos horas pagadas puede ser una elección o puede ser lo que queda después de cuidar a otros. La encuesta deja ver la diferencia y calla el motivo.

Los dientes de la línea tampoco significan nada. La gente declara cifras redondas, como 500 o 600 mil pesos, y eso crea escalones. Para saber qué parte del dibujo es sólida, repetimos el cálculo 300 veces con muestras sacadas al azar de la misma encuesta. Es una técnica que se llama **bootstrap** y que responde a una pregunta sencilla: si hubiéramos encuestado a otras personas, ¿cuánto cambiaría el resultado? En el percentil 10 la brecha total quedó entre 47 y 50%, y en el 95, entre 19 y 29%. Las dos brechas resisten. Los saltos pequeños no.

Queda un último desencuentro posible. Las empresas que informan a la Comisión para el Mercado Financiero (CMF) bajo la norma NCG 461 publican su propia brecha, y en el informe con datos de 2024 fue 8,2% en cargos administrativos y medios y 10,2% en cargos ejecutivos. Es mucho menos que 21,7%. Nadie miente: esa medida usa el sueldo base bruto, compara dentro de un mismo tipo de cargo y solo cubre a las empresas que reportan. Cuando dos cifras del mismo tema no calzan, lo primero que hay que buscar es la definición.

## Antes de entregar

Agregamos estas preguntas a nuestra lista:

- [ ] ¿Puedo escribir la pregunta del gráfico en una línea? ¿La forma responde esa pregunta y no otra?
- [ ] Si es una sola cifra, ¿no bastaba con escribirla?
- [ ] ¿Las categorías siguen un orden que ayuda a leer?
- [ ] Si muestro un promedio, ¿sé qué tan lejos queda de la mediana?
- [ ] ¿Las partes suman 100 y son cinco o menos?
- [ ] ¿Usé los factores de expansión y reproduje una cifra oficial?
- [ ] ¿El título evita afirmar una causa que los datos no prueban?

En este capítulo hicimos seis gráficos con los mismos datos, y si alguien los pide de nuevo el próximo año, cuando salga la ESI 2026, habrá que rehacerlos todos. ¿Podrías? ¿Podría hacerlo otra persona, en otro computador, sin llamarte? El capítulo siguiente se ocupa de que la respuesta sea sí.

## Ejercicios

1. Toma un tema que conozcas, como el desempleo o el crédito.
    a. Escribe una pregunta para cada fila de la tabla {t:mapa}.
    b. ¿Cuál no puedes responder con los datos que tienes? ¿Qué dato te falta?
2. Repite el gráfico final con otros grupos.
    a. Hazlo solo con personas asalariadas. ¿Sigue habiendo dos brechas?
    b. Hazlo solo con quienes tienen educación universitaria. ¿Qué cambia en los ingresos bajos?
    c. ¿Qué cantidad de personas queda en cada caso? ¿Confías igual en los extremos?
3. Busca una noticia que cite un ingreso promedio.
    a. Con la ESI, calcula qué porcentaje de las personas ocupadas gana menos que esa cifra.
    b. Reescribe el titular para que no se pueda malinterpretar.

## Para seguir leyendo

La base de la ESI y su manual están disponibles en el sitio del INE, y es un buen lugar para practicar, porque la encuesta trae muchas más columnas que las siete que usamos. El reporte sobre las empresas que informan a la CMF muestra bien cuánto cambia una brecha según cómo se la defina.

- INE (2026). [Encuesta Suplementaria de Ingresos](https://www.ine.gob.cl/estadisticas-por-tema/mercado-laboral/encuesta-suplementaria-de-ingresos), base de datos, síntesis de resultados y manual de usuario, 2025.
- Ministerio de Hacienda, Ministerio de Economía y Fundación ChileMujeres (2026). [VII Reporte de Indicadores de Género en las Empresas en Chile 2025](https://cms.hacienda.cl/pub/asset/2a974661eaa96/archivo).

**Datos.** Los promedios y su evolución son cifras del INE. Los cálculos por percentil, tramo y horas son del libro.

Código completo: [cap03.R](codigo/cap03.R) y [cap03.py](codigo/cap03.py). Datos: [ingresos_2025.csv](datos/ingresos_2025.csv).
