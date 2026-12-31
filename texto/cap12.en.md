# The challenge of the histogram of years {#histogram-of-years}

In 1914 the geneticist Albert Blakeslee lined up 175 students from an agricultural college in Connecticut on a field, each in the row that matched their height, and took a photograph. The longest rows were in the middle and the short ones at the ends. It was a histogram made of people. Anyone who looks at the photo sees the shape of the group and, on moving closer, the faces.

An ordinary histogram keeps the shape and throws away the faces. It says that there were 32 years with a return between 0% and 10%, and does not say which. The author's gives the names back.

[[lado|On the left, the author's chart. On the right, the one this chapter's code produces.]]

The one on the left of figure {f:lado} is called [*151 Years of S&P 500 Returns*](https://sebabecerra.github.io/sp500/histogram/) and is one of the author's projects. From a distance it reads like any histogram. Up close, readers look for a year and find it. The challenge is to reach that chart from a list of prices, without skipping anything.

::: {.aviso}
**The data in the chart on the right are simulated.** It is an invented index, with 151 years and a distribution similar to the real one. The years run from 1875 to 2025 so that the tiles look like the original's, but they are only labels: here 1939 was the best year because that is how the draw came out.
:::

## What makes it hard

1. **The data are not the returns.** What exists is the price for each month, and the annual return has to be calculated without choosing the wrong base.
2. **The software hands over the bar, not what is inside.** A histogram counts and forgets. We need to remember which year takes each place.
3. **There is no function that draws those tiles.** They have rounded corners and the year written inside.
4. **There are 151 labels on ten colours.** Black reads well on yellow and is lost on dark blue.

## Try it first

Before programming, do it on paper. Write down any twelve numbers, draw columns ten units wide and place each number in its column, one on top of another. Notice what you ask yourself before placing each one. Those questions are the code.

<details>
<summary>Hint 1: what does each tile need to know?</summary>

Two things: which column it goes in and how many tiles are below it. With that it has coordinates.

</details>

<details>
<summary>Hint 2: how do you round to the right column?</summary>

Divide by 10, go down to the integer below and multiply by 10. Watch out for negatives. A return of −3% goes in the column that starts at −10, not in the one that starts at 0.

</details>

<details>
<summary>Hint 3: how do you draw a rounded corner?</summary>

It is a quarter of a circle. A tile is four of them, one at each corner, and a polygon that joins them.

</details>

## Step 1: from price to return

The file has the level of the index at the close of each month. It has 1,813 rows, starting in December 1874.

<<datos>>

A year's return compares one December with the December before. That is why the series starts in 1874: without that month there would be no return for 1875. We keep the Decembers and divide each one by the one before it.

<<retornos>>

There are two common mistakes here. One is to compare January with December of the same year, which leaves a month out. The other is to add up the twelve monthly returns, which does not give the same result because each month grows on top of the last. Dividing the two ends avoids both.

<<resumen>>

We have 151 returns, between −45.7% and 54.9%. The average is 11.1%, only 13 years came within two points of it and 75% ended with a gain. One of those numbers will be the title.

## Step 2: see what the software does alone

<<primero>>

[[primero|The automatic histogram, with thirty bins.]]

Figure {f:primero} is not badly made and is of little use. The edges fall anywhere, zero ended up inside a bar and there is no way of knowing which years they are.

## Step 3: a column for each year

<<columnas>>

The function divides, goes down to the integer and multiplies again. The first line of the output tests it with four cases: 14.7 goes to the 10 column, 3 to the 0 column, −3 to the −10 column and −44 to the −50 column. Testing the negatives before going on saves you from a mistake that cannot be seen later.

The other decision is to cap the ends. Everything above 50% goes to the last column and everything below −50% would go to the first. That way the chart always has eleven columns, even if an exceptional year arrives.

The ten-point width is also a decision, and it is worth examining before settling on it.

<<anchos>>

[[anchos|The width of the column changes what you see.]]

In figure {f:anchos}, with columns of 5 points several peaks appear, and one starts looking for explanations. With columns of 20 a single tower is left. With 10 you can see the rise, the two tails and the cut at zero. If the story you were going to tell disappears when you change the width, it was not a story.

## Step 4: a row for each year

The height is missing. We sort the years by column and, within each one, from the worst return to the best. Then we number them.

<<filas>>

These are the seven years in the 40 column. The worst of them, with 40.1%, is at the bottom in row 0, and the best, with 45.3%, at the top. This order comes from the original and adds information: the height of a tile within its column says something too. The trick of numbering within a group is worth having on its own. It helps you keep the three largest of each country or number each customer's complaints.

With the column and the row we work out where the tile goes on the page. We use the measurements of the original, 84 wide, 38 high and 4 of gap.

<<coordenadas>>

The year 2025 ended up in the 10 column, with 26 years below it. Its corner is at the point (528, 1092). You can check it by hand: it is the seventh column, so there are six tiles of 88 to its left.

## Step 5: the tile

The software can draw rectangles with square corners. The rounded corner is made from a quarter of a circle, and the tile from four.

<<esquinas>>

[[ficha|The points that make up a tile.]]

Figure {f:ficha} shows what is behind it. There are eight points per corner, and the polygon joins them. The straight sides come for free, because there are no points between one corner and the next. With more points it would look the same.

Now we repeat it 151 times, one per year, each in its place.

<<cuerpo>>

## Step 6: colour and ink

The colours are the original's. They go from red to blue by way of yellow, one colour per column, except the first two, which share the dark red. They do not carry the message alone, because position already tells it. Someone who cannot tell red from green reads the chart just the same.

The problem is the text. There is a way of calculating whether black or white works better. The lightness of a colour is not the average of its components, because the eye is much more sensitive to green than to blue. The function uses the weights in the web accessibility standard.

<<colores>>

In the original every year is written in black, and on the dark columns it is hard to read. The function corrects that: it gives white ink to the three columns on the left and to the last one. Keep it, because it is useful in heat maps and in any bar with the number inside.

The tile for the latest year is the exception. It is dark with a light edge, because it is the first one that anyone who opens the chart looks for.

<<pintar>>

## The chart, step by step

Before putting together the final version, look at how the pieces add up. Each panel adds one thing to the last.

<<pasos>>

[[pasos|The four layers of the chart.]]

The first panel of figure {f:pasos} already has everything that is hard, which is knowing where each year goes. The other three are drawing. If something goes wrong in yours, go back to the points: the mistake is almost always there.

## All together

<<final>>

[[final|Each year of an invented index, in the column of its return.]]

Figure {f:final} adds the numbers on the axis, the title and the note. In the original, the number sits at the centre of the column and says where it **starts**: 10% means from 10 to 20. A reader could take it another way, so the note explains it.

The title uses what we calculated in step 1. Everyone talks about the average return of the stock market, and looking at the tiles you see that an average year is a rarity. A chart that showed only the average would have hidden what an investor is actually going to live through.

## What it costs

This chart is tall. With 151 years it takes a whole page, and with a thousand it does not work. It is useful when there are dozens or a few hundred cases and each has a short name that readers recognise.

There is also something the tiles do not show, which is the order in time. Did the bad years come together or spread out? With some effort you can work it out by looking at the numbers, but a line would say it at once.

## Your version

Find a list of about a hundred things with a short name and a number. It could be the months of inflation of recent years, the districts of your region or the countries of the Americas and their growth. Decide the width of the column, put the important cut at an edge and highlight a single tile.

## Before you hand it in

- [ ] Did I calculate the return from December to December?
- [ ] Did I test the column function with negative numbers?
- [ ] Does zero, or the value that matters, fall at the edge of a column?
- [ ] Does it say what the number under each column means?
- [ ] Can every tile be read, including those in the dark columns?
- [ ] Does it say whether the data are simulated?

Here the years lost their order to show their shape. The next challenge is the opposite: a series that moves forward day by day, with a question written on every jump. *What happened there?*

## Exercises

1. Change the column to 5 points in the final chart.
    a. What has to be adjusted besides the width?
    b. Which of the two would you show to someone about to retire? Why?
2. Sort the tiles in each column by year instead of by return. Which question does each order answer better?
3. Calculate the return by adding up the twelve months and compare it with the correct one. In which years is it most wrong?
4. Put the numbers on the axis at the edges of the columns instead of the centre. Can it be understood without the note?
5. Harder: do it with the real stock market. The economist Robert Shiller publishes a monthly series of the S&P 500 since 1871 on [this page](https://shillerdata.com/). Check the terms of use before publishing and compare the shape with that of the invented index.

## Further reading

Schilling, Watkins and Watkins start from the photographs of students to explain why we sometimes see two peaks where there is one. It is a short read that changes the way you look at a histogram.

- Freedman, D. and Diaconis, P. (1981). [On the histogram as a density estimator: L2 theory](https://doi.org/10.1007/BF01025868). *Zeitschrift für Wahrscheinlichkeitstheorie und verwandte Gebiete*, 57.
- Schilling, M. F., Watkins, A. E. and Watkins, W. (2002). [Is Human Height Bimodal?](https://doi.org/10.1198/00031300265) *The American Statistician*, 56(3).
- W3C. [Relative luminance](https://www.w3.org/TR/WCAG21/#dfn-relative-luminance), in the WCAG 2.1 accessibility guidelines.

**Data.** Simulated for this book with a fixed seed. The script that generates them is [simular.py](https://github.com/sebabecerra/graficos-para-economistas/blob/main/datos/simular.py).

Full code: [ch12.R](code/ch12.R) and [ch12.py](code/ch12.py). Data: [monthly_index.csv](data/monthly_index.csv).
