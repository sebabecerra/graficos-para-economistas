# Comparing assets and countries {#comparing-assets-and-countries}

By 22 December 2026, the Brazilian real had gained 9.1% against the dollar. By that same 22 December 2026, the real had lost 9.0%. Both statements use data from the US Federal Reserve, measure the same thing and are correctly calculated.

The difference lies in the starting point. The first counts from the last day of 2024. The second, from 7 April 2026, the day oil reached its peak. An exporter, a tourist and a politician can each pick a date and tell three stories about the same currency without telling a single lie.

In [chapter 6](#time-series) we saw that "rose" needs a "since when". When several series are compared at once that detail becomes decisive, because the date we choose does not only change the numbers: it can change who is winning. In this chapter we compare eight currencies and a barrel of oil, and look for a way of doing it that we can defend.

## Nine series and no unit in common

The currencies come from the Federal Reserve's H.10 release. The oil is Brent, which serves as a reference for much of world trade and whose price is published by the EIA, the US energy agency. These are daily data, from the end of 2024 to 22 December 2026.

<<datos>>

Before loading the table we kept only the days on which there are data for all nine series. Each market has its own holidays, and if they are not matched you end up comparing one market's Monday with another's Tuesday. The Chilean peso does not appear in the H.10. The Central Bank of Chile publishes it, and it is added as one more column, which is what exercise 2 proposes.

Let us draw everything together and see what happens.

<<primero>>

[[primero|Eight currencies and oil, each in its own unit.]]

The yen trades at about 160 per dollar and the euro at 0.9, so in figure {f:primero} the yen flies along the top and the euro seems not to exist. The chart sorted the series by their unit of measurement, which nobody cares about. We have to bring them to a common yardstick.

## Up has to mean the same thing

The most common yardstick is to start them all at 100 and see how far each one gets. First there is a less visible matter to settle. The Federal Reserve reports how many units of local currency a dollar costs. If that number rises, the currency *loses* value. With oil it is the other way round. In the same chart, a rising line would be good news for oil and bad news for the real.

We fix it by turning the currencies over, so that they all say how many dollars one unit is worth. Then we divide by the value on the starting date and multiply by 100. This is called **base 100**.

<<invertir>>

Now up means the same for every line: worth more dollars. The function also takes care of an annoying case. If the chosen date was a holiday and there are no data, it stops and says so, instead of delivering an empty chart.

You might think it was enough to change the sign of the variation. With small movements the difference hardly shows, and with large ones it does. If the dollar rises by 25% against a currency, that currency does not lose 25%. It loses 20%, because 1/1.25 is 0.80. In a sharp devaluation the mistake makes it into the headlines.

## The date that picks the winner

We can now compare. It remains to decide since when, and we try four starting points that anyone would find reasonable: the end of 2024, twelve months back, the end of 2025 and the peak of oil.

<<partidas>>

Follow the row for the real. It gains 9.1% since the end of 2024, loses 3.4% so far in 2026 and loses 9.0% since April. The Norwegian krone gains 14.5% or loses 2.9%. None of these figures is wrong, and any of them could head a press release.

Instead of arguing about one date we can try them all. In figure {f:fechas} the horizontal axis has an unusual meaning and should be read slowly: it is the **starting date**. The height says how much each currency gained from that day to the end. That is why all the lines finish at zero, since whoever starts on the last day neither gains nor loses.

<<fechas>>

[[fechas|Gain of each currency against the dollar, depending on the date you count from.]]

The chart separates two kinds of claim. The yuan is the best of the eight currencies on 404 of the 485 possible starting dates. That is more than eight in ten. You can say that it gained the most in the group and stand by it, with one caveat that should be written down: counting from the first months of 2025, the Norwegian krone beats it. What you say about the real, on the other hand, depends on when you start counting, and readers have a right to know.

Which date can be defended? A calendar date that you would always use, such as the close of the year or twelve months back. An event that is the subject of the chart, if you write it in the subtitle. Or the average of a long period, so that no single day is in charge. The one that cannot be defended is the date chosen after seeing the result.

You also have to say how long the window is. "Year to date" and "over twelve months" sound alike, and in December they almost coincide: 51.7 and 49.5% for Brent. In March, the first covers three months and the second twelve. If you compare two countries, use the same window and the same last day for both.

## Two axes, any story

There is a solution that seems to spare us all this. When two series have different units, software offers to give each its own axis, the left one for the first and the right one for the second. It is very popular in the financial press. Let us see what happens with oil and the currency of a country that exports it, Norway.

<<doble>>

[[doble|Brent and the Norwegian krone, with two different choices of the right-hand axis.]]

The two panels in figure {f:doble} have exactly the same data. Only the limits of the right-hand axis change. In one, oil and the krone go hand in hand, and you can almost hear the explanation. In the other they have nothing to do with each other. The person who draws decides the conclusion, and the person who reads never learns that there was a decision. It is a worse problem than the cut axis in [chapter 2](#how-the-eye-reads), because there readers could at least notice the cut.

If the question is whether two series move together, it has to be answered with a calculation. **Correlation** goes from −1 to 1 and measures just that. Between the levels of the two series it is 0.54, which seems a fair amount. Between their daily changes it is a mere 0.14. The first figure says that over these two years they had similar ups and downs. The second, that knowing what oil did today hardly helps to know what the krone did. We will come back to this difference in [chapter 8](#relationships), where there is an example with chocolate.

## The same scale for everyone

Instead of piling up nine lines we can give each series its own panel. This technique is called **small multiples**, and it works because once readers learn to read one panel they can read them all. But it comes with a condition.

<<escala>>

[[escala|Oil and two currencies in 2026, on a common scale.]]

In figure {f:escala} the three panels share the vertical axis, and that is why the important thing can be seen. Oil reached more than double its initial price, and beside that the currencies hardly moved. In 2026 the conflict in the Strait of Hormuz shook the oil market, and we will come back to it in [chapter 9](#interactivity).

If each panel chose its own scale, all three would look equally agitated. Free scales are useful when we want to see the shape of each series and not its size. In that case we have to say so in the subtitle, because readers will assume the opposite.

## Eight currencies, one fair comparison

The last figure made it clear that oil flattens the currencies. There is no point in forcing them to share a page: what happened to oil is another question. We keep the eight currencies and gather the decisions we have made. All of them go up when they gain value. The starting point is the close of 2025, a calendar date. The scale is common. And the panels are sorted, from the one that gained the most to the one that lost the most.

<<final>>

[[final|Eight currencies against the dollar in 2026.]]

Each panel in figure {f:final} shows one currency in blue and the other seven in grey. It is the device from chapter 1, switching everything off and lighting up a single thing, repeated eight times. That way you can follow each currency without losing sight of the group.

The yuan gained 4.3% and the Norwegian krone 1.6%. The other six lost, and the Mexican peso fell the most, by 9.7%. The title says "almost all these currencies" with care, because they are eight and not the whole world.

One final warning about what a 104 means. It does not say that the yuan is a stronger currency than the real, but that it has risen more since the start. Indices compare paths, never levels. And if you ever compare investments in different countries, bring them to the same currency or take out inflation. A stock market that rises by 30% where prices rise by 40% was not a good investment.

## Before you hand it in

- [ ] Do all series go up when they gain value?
- [ ] Does the subtitle say which date equals 100, and can I explain why that one?
- [ ] Did I try at least one other starting date, and does the conclusion hold?
- [ ] Do all series end on the same day?
- [ ] Is there a single vertical axis?
- [ ] Do the panels share a scale, or does the subtitle say they do not?
- [ ] Are the panels sorted by the data?

Oil and the krone left us with an open question. Two things can go together without one moving the other, and they can also go together for a reason that does not appear in the chart. How do you draw a relationship without claiming too much? That is what the next chapter is about.

## Exercises

1. Move the base date until a currency other than the yuan wins.
    a. Which date did you find? Could you defend it before an editor?
    b. Write the misleading headline and the honest one for that same currency.
2. Download the observed dollar from the Central Bank of Chile and add the peso to the table.
    a. What do you do with the holidays that do not match?
    b. Redo the final chart. Where does the peso rank? And if the starting point were the end of 2024?
3. Find a chart with two vertical axes in the press.
    a. Redo it in base 100 and then with two panels.
    b. Does what the title said still hold?

## Further reading

The article by Schwabish that we recommended in chapter 1 devotes a part to charts with too many lines and shows how to turn them into panels. To go deeper into small multiples, the classic reference is Tufte.

- Schwabish, J. A. (2014). [An Economist's Guide to Visualizing Data](https://doi.org/10.1257/jep.28.1.209). *Journal of Economic Perspectives*, 28(1), 209-234.
- Tufte, E. R. (1990). *Envisioning Information*. Graphics Press.

**Data.** Federal Reserve (2026), [H.10, foreign exchange rates](https://www.federalreserve.gov/releases/h10/), taken from the public copy at [github.com/datasets/exchange-rates](https://github.com/datasets/exchange-rates). U.S. Energy Information Administration (2026), [Brent spot price](https://www.eia.gov/dnav/pet/hist/RBRTED.htm), taken from [github.com/datasets/oil-prices](https://github.com/datasets/oil-prices). Changes and base 100 are our own calculations.

Full code: [ch07.R](code/ch07.R) and [ch07.py](code/ch07.py). Data: [currencies_oil.csv](data/currencies_oil.csv).
