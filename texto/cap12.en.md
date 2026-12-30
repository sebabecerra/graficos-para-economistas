# The histogram of years challenge {#histogram-of-years}

In 1914 the geneticist Albert Blakeslee lined up 175 students from an agricultural college in Connecticut on a field, each in the row that matched their height, and took a photograph. The longest rows were in the middle and the short ones at the ends. It was a histogram made of people. Anyone who looks at the photo sees the shape of the group and, up close, the faces.

An ordinary histogram keeps the shape and throws away the faces. It says that 36 years had a return between 0% and 10%, and it does not say which. This one gives the names back.

[[final|Every year of an invented stock index, in the column of its return.]]

From a distance it reads like any histogram. Up close, readers look for a year and find it: 95 and 125 were the worst, 10 and 141 the best. The challenge of this chapter is to build it.

::: {.aviso}
**These data are simulated.** The [original chart](https://sebabecerra.github.io/sp500/histogram/) shows 151 years of the S&P 500. So that you can work without downloading anything, here we use an invented index, with years numbered from 1 to 150 and a distribution similar to that of a stock market. No value belongs to a real year.
:::

## What makes it hard

1. **The software gives you the bar, not what is inside.** A histogram counts and forgets. We need to remember which year takes each place.
2. **Someone has to decide where each column ends.** The bin width changes the shape, and zero cannot fall in the middle of a column.
3. **The tiles have round corners** and there is no function that draws them with the text inside.
4. **There are 150 labels on nine colours.** The black that reads well on yellow gets lost on dark blue.

## Try it first

Before you program it, do it on paper. Write down any twelve numbers, draw columns in steps of ten and place each number in its column, one on top of the other. Notice what you ask yourself before placing each one. Those questions are the code.

<details>
<summary>Hint 1: what does each tile need to know?</summary>

Two things: which column it belongs to, and how many tiles were already in that column. With that it has coordinates.

</details>

<details>
<summary>Hint 2: how do you round to the right bin?</summary>

Divide by 10, go down to the integer below and multiply by 10. Watch the negatives. A return of −3% belongs in the column that starts at −10, not the one that starts at 0. `floor()` gets it right, and dropping the decimals gets it wrong.

</details>

<details>
<summary>Hint 3: how do you draw a round corner?</summary>

It is a quarter of a circle. A tile is four of them, one at each corner, and a polygon that joins them.

</details>

## What the software gives you

<<datos>>

The average is 8.4%, only 16 years came within two points of it, and 73% ended with gains. Keep those three numbers. One of them will be the title.

<<primero>>

[[primero|The automatic histogram, with thirty bins.]]

Figure {f:primero} is not badly made and is of little use. The bars look ragged, the edges fall anywhere, and you cannot tell whether a column mixes good years with bad ones, because zero ended up inside a bar.

## Each year in its place

The next function is the heart of the chapter and makes two decisions. The first computes the column. The second counts, within each column and in order of year, how many tiles there are so far.

<<fichas>>

Year 150 fell in the 0 column and is tile number 35, counting from zero. Because we sorted by year before counting, old years sit at the bottom and new ones at the top. Nobody notices this detail, and it lets you find a year without reading them all.

This trick of numbering within a group is worth having on its own. It stacks tiles, finds the top three in each country, or numbers the complaints of each customer.

## In steps of how much?

The bin width is your decision, not the software's. See what happens to the same 150 years.

<<anchos>>

[[anchos|The width of the column changes what you see.]]

With 5-point bins several peaks appear, and one starts looking for reasons. With 20-point bins everything looks like a tower. With 10 you can see the rise, the tail of bad years and the break at zero. There are formulas for choosing the width, such as the one by Freedman and Diaconis, and they are a good starting point. The final test is different: change the width, and if the story you were going to tell disappears, it was not a story.

The column from −20% to −10% has 16 years and the next one has 14. Are those two hills, one of bad years and one of good years? With a difference of so few tiles you cannot say. The same thing happened to the photo of the students. It seemed to have two peaks, and much later a group of statisticians showed that small samples and bins are enough to manufacture them.

## The tile

The software knows how to draw rectangles with square corners. The round corner is made of four quarter circles. We work in units of the tile itself, 84 wide by 38 high, as if they were millimetres of a piece we are about to cut.

<<esquinas>>

That is 32 points, eight per corner. More would look the same.

## The ink

We still have to choose the colours. They run from red to blue through yellow, as in the original, and change from yellow to green exactly at zero. They do not carry the message alone, because the position of the column already says it. Someone who cannot tell red from green reads the chart just as well.

The problem is the text. We could decide by eye where black goes and where white goes, but there is a way to compute it. The lightness of a colour is not the average of its components, because the eye is far more sensitive to green than to blue. The function uses the weights of the web accessibility standard.

<<colores>>

Only the two outer columns need white ink. Keep the `ink` function. It works in heatmaps, in coloured tables and in any bar with the number inside.

## All together

<<final>>

The tile for the latest year does not take the colour of its column. It is dark with a light border, and it is the first thing anyone looks for when they open the chart. How did we do *this* year compared with all the others? That same question will fill [chapter 15](#year-against-years).

The numbers on the axis sit at the **edges** of the columns and not at the centre. It seems minor. If you wrote "0%" under the centre, readers would not know whether that column runs from 0 to 10 or from −5 to 5.

The title uses what we computed at the start. Everyone repeats that the stock market returns "8% a year on average", and the tiles show that an 8% year is a rarity. A chart showing only the average would have hidden the one thing an investor will actually live through.

## What it costs

This chart is tall. With 150 years it takes a full page, and with a thousand it does not work. It is for when there are dozens or a few hundred cases, when each has a name readers recognise, and when that name is short. Years meet all three conditions. A thousand companies meet none, and for them there is the usual histogram.

There is also something the tiles do not show, which is order. Did the bad years come together or spread out? With effort you can work it out from the numbers, but a line would say it at once.

## Your version

Find a list of about a hundred things with a short name and a number. They could be the monthly inflation figures of recent years, the towns in your region or the countries of the Americas and their growth. Decide the bin width, put the important break at an edge and highlight a single tile. If you are not sure which one, think about who will look at the chart and what they will search for first.

## Before you hand it in

- [ ] Does zero, or the value that matters, fall on the edge of a column?
- [ ] Did I try other widths, and does the story hold?
- [ ] Are the axis numbers at the edges?
- [ ] Can every tile be read, including those in dark columns?
- [ ] Does the order within each column help find a case?
- [ ] Does it say whether the data are simulated?

Here the years gave up their order to show their shape. The next challenge is the opposite: a series that moves day by day, with a question written on every jump. *What happened there?*

## Exercises

1. Change the bin to 5 points in the final chart.
    a. What needs adjusting besides the width?
    b. Which of the two would you show someone about to retire? Why?
2. Sort the tiles in a column by return, from lowest to highest, instead of by year. Which question does each order answer better?
3. Into which column does a return of exactly 10% fall? Decide whether you are happy with that and write it in the chart's note.
4. Harder: do it with the real stock market. The economist Robert Shiller publishes a monthly S&P 500 series since 1871 on [his page](https://shillerdata.com/). Compute the change from December to December, check the terms of use before publishing, and compare the shape with that of the invented index.

## Further reading

Schilling, Watkins and Watkins start from the photos of students to explain why we see two peaks where there is one. It is a short read that changes how you look at a histogram.

- Freedman, D. and Diaconis, P. (1981). [On the histogram as a density estimator: L2 theory](https://doi.org/10.1007/BF01025868). *Zeitschrift für Wahrscheinlichkeitstheorie und verwandte Gebiete*, 57.
- Schilling, M. F., Watkins, A. E. and Watkins, W. (2002). [Is Human Height Bimodal?](https://doi.org/10.1198/00031300265) *The American Statistician*, 56(3).
- W3C. [Relative luminance](https://www.w3.org/TR/WCAG21/#dfn-relative-luminance), in the WCAG 2.1 accessibility guidelines.

**Data.** Simulated for this book with a fixed seed. The script that generates them is [simular.py](https://github.com/sebabecerra/graficos-para-economistas/blob/main/datos/simular.py).

Full code: [ch12.R](code/ch12.R) and [ch12.py](code/ch12.py). Data: [returns.csv](data/returns.csv).
