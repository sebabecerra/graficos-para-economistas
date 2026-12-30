# Preparar el taller {#setting-up-the-workshop}

En 2010, los economistas Carmen Reinhart y Kenneth Rogoff publicaron un artículo sobre deuda pública y crecimiento. Encontraron que los países con una deuda superior a 90% del PIB crecían, en promedio, −0,1% al año. Eran años de crisis, los gobiernos discutían cuánto recortar, y la cifra se citó una y otra vez.

Tres años más tarde, Thomas Herndon, estudiante de posgrado en la Universidad de Massachusetts en Amherst, intentó obtener el mismo número como ejercicio para un curso y no pudo. Pidió la planilla a los autores, ellos se la enviaron, y al abrirla apareció una fórmula que promediaba menos filas de las que debía. Cinco países habían quedado afuera: Australia, Austria, Bélgica, Canadá y Dinamarca. Junto con sus profesores Michael Ash y Robert Pollin, Herndon corrigió ese error y objetó además qué datos se habían excluido y cómo se ponderaba cada país. Con su cálculo el promedio era 2,2% y no −0,1%. Reinhart y Rogoff reconocieron el error de la planilla y defendieron el resto de sus decisiones.

De esa historia suele recordarse la fórmula equivocada. A nosotros nos interesa otra parte. El error estuvo años a la vista de todos y nadie lo vio, porque estaba dentro de un archivo que nadie más había abierto. Y se pudo corregir porque los autores lo compartieron. Si la planilla se hubiera perdido, todavía estaríamos discutiendo.

Un gráfico que nadie puede rehacer es una foto. Uno que se rehace con una instrucción es una herramienta: otro puede revisarlo, y el mes que viene, cuando llegue el dato nuevo, sigue sirviendo. En este capítulo armamos el taller que hace posible lo segundo. No hay que saber mucho de computación. Hay que tomar unas pocas costumbres y mantenerlas.

## Un archivo que solo funciona hoy

Casi todos empezamos con un archivo parecido a este. Está en el escritorio y se llama `grafico_final_v3_ahora_si`.

```r
setwd("C:/Users/ana/Escritorio/cosas")
datos <- read.csv("tpm nuevo (2).csv")
# en Excel cambié las comas por puntos y borré dos filas
plot(datos$fecha, datos$tasa, type = "l")
```

El código corre y el gráfico sale. Pero corre en ese computador, y solo mientras quien lo escribió recuerde cada paso. La primera línea apunta a una carpeta que no existe en ninguna otra parte. La segunda lee un archivo cuyo nombre no dice de dónde vino ni cuándo. La tercera confiesa un cambio hecho a mano, que es imposible de repetir porque no sabemos cuáles eran las dos filas. Y en ningún lugar dice qué hay que tener instalado.

Vamos a rehacer ese trabajo con los mismos datos y resolver cada problema a medida que aparece. Al final tendrás un proyecto completo, que también puedes [descargar aquí](codigo/taller-tpm.zip) para mirarlo mientras lees. Trae todo menos los datos, y ponerlos será tu primer trabajo.

## Los datos como llegaron

La **tasa de política monetaria** (TPM) es la tasa de interés que fija el Banco Central de Chile para mantener la inflación cerca de su meta. Tomamos sus cambios desde que empezó a bajar, en 2023. Son 14 filas y las copiamos tal como las muestra el Banco Central, con los meses en español y la coma decimal. La última viene del comunicado del 15 de diciembre de 2026, y como en las anteriores usamos el día hábil siguiente a la reunión, que es cuando empieza a regir.

<<datos>>

Ahora te toca a ti. Las condiciones de uso del Banco Central piden autorización para distribuir su material, así que el proyecto trae la carpeta `datos/crudos/` vacía. Abre un editor de texto, escribe `fecha;tpm` en la primera línea y después las 14 filas de la tabla, con un punto y coma entre la fecha y la tasa. La segunda línea queda así: `31 Jul 2023;10,25`. Guárdalo en esa carpeta como `tpm_banco_central.csv`. Son cinco minutos, y desde aquí en adelante no volverás a escribir un dato a mano en este capítulo.

Una persona lee esa tabla sin problemas. Para R o Python son letras, no fechas ni números, y con letras no se puede dibujar. Lo que sigue es una decisión pequeña de la que depende todo: ¿arreglamos el archivo o arreglamos los datos *después* de leerlos?

