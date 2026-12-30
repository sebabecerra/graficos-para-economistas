# Interactividad con plotly {#interactivity}

En marzo de 2016 se reunieron en Pamplona los periodistas que hacen algunos de los mejores gráficos del mundo. El *New York Times* era uno de los invitados más esperados, porque sus gráficos interactivos habían marcado una época, y uno de ellos ganó ese mismo año el premio principal del encuentro. Archie Tse, editor de gráficos del diario, tituló su charla "Por qué estamos haciendo menos interactivos".

Quien mejor resumió la idea fue Alberto Cairo, que estaba en la sala: al madurar, el equipo se había dado cuenta de que la mejor forma de contar una historia con datos es, a menudo, estática. Lo decían quienes mejor sabían hacer lo contrario.

La experiencia es fácil de comprobar. Un gráfico que se mueve impresiona en una demostración, y después casi nadie lo toca. La gente baja por la página. Si el mensaje estaba escondido detrás de un botón, no lo vio. Eso no vuelve inútil a la interacción. Al final del [capítulo 8](#relationships) teníamos 164 países y espacio para unos pocos nombres, y ahí pasar el cursor sobre un círculo resuelve un problema real. En este capítulo construimos gráficos que se pueden tocar, con una regla que vamos a poner a prueba en cada paso: **el mensaje se entiende sin tocar nada, y la interacción agrega el detalle**.

## Por dónde pasa el petróleo

En el [capítulo 7](#comparing-assets-and-countries) vimos que el petróleo llegó a más del doble de su precio en 2026, y dejamos pendiente el motivo. Una parte de la respuesta es geográfica. Casi todo el petróleo que viaja por mar pasa por unos pocos lugares angostos, los **estrechos**, y cuando uno se complica el efecto se siente lejos.

La EIA estima cuántos barriles pasan por cada uno. Usamos sus cifras desde 2020 hasta el primer semestre de 2025, en millones de barriles diarios.

<<datos>>

La última columna compara cada estrecho con los 79,8 millones de barriles diarios que viajan por mar en todo el mundo. No suma 100, ni debería. Un barril que va del golfo Pérsico a China pasa por Ormuz *y* por Malaca, y se cuenta en los dos. Guarda este detalle, porque más adelante va a descartar una forma de gráfico.

::: {.aviso}
**Los datos terminan antes de la crisis de 2026.** Muestran el efecto de los ataques a barcos en el mar Rojo desde fines de 2023. No incluyen lo que pasó en 2026 en el estrecho de Ormuz, que la EIA sigue en su informe mensual de corto plazo. Un mapa interactivo parece "en vivo", y por eso la fecha de los datos tiene que estar a la vista.
:::

## Un mapa en una línea

Usamos **plotly**, una biblioteca que existe para R y para Python y que produce gráficos para el navegador. Con ella, un mapa interactivo ocupa una sola instrucción.

<<primero>>

Pasa el cursor sobre un círculo, o tócalo si estás en el celular.

::: {.interactiva data-fig="cap09-primero"}
[Mapa interactivo de los estrechos sin arreglar. Necesita JavaScript.]{.fijo}
:::

El mapa responde al instante, y lo que responde son la latitud y la longitud, que nadie pidió. No dice qué estrecho es. Si no lo tocas, no dice nada en absoluto. Es interactivo y no informa, el equivalente moderno de las barras sin título del capítulo 1.

## Que hable antes de que lo toquen

Aplicamos la regla en orden, primero lo que se ve sin tocar. Escribimos los nombres sobre el mapa, usamos el color para mostrar si pasa más o menos petróleo que en 2023 y ponemos un título que afirme algo.

Después viene el texto que aparece al pasar el cursor. Uno bueno tiene tres partes: qué es, cuánto es y contra qué compararlo. Todo con unidades y con la coma y el punto que usa el lector.

<<mapa>>

::: {.interactiva data-fig="cap09-mapa"}
![](img/cap09-fija-r.png){.fijo width=100%}
:::

*Naranjo: pasa menos petróleo que en 2023. Azul: pasa más. El área del círculo es la cantidad en el primer semestre de 2025. Fuente: EIA, marzo de 2026.*

Mira el mapa sin tocarlo. Hay naranjo en las dos puertas del mar Rojo, Suez y Bab el-Mandeb, y el único azul grande está en el extremo sur de África. Los barcos que evitan el mar Rojo dan la vuelta al continente, y el título ayuda a verlo.

También hay algo que el mapa no dice. Ormuz y Malaca son naranjos, igual que Bab el-Mandeb, y el color no distingue una caída pequeña de una enorme. Tócalos. Ormuz bajó 4% y Bab el-Mandeb 55%. Aquí el cursor hace su trabajo, que es ampliar, y nosotros anotamos una debilidad que la versión fija del final tendrá que resolver.

Hay un detalle en el código que conviene copiar. El argumento `dragmode` en falso evita un problema típico del celular, en que el lector intenta bajar por la página y termina arrastrando el mapa.

## ¿Tenía que ser un mapa?

Que haya lugares en los datos no obliga a hacer un mapa. El mapa responde *dónde*, y aquí se justifica porque la geografía es la historia: sin ver África no se entiende el desvío. Si la pregunta fuera *cuánto*, las barras o los puntos ganan, porque ya sabemos lo mal que se comparan dos círculos, y peor si están en océanos distintos.

Otra opción popular es el **árbol de áreas**, donde cada rectángulo es una parte de un total. Funciona con una cartera de inversiones, con las exportaciones por producto o con el gasto del gobierno. Aquí sería un error, y ya sabes por qué: los estrechos no son partes de un total, ya que un mismo barril se cuenta en varios.

La tabla {t:cuando} extiende la pregunta a la interacción misma.

| Conviene | No conviene |
|:--|:--|
| Hay muchos casos y cada lector busca el suyo | Hay un mensaje y pocos datos |
| El lector necesita el valor exacto | Se va a imprimir o a leer en un PDF |
| Hay que elegir el período o el país | Va en una presentación, donde nadie más tiene el cursor |
| Se va a usar muchas veces, como un panel | Se va a mirar una vez, diez segundos |

Table: (\#tab:c09cuando) Cuándo vale la pena la interacción.

## Donde tocar sirve de verdad

Hay una situación que cumple casi toda la primera columna: una serie diaria de siete años. A un lector le importa el último trimestre y a otro la historia completa, y ninguna versión fija contenta a los dos. Tres botones lo resuelven.

<<precio>>

::: {.interactiva data-fig="cap09-precio"}
[Precio diario del Brent desde 2020. Necesita JavaScript.]{.fijo}
:::

*Datos diarios al 22 de diciembre de 2026. Fuente: EIA.*

Prueba "3 meses" y luego "Todo". El eje vertical parte siempre en cero, y no por la regla de las barras, que aquí no corre, sino para que el tamaño de las alzas se pueda comparar entre una ventana y otra. Si el eje se ajustara solo, cualquier trimestre tranquilo parecería una tormenta.

Aquí aparece también el resto de la respuesta que buscábamos. En diciembre, la EIA atribuía los altos precios de fines de 2026 a que el tránsito por Ormuz seguía restringido y a los ataques contra instalaciones petroleras de la región. Por ese estrecho pasaba más de una cuarta parte del petróleo que viaja por mar.

Podríamos haber animado la serie, con la línea avanzando sola. No lo hicimos. Una animación obliga a esperar y a recordar, y para comparar dos momentos hay que tenerlos a la vista a la vez.

## Un archivo que dure

El resultado es una página HTML que se abre en cualquier navegador. Hay dos maneras de guardarla, y elegir mal se paga más tarde.

<<publicar>>

Con plotly *adentro*, el archivo pesa unos 4 MB, se abre sin internet y seguirá funcionando en diez años. Con plotly *enlazado*, pesa muy poco, pero necesita conexión y que el servidor externo siga existiendo. Para enviar por correo o archivar conviene la primera. Para una página con varios gráficos se carga la biblioteca una sola vez, que es lo que hace este libro.

Los mapas de plotly piden además los contornos de los países a internet. Muchas instituciones bloquean sitios externos, así que prueba el archivo desde dentro de su red antes de anunciarlo.

Pruébalo también en un celular de verdad. Ahí no hay cursor, los textos se enciman y el dedo tapa justo el dato que uno quiere ver.

## La versión que no se toca

Queda el gráfico que casi todos van a ver. Es el que va en el informe, en el correo y en la red social, y el que ve quien imprime la página. No es una copia pobre del mapa. Como la pregunta ahora es cuánto cambió cada estrecho, la forma también cambia.

<<fija>>

[[fija|El cambio en cada estrecho entre 2023 y el primer semestre de 2025.]]

Por Bab el-Mandeb, la entrada al mar Rojo, pasaba 55% menos petróleo que en 2023. Por el canal de Suez y su oleoducto, 44% menos. Por el cabo de Buena Esperanza, 47% más. Todo eso está en la figura {f:fija} sin tocar nada, y en Malaca y Ormuz se ve además que lo más grande casi no se movió.

Agrega siempre un **texto alternativo**, una o dos frases que describen la imagen para quien usa un lector de pantalla. Escribirlo es también un buen examen. Si no puedes decir en dos frases qué muestra el gráfico, todavía no está listo.

## Antes de entregar

- [ ] ¿Se entiende el mensaje sin tocar el gráfico?
- [ ] ¿El texto del cursor dice qué, cuánto y contra qué, con unidades?
- [ ] ¿Los números usan la coma y el punto del idioma del lector?
- [ ] ¿Lo probé en un celular, y puedo bajar por la página sin quedar atrapado?
- [ ] ¿La fecha de los datos está a la vista?
- [ ] ¿Hay una versión fija y un texto alternativo?
- [ ] ¿Sé si el archivo necesita internet para funcionar?

Aquí termina la segunda parte. Sabemos buscar los datos, revisarlos, compararlos, relacionarlos y decidir si vale la pena que se muevan. Todo lo que mostramos, eso sí, ya había ocurrido. En una institución los gráficos más delicados son otros, los que hablan de lo que todavía no pasa. El capítulo siguiente entra a un banco central por esa puerta y dibuja la inflación de los próximos dos años sin prometer lo que nadie sabe.

## Ejercicios

1. Mira el mapa del capítulo sin tocarlo durante diez segundos.
    a. Escribe qué entendiste. ¿Qué se pierde si el lector nunca lo toca?
    b. Haz lo mismo con un gráfico interactivo de la prensa.
2. El archivo trae datos desde 2020.
    a. Agrega al texto del cursor el valor de cada año.
    b. Agrega ahora un menú para elegir el año de comparación. ¿Mejoró o solo se complicó?
3. Busca un dato que sí sea parte de un total, como las exportaciones por producto.
    a. Haz un árbol de áreas y dibuja lo mismo con barras.
    b. ¿Cuál usarías con cinco productos? ¿Y con cincuenta?

## Para seguir leyendo

La nota de Nieman Lab sobre el encuentro de 2016 resume la charla de Tse y las reacciones que provocó. El artículo de Hohman y coautores defiende la otra cara, con ejemplos en que la interacción enseña lo que una figura quieta no puede.

- Hohman, F., Conlen, M., Heer, J. y Chau, D. H. (2020). [Communicating with Interactive Articles](https://distill.pub/2020/communicating-with-interactive-articles/). *Distill*.
- Nieman Lab (2016). [At the Malofiej Infographics World Summit, the best form of storytelling is often static](https://www.niemanlab.org/2016/03/at-the-malofiej-infographics-world-summit-the-best-form-of-storytelling-is-often-static/).

**Datos.** U.S. Energy Information Administration (2026): [World Oil Transit Chokepoints](https://www.eia.gov/international/content/analysis/special_topics/World_Oil_Transit_Chokepoints), actualizado en marzo de 2026 (Panamá se informa por año fiscal y Suez incluye el oleoducto SUMED); [Short-Term Energy Outlook, diciembre de 2026](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf); y [precio spot del Brent](https://www.eia.gov/dnav/pet/hist/RBRTED.htm), obtenido de [github.com/datasets/oil-prices](https://github.com/datasets/oil-prices). Contornos del mapa: [Natural Earth](https://www.naturalearthdata.com/), dominio público.

Código completo: [cap09.R](codigo/cap09.R) y [cap09.py](codigo/cap09.py). Datos: [estrechos.csv](datos/estrechos.csv) y [brent.csv](datos/brent.csv).
