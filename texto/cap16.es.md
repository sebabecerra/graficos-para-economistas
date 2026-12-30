# Publicar bien {#publish-it-well}

En 2010 dos economistas de Harvard, Carmen Reinhart y Kenneth Rogoff, publicaron un artículo corto con un resultado fácil de recordar. Cuando la deuda de un país pasa de 90% de su producto, el crecimiento promedio se vuelve negativo, −0,1%. La cifra se citó en parlamentos y ministerios durante los años de ajuste que vinieron después de la crisis.

Tres años más tarde Thomas Herndon, un estudiante de doctorado de la Universidad de Massachusetts, trató de repetir el cálculo y no pudo. Les pidió la planilla a los autores, que se la mandaron. Adentro había una fórmula de promedio que terminaba antes de tiempo y dejaba fuera a cinco países. Junto con sus profesores Michael Ash y Robert Pollin encontró además diferencias en qué años se habían incluido y en cómo se ponderaban. Con sus correcciones, el crecimiento sobre el umbral era de 2,2%. Reinhart y Rogoff reconocieron el error de la planilla y rechazaron las otras críticas.

El debate de fondo siguió. Para nosotros importa otra cosa. **Nadie que mirara el resultado podía ver la falla**, y se descubrió solo porque alguien pudo rehacer el trabajo. Este capítulo trata de lo que pasa entre un buen gráfico y un gráfico publicado. Son tres problemas: que muchos gráficos parezcan de la misma mano, que un informe se pueda rehacer sin copiar nada y que no salga lo que no debía salir.

## Un estilo que vive en el código

Al principio, el equipo de datos de la BBC ajustaba a mano cada gráfico hecho en R para llevarlo del aspecto del programa al de la cadena. Lo resolvió con una función. Hoy cualquiera del equipo hace su gráfico, agrega una línea y queda con el estilo de la casa. Muchas instituciones todavía tienen lo contrario, un PDF de cuarenta páginas que dice qué azul usar y que nadie abre.

La nuestra cabe en una pantalla.

<<datos>>

<<estilo>>

Fíjate en lo que recibe. Hay un tamaño de letra, `base`, y todos los demás se calculan a partir de él. En un momento veremos por qué.

<<comparar>>

[[estilo|Arriba, los gráficos como salen del programa. Abajo, los mismos con la función de estilo.]]

En la figura {f:estilo} ningún gráfico de abajo es una obra maestra. Pero parecen parte del mismo informe, y el lector que aprendió a leer el primero ya sabe leer el segundo. Eso es lo que compra un estilo, **menos cosas que aprender en cada página**.

Una buena función de estilo decide lo que se repite, como letras, colores, líneas y la posición del título. No decide lo que cambia, que es la forma, el título y qué se destaca. Si empiezas a agregarle opciones para cada caso raro, déjala como estaba y arregla el caso raro aparte.

### Un gráfico, dos tamaños {-}

El mismo gráfico va al informe y a la presentación. Lo habitual es copiarlo de uno y estirarlo en la otra.

[[lamina|El mismo gráfico proyectado, con dos tamaños de letra.]]

La lámina de la izquierda usa la letra del informe. En el papel se leía muy bien, porque el papel está a cuarenta centímetros. La de la derecha se lee desde la última fila. Como en la función todo depende de `base`, alcanza con decir dónde se va a usar.

<<medidas>>

Los números son un punto de partida. La prueba verdadera es proyectar la lámina y pararse al fondo de la sala.

## Un informe que se escribe solo

Es la noche antes de publicar y cambia un dato. Hay que rehacer el gráfico, y también la frase del segundo párrafo que lo menciona, y el resumen, y la lámina siete. Casi todos los errores de los informes nacen ahí, en una cifra que se copió a mano y quedó vieja.

La solución es no copiar nunca. Si el gráfico sale del dato, la frase también puede.

<<parrafo>>

La función tiene más que ver con escribir que con programar. Alguien tuvo que pensar qué palabras corresponden cuando la inflación está sobre la meta, bajo ella o justo en ella, y cuándo vale la pena decir "la más alta desde". Probémosla con un dato distinto y con el informe de cuatro meses atrás.

<<cambio>>

