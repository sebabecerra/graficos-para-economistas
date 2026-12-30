# Time series {#time-series}

Two journalists receive the same figure. It is supermarket sales in Chile for October 2026, just published by the statistics office, the INE. The first one writes: "Supermarket sales grew by 0.1%". The second: "Supermarket sales fell by 2.2%". Their editors phone each other in alarm, and find out that neither made a mistake.

The first compared October 2026 with October 2025. The second compared it with September, after setting aside the effect of the season. The scene is invented, but the numbers are real, and the misunderstanding happens every month with employment, production or economic activity. The word "rose" is incomplete until someone says since when.

In [chapter 5](#from-api-to-chart) we learned to fetch a series and save it. Now we are going to read one. The supermarket series will serve us for the whole chapter, because it has the problem in its clearest form, which is December.

## An index and its three versions

Every month the INE publishes the Supermarket Sales Index. It is an index at **constant prices**, that is, without the effect of inflation: if it rises, it is because more was sold and not because everything costs more. The series starts in 1991 and comes in three versions, which we will use in turns.

<<datos>>

The column `original` is what happened. The seasonally adjusted series and the trend are calculations that the INE makes on top of it, and in a moment we will see what for. Let us start with the original, since 2021.

<<primero>>

[[primero|Supermarket sales, original series.]]

There are five peaks in figure {f:primero} and little else. The eye goes to December, which is the only thing we already knew before looking. Is the sector growing? Did it slow down this year? With this chart we cannot answer. What interests us is there, covered by something that repeats itself.

## Taking away what repeats

A pattern that returns every year in the same months is called **seasonality**. To see it on its own we divide each month by the trend and lay the years one on top of another, from January to December.

<<estacional>>

[[estacional|The pattern that repeats every year. Trend = 100.]]

Twelve years drawn in figure {f:estacional} form almost a single line. December sells on average 22% more than the trend, and March, when Chilean children go back to school, 6% more. The rest of the year moves little.

One March breaks away, and it is that of 2020, when people filled their cupboards at the start of the pandemic. It is worth pausing on it, because it shows the difference between a season and an episode. A season repeats itself and can be anticipated. An episode happens once and is exactly what we want to detect.

**Seasonal adjustment** means removing the repeated pattern and leaving everything else. The INE does it with a standard method called X-13 ARIMA-SEATS, which also takes out calendar effects. If the official version exists, use it. A homemade moving average looks similar, but nobody will be able to compare your figure with the published one.

## Three ways to say that something rose

With the two versions of the series we can explain the disagreement at the beginning. Table {t:medidas} sorts out the most common comparisons.

| Measure | Question it answers | Weakness |
|:--|:--|:--|
| Monthly change | What happened this month? | Mixes the news with the season |
| Twelve-month change | Are we better off than a year ago? | Slow to show a turn |
| Seasonally adjusted monthly change | What happened this month, season aside? | Noisy, and it gets revised |

Table: (\#tab:c06medidas) Three ways to say that something rose.

<<variaciones>>

The last row contains both headlines, and a third one that nobody wrote: the unadjusted monthly change was +3.7%. One and the same October grew by 3.7, grew by 0.1 and fell by 2.2%.

The row above is even more instructive. In September the original series fell by 3.4% on the month, and season aside it *rose* by 1.6%. How can it fall and rise at once? August 2026 had five Saturdays and five Sundays, and September four and four, as well as the national holidays, when shops are closed. Less was sold, but not as much less as those days led us to expect. The adjustment tells us that second part.

The **twelve-month change** avoids the problem by another route, comparing October with October. It is intuitive and needs no explanation, and that is why it dominates the press. Its cost is slowness. It carries everything that happened during the year, so if activity slows down in July, the annual figure can stay positive for months.

::: {.aviso}
**The base of comparison moves too.** A high annual change can come from a good month or from a very bad one a year ago. Before celebrating, look at the level twelve months back.
:::

A fourth measure appears in some countries: **annualising**, or calculating how much the series would grow in a year if every month were like this one. With a quarter it is open to discussion. With a single month it is best avoided, because it multiplies the noise by twelve.

## A one-month crisis

The calendar produces frights. In March 2024 sales grew by 5.5% over twelve months, and in April they fell by 8.1%. Seen like that, something serious happened in April.

What happened was Easter. In 2023 it fell in April, and in 2024 Holy Week began in March, so shopping moved forward. March 2024 was compared with a March without Easter and came out ahead, and with April the opposite happened. A year later it was repeated the other way round, and April 2025 showed a rise of 5.3%. The economy did none of that. The calendar did.

The same happens with weekends, public holidays and leap years. When two consecutive months move strongly in opposite directions, open a calendar before a spreadsheet.

## A hundred is not a quantity

Indices bring one more confusion. Our series says "2018 = 100", and many people read October's 105 as if it were a quantity of something. It only tells you which year was used as the yardstick. If we change the yardstick, all the levels change and none of the variations do.

<<base>>

The October index is 105.3 on one base and 146.3 on the other, and the annual change is identical in both. So a country with an index of 146 does not sell more than one with 105. It may simply have chosen an earlier starting year.

Statistics offices change the base every so often, and then more than the yardstick changes, because they also renew the sample and the products. To avoid losing the history, the two series are **spliced**: the old one is multiplied by a number that makes it match the new one in the period where both exist. Use the official spliced series when there is one and say so in the note. In [chapter 10](#inflation-fan) we will see what happens when someone forgets this step with inflation. The result is a 24% collapse that never took place.

## Mixing months and quarters

Often we want to compare a monthly figure with a quarterly one, such as GDP. Everything has to be taken to the slowest frequency, and it looks like a formality.

<<trimestre>>

Look at the last row. The fourth quarter of 2026 has a single month, October. If you draw it beside the others, you are comparing one month with complete quarters, and in a series where December weighs so much the deception is large. Always count how many months there are in each group, and leave out the one that is half done or mark it as partial.

You also have to think about which operation is right. An index is averaged. A **flow**, such as exports in dollars, is added up. A **stock**, such as debt, is taken at the end of the period. What is never done is to go in the opposite direction. Splitting a quarterly figure into three equal months does not add information, it makes it up.

## One month, four readings

With all this we can return to October 2026 and show it whole.

<<final>>

[[final|Supermarket sales in four measures. The orange dot is always October 2026.]]

Figure {f:final} is read in order. At the top left is what happened, with its Decembers. At the top right, the same thing season aside and on the same scale: now we can answer the question at the beginning, and the answer is a slow advance that stalls in 2026. Below are the two changes that appear in the press. In one the orange dot is barely above zero, and in the other well below it. Both journalists were right.

In a report you rarely need all four panels. For the news of the month, use the seasonally adjusted change. For a long view, the level. In both cases, write in the subtitle which one you used, because readers have no way of guessing.

One last caution with words. If a rate goes from 4 to 5%, it rose by one **percentage point**, not by 1%. In relative terms it rose by 25%. The three phrases circulate every day as if they said the same thing.

## Before you hand it in

- [ ] Does the subtitle say whether it is a level, a monthly change or a twelve-month change?
- [ ] If I compare consecutive months, did I use the seasonally adjusted series?
- [ ] Did I check what happened a year ago before interpreting the annual change?
- [ ] Did I look for holidays or Easter behind a strange jump?
- [ ] Does the note give the base year and say whether the series is spliced?
- [ ] Are all grouped periods complete?
- [ ] Did I write "percentage points" where it applied?

We know how to read one series. The next step is to put several together, and there the base year stops being a technical detail. If we compare currencies, stock markets or countries by starting them all at 100, someone has to choose the day on which all of them are worth 100. The next chapter shows that whoever chooses that date may be choosing the winner.

## Exercises

1. With the chapter's data, find a month in which the annual change is positive and the original monthly change is negative.
    a. Explain it in two sentences to someone who did not study economics.
    b. Which of the two would you put in the title of a report? Why?
2. Remove the season by hand, dividing the original series by the average of each month shown in the code output.
    a. How close do you get to the INE's series?
    b. In which months are you furthest away? Look up in which month Easter fell.
3. Repeat the seasonal chart with monthly inflation, using the data from chapter 10.
    a. Does the consumer price index have seasonality? Which month tends to be highest?
    b. Are five years enough to be sure?

## Further reading

Hyndman and Athanasopoulos's book is available in full online and is the best way into time series analysis. Its first chapters expand on what we saw about seasonal charts, and the rest teaches you to forecast. The INE bulletin is useful for comparing your reading with the official one.

- Hyndman, R. J. and Athanasopoulos, G. (2021). [Forecasting: Principles and Practice](https://otexts.com/fpp3/), 3rd edition. OTexts.
- INE (2026). [Retail trade activity bulletin, October 2026](https://www.ine.gob.cl/docs/default-source/actividad-mensual-del-comercio/boletines/2026/bolet%C3%ADn-sectores-econ%C3%B3micos-%C3%ADndice-de-actividad-del-comercio-(iac)-octubre-de-2026.pdf), in Spanish.

**Data.** INE (2026), [monthly supermarket sales](https://www.ine.gob.cl/estadisticas-por-tema/comercio-y-servicios/ventas-mensuales-de-supermercados) (in Spanish), monthly spliced, seasonally adjusted and trend-cycle series, 2018 base, to October 2026. Recent figures are provisional.

Full code: [ch06.R](code/ch06.R) and [ch06.py](code/ch06.py). Data: [supermarket_sales.csv](data/supermarket_sales.csv).
