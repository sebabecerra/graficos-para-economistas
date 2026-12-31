# The challenge of a year against all the others {#year-against-years}

In April 2023 a chart of sea temperature went around the world. It had more than forty lines, one per year, almost all of them grey and packed against each other. Above them ran a single dark line, that year's, which had left the group behind. The surface of the oceans stood at 21.1 degrees Celsius, a tenth of a degree above the previous record. A tenth of a degree in a sentence keeps nobody awake. Drawn against forty years of history, it needed no explaining.

The question that chart answers is one of the most common in economics: **is what is happening now unusual?** This chapter asks it about oil.

[[final|Oil in 2026 against the thirty-eight years before it.]]

The form comes from [Macro Plots](https://sebabecerra.github.io/macro-plots/), a project by the author of this book that puts four of these charts on one dashboard. By the end of the chapter we will have the full dashboard, with its data cards, and the code that makes it. Oil and the currencies are real, public data. The other three series on the dashboard are simulated, and say so.

## What makes it hard

1. **There are thirty-nine lines.** The usual advice is no more than five.
2. **Every year starts from a different price.** Ten dollars in one year, a hundred in another. They need a common base, and the choice of base changes the result.
3. **Years do not have the same days.** Holidays and weekends fall differently, and the first Monday in April is never the same day.
4. **The title claims a record.** It has to be checked with numbers, because the eye is easily fooled.

## Try it first

Before you go on, write one sentence saying what goes on each axis of figure {f:final}. Then think about how you would turn thirty-eight lines into background and one into the subject.

<details>
<summary>Hint 1: what goes on the horizontal axis?</summary>

Not the date, because each year would sit in a different place. It is the number of the day within the year: the first day with a price, the second, the third. That way they all start from the same point.

</details>

<details>
<summary>Hint 2: and on the vertical one?</summary>

How much the price has changed since the previous year ended. Every year starts near zero, whatever a barrel costs.

</details>

<details>
<summary>Hint 3: how do you quiet thirty-eight lines?</summary>

Give them all the same colour, very thin and almost transparent. Where many of them meet the transparency adds up, and the zone of normal years appears by itself.

</details>

## Bring the years to the same start

The file holds the daily price of two crude oils, Brent and WTI, and the value of the US dollar in Brazilian reais and Japanese yen, from December 1987. For now we will use only Brent.

<<datos>>

The function does three things. It finds the last price of each year, computes each day's change from the last price of the *previous* year, and numbers the days from one.

<<preparar>>

Brent closed 2025 at 61.35 dollars. On 7 April 2026 it reached 138.21, up 125%. In December it stood at 93.05.

Why the previous year's close and not the first day of the year? Because the first day already contains a change. If the price jumps 5% on 2 January, starting there erases the jump. With the other base, the 2026 peak would be 123% and not 125%. Here the difference is small, and in 2009 it is huge: the price rose so much in the first session of that year that its best moment goes from 120% to 83% depending on the base. **Both are valid. Choose one, use it for every year and write it in the subtitle.**

## The first attempt

This is what you get when you ask any program for "one line per year".

<<espagueti>>

[[espagueti|The same chart with one colour per year.]]

All the data are there and there is no message. Nobody can tell thirty-nine colours apart or keep going back and forth to the legend. People call this a *spaghetti chart*, and they are right.

The advice of no more than five lines holds when the reader has to follow them one by one. Here they do not. The previous years are **a single thing**, the range of what usually happens, and drawing them all is the most honest way to show that range. An average with a band would use less ink, but it would hide that 2020 fell more than 80%, or that 1999 ended at more than double.

## Check the record

The eye sees the amber line above the crowd in April. That is not enough to write "never". The calculation asks where 2026 ranks among all the years, at the same point in the calendar, at four different moments.

<<lugar>>

Each line shows the day, the rank of 2026, its change and the best of the previous years. On day 20 it was fifth. On day 66 it was first, and the runner-up stood at 41%. This is not a record by a whisker, it is three times the previous one.

Now look at the last two. By day 150 it had dropped to fourth place, and at the end of the year it is fifth. **The record is true and it has a date.** A title saying "2026, the year oil rose the most" would be false: 1999 reached 151%. That is why ours says "by that point in the year".

::: {.aviso}
**Be wary of percentages that start from the floor.** The year 1999 has the highest line in the chart, and it was not a year of expensive oil. Brent had closed 1998 at 10.54 dollars, and from there any recovery is a giant percentage. The same goes for 2009. A chart of changes shows how much something moved, never how much it is worth.
:::

## Figure and ground

Now we draw. First the background, then the zero line and last the year that matters. The function takes the colour and the limits because we are going to use it again.

<<dibujar>>

The axis is in trading days, but nobody thinks in terms of "day 66". The month names sit on the first trading day each month had in 2026. For other years that day moves a little. Day 66 fell between 2 and 10 April depending on the year. It is an error the reader will not notice, and one worth stating in the footnote.

<<final>>

Of the thirty-eight years in the background only three carry a name: the two that ended furthest above 2026 and the one that ended lowest. Those are the ones anybody will ask about. The rest stay anonymous on purpose.

## Try it yourself

On paper you have to choose one year. On a screen the reader can choose. Pick 2020 and see the pandemic collapse, or pick 2008 and follow how a year that was rising ended up as the worst of all.

<div class="anio-vivo"></div>

The button draws the year day by day. It is more than decoration, because it makes you see the line without knowing how it ends, just as people saw it at the time. Use it in a presentation and leave the chart still in a report.

## Was it unusual for everything?

One chart answers whether oil had an unusual year. Four answer whether the year was unusual. Since the function is already written, finding out costs little.

<<paneles>>

[[paneles|The same question for two crude oils and two currencies.]]

The two crude oils tell the same story. The two currencies spend the whole year inside the grey crowd. Without the lower panels it would be easy to write that 2026 "shook the markets". With them, the correct sentence is about oil.

Each row has its own scale. If everything shared the oil scale, the currencies would be flat lines. The rule is that panels meant to be compared with each other, those in the same row, must share one, and the subtitle warns about the rest.

One case leaves the frame. On 20 April 2020 WTI closed at −36.98 dollars: you had to pay for someone to take the barrel away. As a percentage that is a fall of 160%, which in principle cannot exist. Stretching the axis to show it would flatten everything else. We cut it and say so in the note.

## The full dashboard

The original project does not show one chart, it shows four, and each has a card on top: what it is, its unit, how far it has gone this year, up to what date, and the low and high of its whole history. That card turns a drawing into something you can consult every morning.

[[lado|On the left, the author's dashboard in March 2026. On the right, the one this chapter's code produces.]]

The original uses oil, gold, the S&P 500 and the IPSA, Chile's main stock index. Here the oil is the same, WTI. The other three are invented prices, a metal and two stock markets, that move like real ones. We join them in a single table and apply `prepare`, the function from the start. Nothing in it had to change.

<<activos>>

Each line shows how many years the series has, its low and its high, how far 2026 has gone and where that year ranks. These are the numbers that go on the card. Oil is sixth out of 39. The other three sit around the middle of the table.

The card is written with text placed by hand on the chart. Its position is not measured in days or percentages but in fractions of the panel: 0 is the left edge, 1 the right one, and 1.33 is a third above the ceiling. That way the card always lands in the same spot, even if one panel reaches 60% and another 190%.

<<ficha>>

The colour of the number has one rule and only one: green if the year is up and red if it is down. It also carries its sign, for those who cannot tell the two colours apart.

<<tablero>>

[[tablero|Four prices, each against its own history.]]

Here every panel has its own scale, the opposite of what we did with the currencies. The reason is the question. A dashboard does not ask which one rose most. It asks whether each one is within **its own** normal, and for that the grey cloud in each panel is the only yardstick that matters. The cost is that heights cannot be compared across panels, which is why the percentage is written out.

In the original you can move the cursor to find out which year each grey line is. Here too. On a phone, tap a line.

<div class="tablero-vivo"></div>

Paper and screen now do different jobs. Paper carries the conclusion in its title. The screen lets each reader look for the year they remember.

## Your version

This chart works for anything that repeats every year: inflation accumulated month by month, a shop's sales, rainfall, tourist arrivals, a ministry's spending. Choose one with at least ten years and put the current year on top. Before drawing, write down whether you think this year is normal. Then count where it ranks and compare.

## Before you hand it in

- [ ] Do all years use the same base, and is it written in the subtitle?
- [ ] Does it say how the days were aligned?
- [ ] Can the year that matters be made out from two metres away?
- [ ] Did I check the record with a calculation and not only by eye?
- [ ] Does the title say at what point in the year it was true?
- [ ] Did I warn the reader if a high percentage comes from a very low base?
- [ ] Does it say which data fall outside the frame?
- [ ] If it is a dashboard, does each panel state its unit, its date and its source?

So far, each chart began with a series or a network. One last challenge remains, in which every date brings a whole curve. The figure for a month is no longer one point but nine, and we have to decide what happens between them. It is the curve the market looks at when it wonders whether a recession is coming, and we are going to watch it flip.

## Exercises

1. Change the base to the first day of each year.
    a. Where does 2026 rank on day 66?
    b. Which year changes most in the final chart?
2. Replace the grey lines with a band between the 10th and 90th percentiles of each day. What do you gain and what do you lose?
3. Highlight 2020 instead of 2026 and write a title that holds for the whole year.
4. Align by calendar date instead of trading day. Does the rank of 2026 on 7 April change?
5. Harder: make the chart for a monthly series, with twelve points per year. Which part of the function stops working?

## Further reading

The Live Science article shows the ocean chart and explains its record. Tufte, in the chapter on small multiples, gives the underlying reason for repeating one form across several panels.

- Live Science (2023). [Ocean surface temperature record](https://www.livescience.com/ocean-surface-temperature-record).
- Tufte, E. R. (1990). *Envisioning Information*. Graphics Press.
- Wilke, C. O. (2019). [Handling overlapping points](https://clauswilke.com/dataviz/overlapping-points.html), in *Fundamentals of Data Visualization*. O'Reilly.

**Data.** The metal and the two stock markets on the dashboard are simulated with a fixed seed. Oil: U.S. Energy Information Administration. Currencies: Federal Reserve, H.10 release. Both are in the public domain and were taken from the copies at [Data Packaged Core Datasets](https://github.com/datasets) on 30 December 2026.

Full code: [ch15.R](code/ch15.R) and [ch15.py](code/ch15.py). Data: [daily_prices.csv](data/daily_prices.csv) and [simulated_assets.csv](data/simulated_assets.csv).