El número cambió y el "por encima" pasó a ser "por debajo". Con una frase escrita a mano, el número se corrige y la palabra se queda.

No escribas así todo el informe. Sirve para lo que se repite todos los meses. La interpretación, el *por qué* y el *qué significa*, la escribe una persona, y cada vez de nuevo.

### El documento {-}

[Quarto](https://quarto.org) es un programa gratuito que junta texto y código, y entrega un PDF, un Word o una página web. El archivo es un texto común. El párrafo de arriba quedaría así:

<pre class="sourceCode"><code>---
title: "Informe mensual de precios"
format: pdf
---
&#8203;
&#96;&#96;&#96;{python}
&#35;| echo: false
from informe import ipc, parrafo, linea, revisar
assert revisar(ipc, "2026-11-01") == "Datos al día"
&#96;&#96;&#96;
&#8203;
&#96;{python} parrafo(ipc)&#96;
&#8203;
&#96;&#96;&#96;{python}
&#35;| echo: false
linea()
&#96;&#96;&#96;</code></pre>

Aquí `informe.py` sería un archivo tuyo con las funciones de este capítulo. En R se escribe igual, cambiando `{python}` por `{r}`. Cuando llega el dato nuevo se vuelve a generar el documento y todo cambia junto. Este libro está hecho con la misma idea: ningún resultado que ves debajo de un código fue copiado a mano.

### Que se detenga cuando algo está mal {-}

Automatizar tiene un peligro. Un informe que se arma solo también se arma solo con datos malos. Por eso, antes del primer gráfico, va una revisión.

<<revisar>>

La primera línea es la serie de verdad. La segunda es una copia estropeada a propósito, sin un mes, con un 48% de inflación y con el cierre equivocado. Una planilla la habría dibujado sin protestar. Esta función la detiene y dice por qué. La fecha de cierre parece un detalle, y es la que atrapa el error más común, publicar el informe de diciembre con los datos de noviembre.

## Lo que no se puede mostrar

Quien trabaja en un banco central, un regulador o una oficina de estadísticas ve datos de empresas y personas con nombre. Puede publicar totales y nunca los casos. Parece fácil: se suman las ventas por sector y listo.

::: {.aviso}
**Las treinta empresas de esta sección son inventadas.** Es la única manera de mostrar un error de confidencialidad sin cometerlo.
:::

[[secreto|Ventas por sector, antes y después de agrupar.]]

El gráfico de arriba no nombra a nadie y revela a varias. Hay dos puertos. El gerente de uno conoce sus propias ventas, 172, las resta del total de 412 y obtiene las de su competencia, 240, sin error alguno. En energía hay tres empresas, lo que parece mejor. Pero una es enorme. La segunda resta lo suyo, 61, y llega a 948, cuando la cifra verdadera es 910. Se equivoca en un 4%.

Entonces no basta con contar empresas. Hay que ponerse en el lugar del segundo más grande y preguntar cuánto podría acercarse.

<<secreto>>

La columna del error dice en qué porcentaje se equivocaría ese competidor. Aquí pedimos dos cosas para publicar, al menos cuatro empresas y un error de 20% o más. Son umbrales de ejemplo. Cada oficina fija los suyos, y muchas no los hacen públicos. Las oficinas de estadística llaman a estas pruebas *regla de frecuencia* y *regla p%*.

¿Y si borramos las dos barras de color naranja? Haz la resta. Si en alguna parte se publicó el total de la economía, 4.264, alguien puede quitarle los cuatro sectores visibles y obtener la suma de los dos escondidos. Con un solo sector borrado tendría la cifra exacta. **Un dato oculto que se puede calcular no está oculto.**

La salida más limpia es agrupar.

<<agrupar>>

<<barras>>

Se perdió detalle y ahora se puede publicar. El grupo nuevo tiene cinco empresas, y la segunda más grande se equivocaría en casi 30%. La nota debería decir que dos sectores van juntos y por qué. El lector lo entiende, y así nadie cree que se escondió algo por conveniencia.

El mismo cuidado vale para los mapas con un punto por empresa, los promedios de grupos chicos y los gráficos donde se ve un caso extremo. También para los archivos: un gráfico pegado en una presentación a veces lleva la planilla completa adentro.

## Tener permiso

Que un dato se pueda descargar no significa que se pueda volver a publicar. Al preparar este libro encontramos tres situaciones distintas.

- El Instituto Nacional de Estadísticas de Chile permite reutilizar sus datos si se lo cita y si lo derivado se comparte con la misma licencia. Van incluidos.
- El Banco Central de Chile pide autorización para distribuir su material. No la necesitábamos para enseñar un método, y por eso la tasa del [capítulo 4](#setting-up-the-workshop) y las proyecciones del [capítulo 10](#inflation-fan) son inventadas.
- Los datos de la EIA, del gobierno de Estados Unidos, son de dominio público. Se citan igual, porque la cita es para el lector y no para el abogado.

Cuando no hay permiso queda un camino que usamos en los capítulos 4, 10, 12, 13 y 14, simular datos con la misma forma y decirlo en la propia figura. Sirve para enseñar un método. No sirve para afirmar nada sobre el mundo.

## Antes de publicar

- [ ] ¿Otra persona puede rehacer todo con lo que le entrego?
- [ ] ¿Cada número del texto sale del código?
- [ ] ¿El informe se detiene si los datos llegan incompletos o atrasados?
- [ ] ¿La fecha de cierre está a la vista?
- [ ] ¿Se lee desde el fondo de la sala, si es una lámina?
- [ ] ¿Alguien podría deducir el dato de una empresa o persona restando?
- [ ] ¿Tengo permiso para publicar cada dato, y cité a todos?
- [ ] ¿Lo leyó alguien que no lo hizo?

La última es la más barata y la que más errores encuentra. Falta usar todo esto junto y sin guía. En el capítulo que viene, el informe es tuyo.

## Ejercicios

1. Aplica `estilo` a tres gráficos tuyos antiguos. Anota qué hubo que arreglar a mano en cada uno. ¿Algo se repite y debería estar en la función?
2. Agrega a `parrafo` el caso en que la inflación lleva tres meses seguidos subiendo. ¿Qué frase le corresponde?
3. Escribe una revisión más para `revisar`, la que habría atrapado un error que ya cometiste.
4. Con los datos de `empresas.csv`:
    a. Suma también transporte al grupo. ¿Cuánto cambia el error? ¿Qué se pierde?
    b. Sube el umbral de 20% a 35%. ¿Qué agrupaciones siguen cumpliendo?
5. Más difícil: supón que se publica el total por sector y también el total por región. ¿Cómo podría alguien combinar las dos tablas para descubrir una empresa?

## Para seguir leyendo

El artículo de Herndon, Ash y Pollin se lee bien sin saber macroeconomía y es la mejor defensa que hay de entregar el código. La guía de la oficina de estadística de Australia explica las reglas de confidencialidad con ejemplos cortos.

- Australian Bureau of Statistics. [Treating aggregate data](https://www.abs.gov.au/about/data-services/data-confidentiality-guide/treating-aggregate-data).
- BBC Visual and Data Journalism. [How the BBC Visual and Data Journalism team works with graphics in R](https://medium.com/bbc-visual-and-data-journalism/how-the-bbc-visual-and-data-journalism-team-works-with-graphics-in-r-ed0b35693535).
- Herndon, T., Ash, M. y Pollin, R. (2014). [Does high public debt consistently stifle economic growth? A critique of Reinhart and Rogoff](https://doi.org/10.1093/cje/bet075). *Cambridge Journal of Economics*, 38(2).
- Wickham, H. (2010). [A Layered Grammar of Graphics](https://doi.org/10.1198/jcgs.2009.07098). *Journal of Computational and Graphical Statistics*, 19(1).

**Datos.** Inflación: INE. Petróleo: EIA. Empresas: simuladas para este libro con [simular.py](https://github.com/sebabecerra/graficos-para-economistas/blob/main/datos/simular.py).

Código completo: [cap16.R](codigo/cap16.R) y [cap16.py](codigo/cap16.py). Datos: [ipc_chile.csv](datos/ipc_chile.csv), [precios_diarios.csv](datos/precios_diarios.csv) y [empresas.csv](datos/empresas.csv).
