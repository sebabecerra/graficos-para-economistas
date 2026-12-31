# El desafío de la red de fondos {#fund-network}

El 3 de abril de 1933, el *New York Times* publicó una entrevista con el psiquiatra Jacob Moreno bajo un título que prometía una nueva geografía de las emociones. El dibujo que mostraba eran triángulos y círculos unidos por líneas. Los triángulos eran niños, los círculos eran niñas, y las líneas decían quién era amigo de quién en un curso de cuarto básico. De un vistazo se veía que casi ninguna línea cruzaba de un grupo al otro.

Moreno llamó a esos dibujos **sociogramas**, y tenía una regla para hacerlos bien: mientras menos líneas se crucen, mejor. Con un curso se puede cumplir a mano. Con seiscientos puntos hay que pedirle ayuda a la física.

[[final|Seiscientos cincuenta y nueve fondos que invierten unos en otros.]]

Un fondo de inversión puede comprar cuotas de otro fondo, que a su vez compra las de un tercero. Quien invierte en el primero suele no saber dónde terminó su plata, y a un supervisor le interesa mucho saberlo. La figura {f:final} muestra esa trama. El desafío es dibujarla desde cero.

::: {.aviso}
**Esta red es simulada.** El [gráfico original](https://sebabecerra.github.io/redes-interconexion/) muestra 744 fondos chilenos y sus 1.541 inversiones cruzadas en 2024, con el nombre de cada uno. Aquí los fondos y las administradoras son inventados. Conservamos las proporciones que le dan su forma: los tres tipos de fondo, unas pocas administradoras grandes y una mayoría de inversiones dentro de la misma casa.
:::

## Qué lo hace difícil

1. **Los puntos no tienen lugar.** En todos los gráficos anteriores los datos decían dónde iba cada cosa. Aquí solo sabemos quién se conecta con quién. El lugar hay que inventarlo.
2. **Es muy fácil hacer una bola de pelos.** Con 1.500 líneas, casi cualquier dibujo termina en una maraña que impresiona y no dice nada.
3. **Cada punto tiene cuatro cosas que decir**: qué tipo de fondo es, de quién es, cuánto lo buscan los demás y hacia dónde van sus flechas.
4. **El lector va a creer que la cercanía significa algo**, aunque en parte sea un accidente del dibujo.

## Inténtalo primero

Toma cinco monedas y ponlas en la mesa. Decide que la 1 está conectada con la 2, la 2 con la 3, la 3 con la 1 y la 4 con la 5. Ahora acomódalas para que se entienda. ¿Qué hiciste? Lo más probable es que hayas acercado las conectadas y separado las demás. Eso es todo el algoritmo.

<details>
<summary>Pista 1: ¿cómo se guarda una red?</summary>

En dos tablas. Una tiene una fila por punto, con sus características. La otra tiene una fila por línea, con dos columnas: desde y hacia.

</details>

<details>
<summary>Pista 2: ¿cómo se le explica a un computador lo de las monedas?</summary>

Con fuerzas. Imagina que todas las monedas son imanes que se rechazan y que cada conexión es un elástico. Sueltas todo y esperas a que se quede quieto.

</details>

<details>
<summary>Pista 3: ¿por qué no se queda temblando?</summary>

Porque cada paso permite moverse un poco menos que el anterior. Al principio los puntos cruzan el mapa y al final apenas se ajustan.

</details>

## Dos tablas

<<datos>>

Necesitamos números para trabajar con las líneas, así que cambiamos cada nombre por su posición en la tabla de fondos. Con eso, contar conexiones es inmediato. El **grado** de un punto es cuántas líneas lo tocan.

<<numeros>>

De las 1.500 inversiones, 75% van a un fondo de la misma administradora. Es la conclusión del gráfico y la sabemos antes de dibujar. Conviene recordarlo. En las redes la tentación es dibujar primero y buscar la historia después, y en una maraña siempre se encuentra alguna.

## Las fuerzas

Los paquetes de redes, `igraph` en R y `networkx` en Python, traen esto hecho. Lo escribimos una vez a mano porque son veinte líneas y porque así se entiende qué está inventando el programa cuando ubica un punto.

<<fuerzas>>

Hay tres fuerzas. Todos se empujan, y los que tienen más conexiones empujan más, para que no queden enterrados. Los conectados se atraen. Y una gravedad suave tira hacia el centro, porque sin ella los fondos sueltos se irían al infinito. Las constantes, 0,02, 1,5 y 0,05, se eligieron probando.

Partimos con los fondos en un círculo, ordenados por administradora. No es obligatorio, y muchos programas parten de posiciones al azar. Con un comienzo fijo el dibujo sale igual cada vez, que es lo que uno quiere cuando el gráfico va en un informe.

<<inicio>>

<<colores>>

<<pasos>>

[[pasos|La misma red al empezar, después de 30 pasos y después de 300.]]

En la figura {f:pasos} se ve cómo aparecen los grupos. Las fuerzas no saben nada de administradoras. Solo saben de líneas. Que los colores terminen juntos es un resultado, y confirma el 75%.

Este es el mismo truco con que separamos los nombres en el [capítulo 11](#oil-funnel). Allá empujábamos etiquetas en una línea. Aquí empujamos puntos en un plano, y agregamos elásticos.

## Que cada cosa diga una sola

Hay cuatro datos por punto y hay que repartirlos entre las señales que vimos en el [capítulo 2](#how-the-eye-reads). El **color** es la administradora. La **forma** es el tipo de fondo. El **tamaño** es cuántos otros fondos invierten en él. Las **flechas** llevan el color de quien invierte.

La decisión más útil fue renunciar. Hay cuarenta administradoras y el ojo no distingue cuarenta colores. Pintamos las ocho más grandes, escribimos su nombre sobre el grupo y dejamos el resto en gris. Los fondos privados, que no pertenecen a ninguna, van en negro.

<<final>>

Las líneas son curvas y transparentes por una razón práctica. Donde se juntan muchas, la zona se oscurece sola, y dos fondos que invierten uno en el otro muestran dos arcos y no una línea encima de otra.

## El mapa completo

Hay lectores que no quieren la conclusión. Quien supervisa fondos busca uno por su nombre, y para esa persona nuestro gris es información que falta. El original está hecho para ella: todos los fondos con su nombre, un color para cada administradora y flechas más gruesas donde hay más plata comprometida.

Cuarenta colores no caben en una paleta que el ojo distinga. El truco es partir de nueve que sí se distinguen y rellenar los espacios entre ellos con mezclas. R lo trae en `colorRampPalette`. En Python son dos líneas.

<<cuarenta>>

El color deja de identificar por sí solo. Lo que hace es mostrar vecindarios, y el nombre bajo cada figura confirma cuál es. Las posiciones ya las tenemos, así que falta dibujar.

<<total>>

[[lado|A la izquierda, el gráfico original, achicado a propósito para que no se lean los nombres reales. A la derecha, el que produce este código.]]

[[total|Los 659 fondos con su nombre y las cuarenta administradoras con su color.]]

La figura {f:total} es un archivo grande. En papel los nombres se leen con lupa, y en pantalla hay que acercarse. Es normal. Un mapa así funciona como la guía de calles de una ciudad, que nadie lee entera.

¿Cuál de los dos usar? La figura {f:final} va en un informe, porque dice una cosa. La {f:total} va en una herramienta de consulta. El error es poner la segunda donde iba la primera.

## Buscar un fondo

El original tiene una lista para elegir un fondo y apagar todo lo demás. Es lo que convierte la maraña en algo que se consulta. Aquí está la nuestra. Escribe un código, toca un punto, acércate con los botones o arrastra una figura para despejar la zona.

<div class="red-viva"></div>

En papel no se puede tocar nada, así que hay que elegir por el lector. Tomemos G01-04 y dibujemos solo a sus vecinos. Quienes invierten en él van a la izquierda y aquellos en que invierte, a la derecha. Ahora que son veintitrés flechas, la posición sí puede significar algo: están ordenados por porcentaje.

<<vecinos>>

[[vecinos|Quiénes invierten en G01-04 y en quiénes invierte.]]

En la figura {f:vecinos} hay algo que en el mapa no se ve. G01-27 y G01-31 aparecen en los dos lados. G01-31 puso 10,6% de su cartera en G01-04, que a su vez tiene 0,4% en G01-31. Son fondos que se compran entre ellos, y un supervisor empezaría por ahí.

## Qué se puede leer y qué no

La posición de cada punto **no tiene unidades**. No hay eje horizontal ni vertical. Si das vuelta el mapa como un espejo, dice lo mismo. Solo importa quién está cerca de quién, y ni eso es exacto: dos fondos pueden quedar juntos porque comparten vecinos, o porque no había otro lugar donde ponerlos.

Se puede leer, entonces, que hay grupos, que algunos fondos hacen de puente y que unos pocos reciben de muchos. No se puede leer que G08 es "lejano" a G01 en ningún sentido económico. Cuando necesites comparar cantidades, usa barras. Para eso contamos antes de dibujar.

## Estar conectado no es estar en peligro

Un gráfico así invita a una pregunta de supervisor: si un fondo tiene problemas, ¿a quién le llegan? Tomemos el más buscado, G01-17. Podemos seguir las flechas hacia atrás, a quienes invierten en él, a quienes invierten en esos, y así.

Hay dos maneras de contar. Una es ver quiénes están conectados. La otra es ver cuánto tienen en juego, multiplicando los porcentajes en el camino. Si un fondo puso 10% en otro que tiene 5% en G01-17, lo que arriesga es 0,5%.

<<ola>>

<<impacto>>

[[ola|Conectados con G01-17 y expuestos a G01-17.]]

Hay 314 fondos conectados, casi la mitad de la red. Solo 24 tienen más de 0,1% de su cartera en juego, y 14 más de 1%. Las dos figuras salen de los mismos datos. La de la izquierda sirve para asustar y la de la derecha para trabajar.

También la segunda tiene un límite. Supone que las pérdidas se reparten en proporción y que nadie sale corriendo. En una crisis de verdad la gente retira su plata por miedo, y ahí las conexiones pesan más de lo que dice la multiplicación.

## Tu versión

Hay redes en todas partes: qué países comercian entre sí, qué directores se repiten en las empresas, qué ramos piden a cuáles en tu carrera. Empieza con menos de cincuenta puntos. Escribe la conclusión como un número antes de dibujar, y revisa después si el dibujo la muestra. Si no la muestra, tal vez era una tabla.

## Antes de entregar

- [ ] ¿Tengo una conclusión en números que no depende del dibujo?
- [ ] ¿Un color, un tamaño y una forma significan una sola cosa cada uno?
- [ ] En el gráfico que lleva la conclusión, ¿uso ocho colores o menos y el resto en gris?
- [ ] Si alguien va a consultar el mapa, ¿puede buscar un nombre?
- [ ] ¿El gráfico avisa que la posición no tiene unidades?
- [ ] ¿Sale igual si lo vuelvo a correr?
- [ ] ¿Distinguí entre estar conectado y tener algo en juego?
- [ ] Si los datos son reales, ¿puedo publicar los nombres?

Con seiscientos puntos aprendimos a apagar casi todo para que se vean ocho. El próximo desafío lleva esa idea al límite. Son treinta y nueve líneas y solo una importa.

## Ejercicios

1. Parte desde posiciones al azar, con semilla fija, y compara el mapa con el del capítulo.
    a. ¿Qué cambió? ¿Qué se mantuvo?
    b. ¿Cuál de esas dos cosas pondrías en el título?
2. Cambia la gravedad de 0,05 a 0,5 y luego a 0. Describe lo que hace en una frase.
3. Repite el cálculo de exposición con G10-12, el segundo más buscado. ¿Cuántos fondos arriesgan más de 0,1%?
4. Dibuja los vecinos de G01-17 y escribe el título. ¿Cuántos fondos aparecen a los dos lados?
5. Haz el mapa completo con ocho colores repetidos cinco veces en lugar de las mezclas. ¿Qué error puede cometer alguien que lo mira rápido?
6. Más difícil: muestra el 75% sin ninguna red, con una tabla de colores en que las filas son las administradoras que invierten y las columnas las que reciben. ¿Cuál entiende más rápido alguien que nunca vio una red?

## Para seguir leyendo

El artículo de Venturini, Jacomy y Jensen explica qué se puede leer en un mapa de red y qué no, y cuenta la historia desde Moreno. Fruchterman y Reingold publicaron en 1991 la receta de fuerzas de la que derivan casi todas, incluida la nuestra.

- Fruchterman, T. M. J. y Reingold, E. M. (1991). [Graph drawing by force-directed placement](https://doi.org/10.1002/spe.4380211102). *Software: Practice and Experience*, 21(11).
- History of Information. [Jacob Moreno publica en el *New York Times* un mapa de emociones](https://www.historyofinformation.com/detail.php?id=3334), 3 de abril de 1933.
- Venturini, T., Jacomy, M. y Jensen, P. (2021). [What do we see when we look at networks](https://doi.org/10.1177/20539517211018488). *Big Data & Society*, 8(1).

**Datos.** Simulados para este libro con semilla fija, con el guion [simular.py](https://github.com/sebabecerra/graficos-para-economistas/blob/main/datos/simular.py). Los fondos y las administradoras no existen.

Código completo: [cap14.R](codigo/cap14.R) y [cap14.py](codigo/cap14.py). Datos: [red_fondos.csv](datos/red_fondos.csv) y [red_inversiones.csv](datos/red_inversiones.csv).
