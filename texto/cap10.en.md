# Inflation, target and fan chart {#inflation-fan}

In November 1995, the Bank of England published its inflation projection in a way that was already more honest than most: a line into the future and, around it, a blue band with the average error of its past projections. Even so, it did not work. Readers fixed on the line, which looked precise, and took the edges of the band for a maximum and a minimum. According to the Bank itself, inflation could normally be expected to end up inside it just over half the time.

In February 1996 the drawing changed. Instead of a band, the Bank published a smudge that opens to the right, darker in the centre and lighter at the edges, where each pair of shades adds 10% of probability. "No single projection of inflation at a future date", its economists explained later, "has much chance of matching the subsequent outcome". In time it came to be known as the **fan chart**, and many central banks adopted it.

In [chapter 1](#a-chart-is-an-argument) we left a limit pending: how to argue about a future nobody knows. The fan chart is the best answer found so far, and we are going to build one. It is also the first chapter in which we work as a team in an institution would. Here it is not enough for the chart to be understood. Many people who make decisions will look at it, and we must be able to explain every choice we make.

::: {.aviso}
**These data are simulated.** The country, its inflation and its central bank's projections are invented, with values similar to those of a real case. No figure is an observation or a projection for Chile or any other country. The method is the same one you would use with real data.
:::

## Three questions and a fourth

An inflation chart for a monetary policy report answers three questions in order. What is inflation today? What is the target? When will we get there? In November 2026, the answers for our country were 4.5%, 3% and mid-2028, according to its central bank. The fan adds the fourth question, the one most often forgotten: how wrong could that last answer be?

We need two sources. Observed inflation comes from a Consumer Price Index (CPI), like the one a country's statistics office publishes every month. We have 66 months, from June 2021 to November 2026. The projections come from the monetary policy report that the central bank publishes every quarter, and the most important ones are in table {t:proy}.

| Headline inflation (%) | 2025 | 2026 | 2027 | 2028 |
|:--|--:|--:|--:|--:|
| December, September 2026 report | 2.8 | 4.0 | 2.8 | 3.0 |
| December, December 2026 report | 2.8 | 4.7 | 3.5 | 3.0 |
| Annual average, December 2026 report | 4.1 | 3.4 | 4.1 | 3.1 |

Table: (\#tab:c10proy) Inflation projections of a central bank, simulated data. The 2025 value is observed.

Compare the first two rows. In three months, the projection for the end of 2026 went up by 0.7 points, and so did the one for 2027. That is not carelessness on the bank's part. New information arrived in those months, and a projection that never moves is one that is not using it. But a chart that shows only a line into the future promises more than those two rows allow.

## A collapse that never happened

We load the price series.

<<datos>>

Some cells in the column `index` are empty in the first months. It often happens with series put together from old publications, and we leave the gap rather than fill it in by eye.

The natural thing would be to draw the column called index.

<<primero>>

[[primero|The level of the CPI, just as it comes in the file.]]

According to figure {f:primero}, in January 2024 prices fell by 23% from one month to the next. They did not. In [chapter 6](#time-series) we warned about changes of base, and here is one. The statistics office went from an index with 2018 = 100 to another with 2023 = 100, and the series started again near 100. The code runs without errors and the result is false.

Even without that accident, the level of the index answers nothing. It means nothing to anyone that the CPI stands at 114.97. What we care about is how fast it rises.

## Comparing with the same month

Annual inflation compares each month with the same month of the previous year:

$$\pi_t = 100 \left( \frac{CPI_t}{CPI_{t-12}} - 1 \right)$$

In the formula, $\pi_t$ is inflation in month $t$ and $CPI_{t-12}$ the index twelve months earlier. It is the **twelve-month change** from chapter 6, with the same advantage, because March is compared with March and much of the season cancels out. It demands a condition that the formula does not mention: both indices must have the same base.

<<doce>>

The first result is for October 2026, and its 4.2% matches the official figure for that month. The second is for January 2024, and its −20.3% divides a new index by an old one. For that month the official figure is 4.8%, calculated with a spliced series. We will use the column `annual`, which has the official value for each month.

::: {.aviso}
**Always check the base.** Before calculating a change, see whether the series changed its base, its basket or its method. An enormous jump that nobody mentioned in the press is almost always a data problem.
:::

## The yardstick

A 4.5% is neither high nor low in itself. Here it is high because there is a **target**. The central bank aims for inflation projected two years ahead to be at 3%, and expects it to move between 2 and 4% most of the time. It is a common arrangement, and Chile has one with those same numbers.

Both go into the chart, in grey and behind the line. They are the reference and not the news. Once they are drawn, readers stop looking at a number and start looking at a distance.

From here on all the charts in the chapter share the same style: a bold title with the conclusion, a subtitle with the unit, a note with the source. In an institution that is not redone every time. It is kept in a function that the whole team uses.

<<tema>>

With it, the second version comes out in a few lines.

<<meta>>

[[meta|Inflation in an invented country and the range around the target.]]

"CPI, 2021-2026" would have described the data. The title we chose says what to look at, inflation moving away from the target again in 2026, and figure {f:meta} lets readers check it. We see the peak of 11.5% in September 2022, the long way back, six months below 3% between December 2025 and May 2026 and the new rise.

The line ends in November. Now comes the hard part.

## How wrong are we?

The width of a fan can be chosen by eye, and nobody would notice. It is better to measure it, with the same idea the Bank of England used. If we want to know how wrong a one-year projection is, let us see how wrong the previous ones were. We take what each December report projected for the following December and compare it with what happened.

<<errores>>

In 2024 the projection fell short by 1.3 points. In the other two years the error was less than one point. To sum up the three errors in one number we use the **root mean square error**, or RMSE: they are squared, averaged and the square root is taken. It comes to 0.88 percentage points, and it can be read as the typical size of a mistake at twelve months.

This is a good moment to doubt. Three errors are very few. They serve to learn the method and not to publish a serious measure. Besides, the sample leaves out the hardest episode. In December 2021 our central bank's report projected average inflation of 6.2% for 2022, and the average turned out to be 10.7%. With that year included the fan would be much wider. Whoever chooses the sample chooses the width, and in an institutional chart that choice has to be declared.

It also matters what we compare with. With real data, inflation in a given month can appear with one value in the original bulletin and another in a report of a year later, because in between the basket changed and the series was calculated again. It is the problem of revisions from [chapter 5](#from-api-to-chart). We have to choose one of the two figures and write down which it was.

## The line in the centre

The report gives year-end values and averages. To draw a monthly curve we have to fill in the missing months, and that means adding assumptions. We use the three published year-ends and two ideas that the text of the report would give: inflation stays at 4.7% at the beginning of 2027 and reaches 3% in August 2028. Between those points we draw straight lines.

<<central>>

What matters is what the code prints at the end. The report also publishes the annual averages, which we did not use to build the curve, and so they serve as an exam. The average of our path for 2027 is 4.1%, the same as in the table. For 2028 the code shows 3.15%, which is 3.146% before rounding and the published 3.1% with one decimal. It is not the central bank's path, which is rarely published month by month, but it contradicts nothing of what the bank published.

## Opening the fan

We have the centre and the typical size of the error. It remains to decide how that error is spread and how it grows with time.

For the first we assume a normal distribution, the familiar bell curve, in which small errors are more frequent than large ones and being wrong upwards is as likely as being wrong downwards. The interval that contains inflation with probability $p$, for a projection made $h$ months earlier, is

$$\hat{\pi}_h \pm z_p \, \sigma_h, \qquad \sigma_h = 0.88 \times \min\left(1, \sqrt{h/12}\right)$$

Here $\hat{\pi}_h$ is the line in the centre, $\sigma_h$ the typical size of the error at that horizon and $z_p$ a number that comes from the bell curve: 1.64 if we want a probability of 90%.

The square root says that uncertainty grows with the horizon, quickly at first and more slowly later, up to twelve months. The reason lies in the annual change itself. That of January 2027 includes ten months we already know, so there is little to guess. Only at twelve months is everything a projection. Keeping it constant from then on is a simplification, reasonable as long as monetary policy brings inflation back to the target.

<<abanico>>

For December 2027, the 90% interval runs from 2.05 to 4.95%. The central projection is 3.5%, and yet both 2.5 and 4.5% are perfectly possible outcomes. That is what the line on its own did not say.

## The chart that goes into the report

The layers are drawn from back to front, first the widest and lightest band and finally the line. We use a single colour from light to dark, because the three bands show the same variable with different probabilities. It is the second job of colour, that of magnitude, which we saw in [chapter 2](#how-the-eye-reads).

<<final>>

[[final|Observed inflation, central projection and intervals of 33, 66 and 90%.]]

We met figure {f:final} in the preface, and now we can read each of its decisions. The black line is what was observed, and it stops in November. The blue one is the projection. The dots with numbers are the three year-ends in the central bank's report, and the rest is ours. The note at the bottom says so in as many words, and in an institutional chart that sentence matters as much as the line.

The title is careful with its verb. About the past we state, and about the future we project. A title saying "inflation will return to 3% in 2028" would wipe out at a stroke all the work of the bands.

How does the message change if the typical error is larger? Move it and watch the probability of inflation still being above 4% in December 2027.

<div class="abanico-vivo"></div>

The line in the centre never moves, and even so the conclusion for the person who decides may be a different one. With the error we measured, the probability of still being above 4% is almost three in ten. An analyst who looked only at the line would have said it was not going to happen.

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

The second part ends here. With what you already know you can do well almost everything that appears in an economic report. What remains are the others, the charts you see, admire and think you could never make: the oil that crosses a strait drawn as a river, a century and a half of the stock market in one figure, six hundred funds joined by lines. The third part is seven challenges with charts of that kind. The first returns to a familiar place, the Strait of Hormuz.

## Exercises

1. The fan in the chapter is symmetric. Suppose now that risks are tilted upwards.
    a. Use a deviation 1.5 times larger upwards than downwards and draw it again.
    b. Would you change the title? And the note?
2. Add a fourth value to the table of errors to represent 2022. With annual averages, the error was 4.5 points.
    a. Calculate the RMSE again and redo the fan.
    b. What would you say to someone who asks you to leave that year out because "it was exceptional"?
3. Splice the series. The index for December 2023 is 133.70 on the 2018 base. That for January 2024 is 102.31 on the 2023 base, and the official monthly change was 0.6%.
    a. Build a continuous index backwards and calculate the twelve-month change for 2024.
    b. Compare it with `annual`. Why does it not match exactly?
4. Find the report of another central bank that publishes a fan chart. What probability does each band cover? Did you have to look hard?

## Further reading

The article by Britton, Fisher and Whitley (1998) explains the Bank of England's fan chart from the inside, including the reasons why it is not symmetric. The Central Bank of Chile's document on its inflation-targeting framework is short and makes clear why the target is defined two years ahead.

- Britton, E., Fisher, P. and Whitley, J. (1998). [The Inflation Report projections: understanding the fan chart](https://www.bankofengland.co.uk/quarterly-bulletin/1998/q1/the-inflation-report-projections-understanding-the-fan-chart). *Bank of England Quarterly Bulletin*.
- Central Bank of Chile (2020). [La política monetaria del Banco Central de Chile en el marco de metas de inflación](https://coleccion.bcentral.cl/documents/33528/133301/PoliticaMonetariaBcchMarcoMetasInflacion2020.pdf), in Spanish.

**Data.** The price index, the projections and the errors are simulated for this book. The monthly series is generated with [simular.py](https://github.com/sebabecerra/graficos-para-economistas/blob/main/datos/simular.py). They do not describe Chile or any other country.

Full code: [ch10.R](code/ch10.R) and [ch10.py](code/ch10.py). Data: [cpi_simulated.csv](data/cpi_simulated.csv).
