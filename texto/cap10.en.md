# Inflation, target and fan chart {#inflation-fan}

In November 1995, the Bank of England published its inflation projection in a way that was already more honest than most: a line into the future and, around it, a blue band with the average error of its past projections. Even so, it did not work. Readers fixed on the line, which looked precise, and took the edges of the band for a maximum and a minimum. According to the Bank itself, inflation could normally be expected to end up inside it just over half the time.

In February 1996 the drawing changed. Instead of a band, the Bank published a smudge that opens to the right, darker in the centre and lighter at the edges, where each pair of shades adds 10% of probability. "No single projection of inflation at a future date", its economists explained later, "has much chance of matching the subsequent outcome". In time it came to be known as the **fan chart**, and many central banks adopted it.

In [chapter 1](#a-chart-is-an-argument) we left a limit pending: how to argue about a future nobody knows. The fan chart is the best answer found so far, and we are going to build one for Chile. It is also the first chapter in which we work as a team in an institution would. Here it is not enough for the chart to be understood. Many people who make decisions will look at it, and we must be able to explain every choice we make.

## Three questions and a fourth

An inflation chart for a monetary policy report answers three questions in order. What is inflation today? What is the target? When will we get there? In November 2026, the answers for Chile were 4.8%, 3% and mid-2028, according to the Central Bank. The fan adds the fourth question, the one most often forgotten: how wrong could that last answer be?

We need two sources. Observed inflation comes from the Consumer Price Index (CPI) that the statistics office, the INE, publishes every month. We gathered 66 months, from June 2021 to November 2026, copied from its bulletins and press releases. The projections come from the December 2026 Monetary Policy Report of the Central Bank of Chile, and the most important ones are in table {t:proy}.

| Headline inflation (%) | 2025 | 2026 | 2027 | 2028 |
|:--|--:|--:|--:|--:|
| December, September 2026 report | 3.5 | 4.3 | 2.8 | 3.0 |
| December, December 2026 report | 3.5 | 5.0 | 3.6 | 3.0 |
| Annual average, December 2026 report | 4.2 | 3.9 | 4.3 | 3.2 |

Table: (\#tab:c10proy) Inflation projections of the Central Bank of Chile. The 2025 value is observed.

Compare the first two rows. In three months, the projection for the end of 2026 went up by 0.7 points and the one for 2027 by 0.8. That is not carelessness on the Bank's part. New information arrived in those months, and a projection that never moves is one that is not using it. But a chart that shows only a line into the future promises more than those two rows allow.

## A collapse that never happened

We load the INE's series.

<<datos>>

Some cells in the column `index` are empty in the first months. The bulletins of that time did not give the level of the index in their text, and we leave the gap rather than make up a number.

The natural thing would be to draw the column called index.

<<primero>>

[[primero|The level of the CPI, just as it comes in the file.]]

According to figure {f:primero}, in January 2024 prices fell by 24% from one month to the next. They did not. In [chapter 6](#time-series) we warned about changes of base, and here is one. The INE went from an index with 2018 = 100 to another with 2023 = 100, and the series started again near 100. The code runs without errors and the result is false.

Even without that accident, the level of the index answers nothing. It means nothing to anyone that the CPI stands at 114.77. What we care about is how fast it rises.

## Comparing with the same month

Annual inflation compares each month with the same month of the previous year:

$$\pi_t = 100 \left( \frac{CPI_t}{CPI_{t-12}} - 1 \right)$$

In the formula, $\pi_t$ is inflation in month $t$ and $CPI_{t-12}$ the index twelve months earlier. It is the **twelve-month change** from chapter 6, with the same advantage, because March is compared with March and much of the season cancels out. It demands a condition that the formula does not mention: both indices must have the same base.

<<doce>>

The first result is for October 2026, and its 4.5% matches the one published by the INE. The second is for January 2024, and its −21.8% divides a new index by an old one. For that month the INE reported 3.8%, calculated with a spliced series. We will use the column `annual`, which has the official figure for each month.

::: {.aviso}
**Always check the base.** Before calculating a change, see whether the series changed its base, its basket or its method. An enormous jump that nobody mentioned in the press is almost always a data problem.
:::

## The yardstick

A 4.8% is neither high nor low in itself. In Chile it is high because there is a **target**. The Central Bank aims for inflation projected two years ahead to be at 3%, and adds in its monetary policy document that it should move between 2 and 4% most of the time.

Both go into the chart, in grey and behind the line. They are the reference and not the news. Once they are drawn, readers stop looking at a number and start looking at a distance.

From here on all the charts in the chapter share the same style: a bold title with the conclusion, a subtitle with the unit, a note with the source. In an institution that is not redone every time. It is kept in a function that the whole team uses.

<<tema>>

With it, the second version comes out in a few lines.

<<meta>>

[[meta|Inflation in Chile and the range around the target.]]

"CPI, 2021-2026" would have described the data. The title we chose says what to look at, inflation moving away from the target again in 2026, and figure {f:meta} lets readers check it. We see the peak of 14.1% in August 2022, the long way back, a few months below 3% at the beginning of 2026 and the new rise.

The line ends in November. Now comes the hard part.

## How wrong are we?

The width of a fan can be chosen by eye, and nobody would notice. It is better to measure it, with the same idea the Bank of England used. If we want to know how wrong a one-year projection is, let us see how wrong the previous ones were. We take what each December report projected for the following December and compare it with what happened.

<<errores>>

In 2024 the projection fell short by 1.6 points. In the other two years it was almost right. To sum up the three errors in one number we use the **root mean square error**, or RMSE: they are squared, averaged and the square root is taken. It comes to 0.94 percentage points, and it can be read as the typical size of a mistake at twelve months.

This is a good moment to doubt. Three errors are very few. They serve to learn the method and not to publish a serious measure. Besides, the sample leaves out the hardest episode. In December 2021 the report projected average inflation of 5.9% for 2022, and the average of the INE's figures was 11.6%. With that year included the fan would be much wider. Whoever chooses the sample chooses the width, and in an institutional chart that choice has to be declared.

It also matters what we compare with. The INE published 3.9% for December 2023, while the report of a year later shows 3.4% for that same month, because the Central Bank rebuilt the series with the new basket and its own splice. It is the problem of revisions from [chapter 5](#from-api-to-chart). With 3.4% the RMSE hardly changes, 0.93, but the difference should be written down somewhere.

## The line in the centre

The report gives year-end values and averages. To draw a monthly curve we have to fill in the missing months, and that means adding assumptions. We use the three published year-ends and two ideas taken from the text of the report: inflation stays at 5% at the beginning of 2027 and reaches 3% in August 2028. Between those points we draw straight lines.

<<central>>

What matters is what the code prints at the end. The report also publishes the annual averages, which we did not use to build the curve, and so they serve as an exam. The average of our path for 2027 is 4.3%, the same as in the report. For 2028 it gives 3.175%, which rounds to the published 3.2%. It is not the Central Bank's path, which it does not publish month by month, but it contradicts nothing of what the Bank published.

## Opening the fan

We have the centre and the typical size of the error. It remains to decide how that error is spread and how it grows with time.

For the first we assume a normal distribution, the familiar bell curve, in which small errors are more frequent than large ones and being wrong upwards is as likely as being wrong downwards. The interval that contains inflation with probability $p$, for a projection made $h$ months earlier, is

$$\hat{\pi}_h \pm z_p \, \sigma_h, \qquad \sigma_h = 0.94 \times \min\left(1, \sqrt{h/12}\right)$$

Here $\hat{\pi}_h$ is the line in the centre, $\sigma_h$ the typical size of the error at that horizon and $z_p$ a number that comes from the bell curve: 1.64 if we want a probability of 90%.

The square root says that uncertainty grows with the horizon, quickly at first and more slowly later, up to twelve months. The reason lies in the annual change itself. That of January 2027 includes ten months we already know, so there is little to guess. Only at twelve months is everything a projection. Keeping it constant from then on is a simplification, reasonable as long as monetary policy brings inflation back to the target.

<<abanico>>

For December 2027, the 90% interval runs from 2.1 to 5.1%. The central projection is 3.6%, and yet both 2.5 and 4.7% are perfectly possible outcomes. That is what the line on its own did not say.

## The chart that goes into the report

The layers are drawn from back to front, first the widest and lightest band and finally the line. We use a single colour from light to dark, because the three bands show the same variable with different probabilities. It is the second job of colour, that of magnitude, which we saw in [chapter 2](#how-the-eye-reads).

<<final>>

[[final|Observed inflation, central projection and intervals of 33, 66 and 90%.]]

We met figure {f:final} in the preface, and now we can read each of its decisions. The black line is what was observed, and it stops in November. The blue one is the projection. The dots with numbers are the three year-ends published by the Central Bank, and the rest is ours. The note at the bottom says so in as many words, and in an institutional chart that sentence matters as much as the line.

The title is careful with its verb. About the past we state, and about the future we project. A title saying "inflation will return to 3% in 2028" would wipe out at a stroke all the work of the bands.

How does the message change if the typical error is larger? Move it and watch the probability of inflation still being above 4% in December 2027.

<div class="abanico-vivo"></div>

The line in the centre never moves, and even so the conclusion for the person who decides may be a different one. With the error we measured, the probability of still being above 4% is one in three. An analyst who looked only at the line would have said it was not going to happen.

## Before you hand it in

- [ ] Does the title state the conclusion, and can it be understood without reading the report?
- [ ] Is the unit written down: twelve-month change, not monthly or cumulative?
- [ ] Does the series avoid mixing bases or baskets without warning?
- [ ] Does the target appear, with its value?
- [ ] Can observed data be told from the projection at a glance?
- [ ] Does the note say what probability each band covers and how it was calculated?
- [ ] Is it clear which figures are official and which are our own?
- [ ] Are the source and the date of the last figure there?
- [ ] Can it be read in black and white?

The second part ends here. With what you already know you can do well almost everything that appears in an economic report. What remains are the others, the charts you see, admire and think you could never make: the oil that crosses a strait drawn as a river, a century and a half of the stock market in one figure, six hundred funds joined by lines. The third part is five challenges with charts of that kind. The first returns to a familiar place, the Strait of Hormuz.

## Exercises

1. The fan in the chapter is symmetric. Suppose now that risks are tilted upwards.
    a. Use a deviation 1.5 times larger upwards than downwards and draw it again.
    b. Would you change the title? And the note?
2. Add a fourth value to the table of errors to represent 2022. With annual averages, the error was 5.7 points.
    a. Calculate the RMSE again and redo the fan.
    b. What would you say to someone who asks you to leave that year out because "it was exceptional"?
3. Splice the series. The index for December 2023 is 134.10 on the 2018 base. That for January 2024 is 101.72 on the 2023 base, and the INE reported a monthly change of 0.7%.
    a. Build a continuous index backwards and calculate the twelve-month change for 2024.
    b. Compare it with `annual`. Why does it not match exactly?
4. Find the report of another central bank that publishes a fan chart. What probability does each band cover? Did you have to look hard?

## Further reading

The article by Britton, Fisher and Whitley (1998) explains the Bank of England's fan chart from the inside, including the reasons why it is not symmetric. The Central Bank of Chile's document on its inflation-targeting framework is short and makes clear why the target is defined two years ahead.

- Britton, E., Fisher, P. and Whitley, J. (1998). [The Inflation Report projections: understanding the fan chart](https://www.bankofengland.co.uk/quarterly-bulletin/1998/q1/the-inflation-report-projections-understanding-the-fan-chart). *Bank of England Quarterly Bulletin*.
- Central Bank of Chile (2020). [La política monetaria del Banco Central de Chile en el marco de metas de inflación](https://coleccion.bcentral.cl/documents/33528/133301/PoliticaMonetariaBcchMarcoMetasInflacion2020.pdf), in Spanish.

**Data.** INE, [Consumer Price Index](https://www.ine.gob.cl/estadisticas/economia/indices-de-precio-e-inflacion/indice-de-precios-al-consumidor), bulletins and press releases, 2021 to 2026 (in Spanish). Central Bank of Chile, [December 2026 Monetary Policy Report](https://www.bcentral.cl/en/resumen-ipom/-/detalle/resumen-ipom-diciembre-2026), table 1, and December reports for [2021](https://www.bcentral.cl/documents/33528/3314166/IPoM_Diciembre_2021.pdf), [2022](https://www.bcentral.cl/documents/33528/3909352/IPoM_Diciembre_2022.pdf), [2023](https://www.bcentral.cl/documents/33528/5031701/IPoM-Diciembre-2023.pdf/20601795-65e0-6869-f27f-727788c8d5c0) and [2024](https://www.bcentral.cl/contenido/-/detalle/informe-de-politica-monetaria-diciembre-2024). The intervals and the monthly path are the book's own calculations.

Full code: [ch10.R](code/ch10.R) and [ch10.py](code/ch10.py). Data: [cpi_chile.csv](data/cpi_chile.csv).