Si abrimos el archivo y cambiamos las comas a mano, el original desaparece y el cambio no queda registrado. Por eso la regla del taller es que **los datos crudos no se tocan**. Se guardan como llegaron y todo arreglo se escribe en código.

<<limpiar>>

Las últimas líneas hacen algo que en una planilla rara vez hacemos, que es dudar. Después de limpiar, el código comprueba que no falte nada, que las fechas estén en orden y que las tasas tengan valores razonables y se muevan de a cuartos de punto. Si algo no cuadra, se detiene. Con 14 filas parece exagerado. El día que alguien escriba 525 en vez de 5,25, vas a agradecer que el programa se detenga antes de que el gráfico llegue a una reunión. Una comprobación así, sobre cuántos países entraban en el promedio, habría avisado del error de la planilla de 2010.

## El gráfico, y un error que no es de código

Con los datos limpios podemos dibujar. Es una serie de tiempo, así que pedimos una línea, como aprendimos en el [capítulo 3](#choosing-the-form).

<<primero>>

[[primero|La tasa de política monetaria, con los puntos unidos por una línea.]]

La figura {f:primero} une cada decisión con la siguiente en diagonal, y por eso sugiere que la tasa subió de a poco durante 2026. No ocurrió. Estuvo un año entero en 4,5% y cambió en un día. La línea supone que entre dos datos hay valores intermedios, y eso es cierto para la inflación o el empleo, no para una tasa que se decide en una reunión.

La forma correcta es una escalera. Cada peldaño empieza el día en que rige la nueva tasa y dura hasta la decisión siguiente.

<<final>>

[[final|La misma tasa, dibujada como lo que es: decisiones que rigen hasta la siguiente.]]

En la figura {f:final} se ve lo que la diagonal escondía. Entre 2023 y 2024 hubo muchos peldaños cortos, uno tras otro. Después los cambios se espaciaron, y el último tramo largo termina con un alza. Ningún paquete avisa de este error, porque el código de la primera versión también estaba bien escrito.

## Una carpeta con lugares fijos

Ahora ordenemos lo que tenemos: unos datos crudos, unos datos limpios, dos pasos de código y una imagen. Cada cosa va a tener su lugar.

```
taller-tpm/
├── LEEME.md            qué es y cómo se ejecuta
├── correr.R            el único comando
├── correr.py           lo mismo, en Python
├── requirements.txt    paquetes de Python
├── .env.ejemplo        qué clave hace falta, sin la clave
├── .gitignore          lo que Git no debe guardar
├── codigo/
│   ├── 0_bajar         opcional, usa la API
│   ├── 1_limpiar       de crudos a limpios
│   └── 2_graficar      de limpios a gráficos
├── datos/
│   ├── crudos/         como llegaron, no se tocan
│   └── limpios/        los escribe el código
└── graficos/           el resultado
```

Los pasos van numerados porque nadie debería adivinar el orden. Las rutas dentro del código son siempre relativas a la carpeta, `datos/crudos/...` y nunca `C:/Users/...`, y así el proyecto funciona donde lo copies.

Hay una prueba rápida para saber si la carpeta está sana. Borra `limpios` y `graficos` y ejecuta todo de nuevo. Si reaparecen iguales, el proyecto se sostiene solo. Si algo no vuelve, había un paso hecho a mano y acabas de encontrarlo.

## Los programas que usamos

Tu computador necesita R, que se baja desde [CRAN](https://cran.r-project.org), o Python, desde [python.org](https://www.python.org/downloads/). No hacen falta los dos. Elige uno y usa las pestañas del libro para mirar el otro cuando tengas curiosidad. Para escribir, escoge un editor y quédate con él: [RStudio](https://posit.co/download/rstudio-desktop/) es cómodo para R, y [VS Code](https://code.visualstudio.com) o [Positron](https://positron.posit.co) sirven para ambos lenguajes.

Encima de eso van los **paquetes**, que son piezas de código hechas por otros, como ggplot2 o pandas. Los paquetes cambian. Un gráfico que hoy sale perfecto puede fallar dentro de dos años porque una función cambió de nombre. La solución es anotar qué versión usaste, para que otra persona, o tú en el futuro, instale lo mismo. A ese conjunto de versiones se le llama **ambiente**.

:::: {.tabs}

::: {.tab data-lang="R"}

```r
install.packages("renv")
renv::init()       # una vez: crea un ambiente para este proyecto
renv::snapshot()   # anota las versiones en renv.lock
renv::restore()    # en el otro computador: instala las mismas
```

:::

::: {.tab data-lang="Python"}

```bash
python -m venv .venv                  # una vez: crea el ambiente
source .venv/bin/activate             # en Windows: .venv\Scripts\activate
pip install -r requirements.txt       # instala lo que pide el proyecto
pip freeze > requirements-fijo.txt    # anota las versiones exactas
```

:::

::::

El proyecto de ejemplo trae la lista de paquetes de Python. En R solo necesita ggplot2, así que dejamos `renv` para los ejercicios.

## La historia del proyecto

El nombre `grafico_final_v3_ahora_si` es un intento de guardar la historia. Existe porque alguien temía perder la versión anterior. **Git** hace eso mismo de forma ordenada: guarda cada versión con una fecha, un autor y una explicación, y permite volver a cualquiera.

Si trabajas solo, te bastan cuatro instrucciones.

```bash
git init                                   # una vez por proyecto
git add .                                  # elige qué guardar
git commit -m "Agrega la TPM de diciembre" # guarda, y di por qué
git log --oneline                          # mira la historia
```

La parte valiosa es el mensaje. "Corrige la fecha de octubre, regía desde el 18" le ahorra una tarde a quien lo lea dentro de un año, que probablemente serás tú. "Cambios" no le sirve a nadie.

En equipo se agrega una costumbre: nadie modifica directamente la versión buena. Cada persona trabaja en una copia, que se llama **rama**, y otra la revisa antes de unirla. Es lo que faltó en la historia con que abrimos el capítulo, un segundo par de ojos sobre el cálculo y no solo sobre el resultado.

```bash
git switch -c nuevo-dato-diciembre   # tu copia de trabajo
git push -u origin nuevo-dato-diciembre
```

No todo debe quedar en Git. Los datos muy grandes, los resultados que se rehacen y las claves se anotan en el archivo `.gitignore`, que le dice qué pasar por alto.

## Las claves van en otra parte

Copiar 14 filas a mano está bien una vez. Para una serie diaria conviene que el programa le pida los datos directamente al Banco Central, a través de una dirección web para programas que se llama API y que veremos en el [próximo capítulo](#from-api-to-chart). El servicio pide una clave personal, y ahí aparece un riesgo nuevo. Esa clave es como la de tu correo. Si la escribes en el código, la recibe todo el que reciba el código.

La salida es guardarla en el computador y no en el proyecto. El programa la busca en una **variable de entorno**, que es un dato que el sistema recuerda y que cualquier programa puede consultar por su nombre.

<<clave>>

Aquí la variable se llama `BDE_TOKEN`. En R la defines en un archivo `.Renviron`. En Python, antes de ejecutar, con `export BDE_TOKEN=...` en Mac o Linux y `$env:BDE_TOKEN="..."` en PowerShell. El archivo `.env.ejemplo` del proyecto le cuenta a los demás qué falta sin revelar nada.

La clave se obtiene con una cuenta en la Base de Datos Estadísticos del Banco Central: hay que habilitar la API y copiar el "Apikey Token" desde Mi Cuenta. Dura un año. Este paso es opcional en el proyecto. Probamos la función con una respuesta simulada que sigue el formato de la documentación, no con una clave real, así que revisa con cuidado el primer resultado que bajes.

::: {.aviso}
**Si subiste una clave a Git, borrarla no basta.** Sigue en la historia, a la vista de quien sepa buscar. Renuévala de inmediato en el sitio que te la dio y después limpia el repositorio. Fíjate también en los mensajes de error y en las capturas de pantalla: en esta API la clave viaja dentro de la dirección web.
:::

## Una sola instrucción

Todas las piezas se juntan en un archivo que ejecuta los pasos en orden, desde los datos crudos hasta la imagen.

:::: {.tabs}

::: {.tab data-lang="R"}

```bash
Rscript correr.R
```

```{.salida}
Listo: graficos/tpm-r.png
```

:::

::: {.tab data-lang="Python"}

```bash
python correr.py
```

```{.salida}
Listo: graficos/tpm-py.png
```

:::

::::

Falta la prueba de verdad. "En mi computador funciona" no demuestra nada, porque tu computador recuerda cosas que tú olvidaste. Descomprime el proyecto en una carpeta nueva, mejor si es en otra máquina, sigue tu propio `LEEME.md` al pie de la letra y mira dónde se cae.

Lo hicimos con este y se cayó. La primera versión en R se detuvo en la palabra "aquí". El computador de prueba no estaba configurado para leer tildes y nosotros le habíamos pedido a R que tradujera el archivo. Bastó con quitar esa instrucción. En un computador bien configurado el problema no se nota, y precisamente por eso no lo habríamos descubierto sin salir del nuestro.

## Antes de entregar

- [ ] ¿El proyecto entero se ejecuta con una instrucción?
- [ ] ¿Todas las rutas son relativas a la carpeta?
- [ ] ¿Los datos crudos están intactos, y se sabe de dónde y cuándo llegaron?
- [ ] ¿Puedo borrar los datos limpios y los gráficos, y recuperarlos?
- [ ] ¿El código se detiene si los datos vienen mal?
- [ ] ¿Hay una lista de paquetes con sus versiones?
- [ ] ¿Ninguna clave aparece en el código ni en la historia de Git?
- [ ] ¿Lo probé en una carpeta nueva siguiendo solo el LEEME?

Con esto terminan los cimientos. Sabemos qué queremos decir, qué formas se leen bien, cuál corresponde a cada pregunta y cómo dejar el trabajo en condiciones de que otro lo repita. Todo eso, con datos que alguien ya nos había entregado. En la segunda parte salimos a buscarlos, y la primera sorpresa es que un dato oficial puede cambiar después de publicado.

## Ejercicios

1. Pásale el proyecto de ejemplo ya completo, o uno tuyo, a otra persona.
    a. Anota cada pregunta que te haga. Cada una es un arreglo pendiente.
    b. Corrige el `LEEME.md` hasta que una tercera persona no necesite preguntar.
2. Rompe el proyecto a propósito.
    a. En los datos crudos, cambia un 5,25 por 525 y ejecuta. ¿Qué pasa?
    b. Repite una fecha. ¿El mensaje de error te dice qué revisar? Mejóralo.
    c. Escribe una comprobación que hubiera detectado las cinco filas que faltaban en la planilla de 2010.
3. Toma un gráfico que hiciste hace meses y ponlo en esta estructura.
    a. ¿Cuánto tardaste en saber de dónde salieron los datos?
    b. ¿Encontraste algún paso hecho a mano?
4. En R, ejecuta `renv::init()` dentro del proyecto de ejemplo. ¿Qué archivos aparecieron y cuáles deberían guardarse en Git?

## Para seguir leyendo

El artículo de Herndon, Ash y Pollin (2014) es una lección completa sobre cómo se revisa un resultado ajeno, y muestra que la fórmula de la planilla era solo una parte del desacuerdo. La introducción a renv explica con calma lo que aquí resumimos en cuatro líneas.

- Herndon, T., Ash, M. y Pollin, R. (2014). [Does high public debt consistently stifle economic growth? A critique of Reinhart and Rogoff](https://doi.org/10.1093/cje/bet075). *Cambridge Journal of Economics*, 38(2), 257-279. Versión inicial de 2013 en el [Political Economy Research Institute](https://peri.umass.edu/publication/does-high-public-debt-consistently-stifle-economic-growth-a-critique-of-reinhart-and-rogoff/).
- Posit. [Introducción a renv](https://rstudio.github.io/renv/articles/renv.html).
- Reinhart, C. M. y Rogoff, K. S. (2010). [Growth in a Time of Debt](https://doi.org/10.1257/aer.100.2.573). *American Economic Review*, 100(2), 573-578.

**Datos.** Banco Central de Chile: [tasa de política monetaria, cuadro con fechas de vigencia](https://si3.bcentral.cl/estadisticas/Principal1/enlaces/Informes/BOLETIN/listado/BB032_2_g_Coment.pdf), [comunicado de la reunión de diciembre de 2026](https://www.bcentral.cl/web/banco-central/content/-/detalle/prensa/comunicados-rpm/comunicado-rpm-diciembre-2026), [documentación de la API](https://si3.bcentral.cl/estadisticas/Principal1/Web_Services/documentacion.html) y [acceso](https://si3.bcentral.cl/estadisticas/Principal1/Web_Services/acceso_api.html).

Proyecto de ejemplo: [taller-tpm.zip](codigo/taller-tpm.zip). Código del capítulo: [cap04.R](codigo/cap04.R) y [cap04.py](codigo/cap04.py).
