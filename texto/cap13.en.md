# The series with episodes challenge {#series-with-episodes}

In October 2019 the largest protests in decades began in Chile. Five months later came the pandemic. How much more uncertain did the country become, and how long did it last? No daily survey asks. Andrés Sagner and the author of this book looked for the answer on Twitter: they followed accounts that talk about the economy and measured, day by day since 2012, how much disagreement and uncertainty there was in what they wrote. The idea adapts that of Baker, Bloom and Davis, who had done something similar by counting newspaper articles.

The result is a line. On its own it does not say much, because it rises and falls like any series. It becomes a story when someone writes on top of it what was going on at each jump.

[[final|An uncertainty index with its episodes annotated.]]

It is one of the charts most used to explain a crisis and one of those most often made badly. This chapter challenges you to make it well.

::: {.aviso}
**These data and these episodes are simulated.** The [original chart](https://sebabecerra.github.io/depu/) shows the index for Chile with its real events. Here we use an invented country, with a series of a similar shape and episodes with generic names. That way we know for certain what caused each jump, because we put it there. With real data you do not know, and that difference is half of the chapter.
:::

## What makes it hard

1. **The daily figure is almost all noise.** It has to be smoothed without making things up.
2. **Events come in crowds.** Years go by with nothing to note, and then five things happen in twelve months, right where the line is most interesting.
3. **Each label needs a line tying it to its point**, and those lines cannot cross other labels.
4. **To annotate is to claim.** A text next to a jump says "this caused it", even if nobody wrote that.

## Try it first

Look at figure {f:final} and try to work out the rule behind the labels. Why do some sit to the left of their line and others to the right? Why do they form a hill?

<details>
<summary>Hint 1: what if they were all at the same height?</summary>

They would pile up where there are many events together. Some have to go up. But the line that comes down from a high label goes through everything beneath it.

</details>

<details>
<summary>Hint 2: how do you avoid that crossing?</summary>

Think of flags, with the text on one side of the pole. If the flags point left and each is higher than the one before, the pole of the last one passes to the right of all the others.

</details>

<details>
<summary>Hint 3: and after the crisis?</summary>

The same in a mirror. The flags point right and go down. The two staircases meet above the most important point.

</details>

## First, take out the noise

<<datos>>

<<crudo>>

[[crudo|The index day by day.]]

In figure {f:crudo} you can guess that something happened in year 8, and little else. We need to average several days. The question is which ones.

A 30-day **moving average** replaces each figure with the average of a window. The window can look backwards, with the 30 days ending today, or be centred, with about 15 before and 15 after. It sounds like a technical detail. See what happens around the day the protests begin.

<<media>>

<<ventana>>

[[ventana|Two moving averages of the same data.]]

The centred average starts to rise more than a week *before* the protests. Nobody saw them coming. The line goes up because the average for those days already includes the ones that come later. Someone looking only at the chart could conclude that the index predicts crises, and it would be a false discovery manufactured by the window.

With the trailing average the opposite happens. The rise comes late, but it never uses information that did not exist. For a chart that places events in time, that is the honest one. Say in the subtitle which one you used.

## Then, decide what deserves a label

Here is the most common trap in the trade. You look at the line, see a jump, search that week's news and find something. You always find something. With that method any series ends up full of explanations, even one made with dice.

The right order is the opposite. **First write the list of important events, without looking at the series, and then draw all of them, including those that moved nothing.**

<<eventos>>

Each event carries its day and the highest value the series reached in the following 45 days, which is where the arrow will land. The second elections and the new cabinet moved almost nothing. They stay on the chart, because they say something: not all news is uncertainty.

## The staircase of flags

This is the hard piece. The function goes through the events in order. For each one it works out how far left its text reaches, finds the earlier poles it would cover, and places itself one level above the highest of them. If it covers none, it goes back to the ground.

<<pisos>>

The list of numbers is the height of each flag. You can see the hill at the crisis, going from 0 up to 3 and back down. For the right half we did not write another function. We changed the sign of the days, reversed them and used the same one, like someone looking in a mirror.

The width of the text is an estimate, 36 days per letter. If you change the size of the chart you have to change it, and the only way to find the number is to look and correct.

There are packages that arrange labels on their own, such as `ggrepel` in R and `adjustText` in Python. They are excellent for clouds of points. Here the labels have an order in time and it helps if it shows, so our own rule wins.

## All together

Now we draw from back to front: the grey bands, the reference lines, the poles, the series and the texts on top.

<<final>>

There are three different ways of marking time, and each means something. The dotted line is **a day**. The grey band is **a period**, with a beginning and an end. The arrow joins the event to the reaction of the series, which comes a few days later. If you used lines for everything, readers would not know that the lockdown lasted months.

The title does not say "Uncertainty index, years 1 to 11". It says what we measured: before the protests the series had never gone above 0.32, and it took 797 days to drop below that again. That is a duration, and it is the one thing the line alone does not let you work out by eye.

## Did this cause that?

In our invented country we know what caused each jump. We put in a shock of a certain size on day 2,830 and called it "protests". With real data you never have that certainty. The chart shows that two things happened at once, and readers fill in the rest without being asked.

That is no reason to stop annotating. It is a reason to choose your words. "Protests" next to the line is a fact and a date. "The protests sent uncertainty soaring" is a causal claim, and it needs more than a chart. Sagner and Becerra devote a good part of their article to that problem, with a model of the exchange rate.

## Your version

Take a series you know: the exchange rate, inflation, visits to a web page, the complaints an office receives. Before you open it, write down ten events with their dates. Then draw. Count how many match a movement and how many do not, and compare that with what you would have believed. If the result surprises you, you already have the title.

## Before you hand it in

- [ ] Was the list of events made before looking at the series?
- [ ] Are the ones that moved nothing there too?
- [ ] Does the subtitle say which moving average I used and whether it looks backwards?
- [ ] Do the label lines avoid crossing other texts?
- [ ] Are periods bands and days lines?
- [ ] Does the title claim something measurable and not a cause I did not prove?
- [ ] Does it say whether the data or the episodes are simulated?

So far every figure had a natural place: a column, a day. In the next chapter that ends. We are going to draw six hundred points that have no place of their own, only relationships with each other.

## Exercises

1. Change the window to 7 days and to 90.
    a. How many episodes can you still tell apart in each case?
    b. How much does the title change, measured in days?
2. Add three invented events on random days to the table. How many seem to be related to the series? What does that tell you?
3. Write the title in three ways, as a fact, as a cause and as a doubt. Which one can you defend with what the chart shows?
4. Harder: make `assign_levels` choose by itself the day on which the flags change sides. Hint: try every possible day and keep the one that needs the fewest levels.

## Further reading

The article by Sagner and Becerra is open access. ChartAccent studies which annotations the media use and proposes a classification that helps you see which one is missing.

- Baker, S. R., Bloom, N. and Davis, S. J. (2016). [Measuring Economic Policy Uncertainty](https://doi.org/10.1093/qje/qjw024). *The Quarterly Journal of Economics*, 131(4).
- Becerra, J. S. and Sagner, A. (2023). [Twitter-based economic policy uncertainty index for Chile](https://doi.org/10.4067/S0718-88702023000100041). *Revista de Análisis Económico*, 38(1), 41–69.
- Ren, D., Brehmer, M., Lee, B., Höllerer, T. and Choe, E. K. (2017). [ChartAccent: Annotation for Data-Driven Storytelling](https://doi.org/10.1109/PACIFICVIS.2017.8031599). *IEEE PacificVis*.

**Data.** Simulated for this book with a fixed seed, with the script [simular.py](https://github.com/sebabecerra/graficos-para-economistas/blob/main/datos/simular.py). The episodes are invented.

Full code: [ch13.R](code/ch13.R) and [ch13.py](code/ch13.py). Data: [uncertainty.csv](data/uncertainty.csv).
