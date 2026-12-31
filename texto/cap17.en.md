# The challenge of the returns map by company {#returns-map}

In 1990, in a laboratory at the University of Maryland, several people shared an 80-megabyte hard disk, and Ben Shneiderman wanted to know who was filling it. A tree of folders did not help, because it showed where each file was and not how much it weighed. He thought of sharing out the whole screen: one rectangle per folder, inside it one per file, and the size of each according to the space it took. He called it a *treemap*. In 1998 Martin Wattenberg used the same idea to show the stock market on the SmartMoney website, with each company's price changing colour live. It has been the best-known way to see an entire market at a glance ever since.

[[lado|On the left, the author's chart. On the right, the one this chapter's code produces.]]

The one on the left of figure {f:lado} comes from [*What Does the S&P 500 Really Tell You?*](https://sebabecerra.github.io/sp500/market-map/), one of the author's projects. Each box is a company. Its area is its weight in the index and its colour is how much it rose or fell. Boxes are grouped by industry, and industries by sector. The challenge is to build all of it, including the part that is almost always left to a package: deciding where each box goes.

::: {.aviso}
**The data in the chart on the right are simulated.** They are 240 invented companies, with names like Company 1. The sectors, the weights and the size of the moves resemble those of a real market, and nothing more.
:::

## What makes it hard

1. **There are three levels.** A company sits inside an industry, which sits inside a sector. All three sets of boxes must fit without leaving gaps.
2. **The area is fixed and the shape is not.** A box of 100 can measure 10 by 10 or 100 by 1. Both are correct and only one can be read.
3. **The colour has to cope with very different scales.** In a day a company moves 1%. In ten years, 400%.
4. **The text does not fit.** There are 240 names, and most boxes are smaller than a fingernail.

## Try it first

Draw a rectangle of 6 by 4 on paper. Share all of it out among seven boxes with areas 6, 6, 4, 3, 2, 2 and 1. Try not to let any of them become a strip. Write down the order in which you placed them and when you decided to start a new row.

<details>
<summary>Hint 1: which one goes first?</summary>

The largest. Small ones fit in any gap and large ones do not.

</details>

<details>
<summary>Hint 2: along which side does the first row go?</summary>

The shorter one. If you stack the boxes against the short side, they end up wider and less stretched.

</details>

<details>
<summary>Hint 3: when is a row closed?</summary>

Try adding the next box. If the most stretched box in the row improves, keep it. If it gets worse, take it out and start another row in the space that is left.

</details>

## Step 1: from price to return

The file has one row per company: its code, the sector and industry it belongs to, how much it is worth on the market today and its price on six dates.

<<datos>>

The return compares today's price with the one on each date. There are five horizons and the sum is the same, so it takes a single line. The weight is the company's share of total value.

<<retornos>>

The last line counts the missing data. Eight companies did not exist five years ago and 28 did not exist ten years ago. We do not throw them away. On the map they will be grey, because a box that disappears leaves a gap nobody can explain.

## Step 2: the sum before the drawing

A map with 240 boxes gives the impression that one has already understood. It pays to know the answer before looking.

<<cuenta>>

That day 134 of the 240 companies rose, and the average return was 0.19%. The index, however, fell 0.39%. There is no mistake. **The index is not the average of the companies, it is an average in which each one counts for what it is worth.** Ten companies add up to 30.9% of the total and took away 0.34 points. The other 230, all together, took away 0.05.

The return of the index is calculated with yesterday's value. For each company we find what it was worth before the move, add up and compare the two totals. Using today's weights is a common mistake, and a small one over a day. Over ten years it is enormous.

We already have a title, and it is one that a bar chart cannot show: *most companies rose and the index fell*.

## Step 3: sharing out a rectangle

This is the central piece. Shneiderman cut strips, first one way and then the other. It is easy to program and leaves boxes like threads. In 2000 Mark Bruls, Kees Huizing and Jarke van Wijk proposed the rule in the three hints, which looks for boxes that are nearly square.

<<cuadrar>>

The result is the exercise on paper. Each row has the position, width and height of one box. Compare it with your drawing. The first two, with area 6, were stacked on the left and measure 3 by 2.

The function `worst` measures how stretched the ugliest box in the row is. A square scores 1. A box of 10 by 1 scores 10. The rest of the code asks, before accepting one more box, whether that number goes down.

Is it worth all this work? Look at the technology sector shared out both ways.

<<tiras>>

[[tiras|The same 32 companies in strips and in nearly square boxes.]]

In figure {f:tiras} both halves show the same thing. On the left the first five compare well and the rest is a window blind. On the right the names fit. There is a cost: the boxes no longer share a baseline. As we saw in [chapter 2](#how-the-eye-reads), the eye is poor at comparing areas. This chart will not tell you whether a company weighs 1.5% or 1.6%.

## Step 4: boxes inside boxes

With the function written, the three levels come from one trick. We share the screen among the sectors. Then we take each sector's box and share it among its industries, with the same function. And once more, for the companies.

<<anidar>>

`nest` calls itself with one level fewer each time. It stops when there are no levels left. Before going down, it sets aside a strip at the top for the name: 22 points for the sector and 14 for the industry, as in the original.

That strip has an effect worth knowing. It takes area away from the companies, and more from those in small industries. This is why a box in Materials measures about 20% less than one in Technology with the same weight. That is the price of the names. It is why each box carries its number in writing, and size is left as a first impression.

## Step 5: colour

Green rises and red falls. What remains is how strong. The colour starts dark, almost like the background, and reaches full strength at a cap that depends on the horizon. For one day the cap is 3%. For ten years, 300%.

<<color>>

Without a cap, a single company rising 40% in a day would leave all the others the same shade. With the cap, everything beyond 3% looks the same, and the footnote has to say so.

Red and green are the worst possible pair for those who cannot tell them apart, about one man in twelve. We keep them here because they are the custom of the trade and because the map does not rely on them alone. Every box with room carries its return in writing, **with its sign**. In the exercises you will swap them for blue and orange.

## Step 6: making the letters fit

A fixed letter size does not work. If it is large, it spills out of the small boxes. If it is small, TEC1 looks like an ant in a stadium. The rule is that the letters grow with the box up to a maximum, and disappear when they could no longer be read.

<<letra>>

The first case reaches the maximum. The second does not fit and returns zero, which means *no name*. Leaving boxes silent is not a flaw. Anyone looking for a small company will look for it in the interactive version, and on paper an illegible name is only dirt.

## The chart, step by step

The drawing function goes through the boxes. It gives each one its colour, its name and its number, if they fit. The ink is light on dark shades and black on light ones, the idea from [chapter 12](#histogram-of-years).

<<dibujar>>

<<pasos>>

[[pasos|The four layers of the map.]]

The first three panels of figure {f:pasos} are the same function applied three times. The fourth adds the colour. If something goes wrong in your version, draw the layers separately and you will see which one broke.

## All together

First the map of weights, with one colour per sector. It is the one that explains how the market is made.

<<peso>>

[[peso|How much each company weighs, with one colour per sector.]]

Here the colour only separates sectors, which is why there can be eleven. Nobody has to go back and forth to a legend, because the name is written above each group.

Now the same boxes, in the same place, with the return of the day.

<<final>>

[[final|The one-day return of each company.]]

Figure {f:final} shows what we calculated in step 2. There are more green boxes than red ones and even so the map looks red, because the red is in the large ones. The reader sees the contradiction and its explanation in the same place. Bars with the average by sector would have shown one of the two.

Keeping the boxes still between one map and the next is a decision. If we sorted them by return, every day would be a new map to learn all over again.

## Your turn to touch it

The original lets you change the horizon, search for a company and zoom into a sector. So does this one. Go through the five horizons without taking your eyes off TEC1. Then tap the name of a sector to go inside.

<div class="mapa-vivo"></div>

## The green map

On paper you must choose one horizon, or show them all in small.

<<horizontes>>

[[horizontes|The same companies over four horizons.]]

In figure {f:horizontes} the map turns greener the further back it starts. Over one year 77% of the companies rise, and over ten, 94%. It can be read as a lesson in patience: those who wait, win. That reading is false, and the chart invites it.

**The map shows the companies that are here today.** Those that went bankrupt, shrank or left the index during these ten years have no box. The large ones are large precisely because they rose. If we took the picture from ten years ago and followed *those* companies, there would be much more red. This is called **survivorship bias**, and it appears in any chart that picks its characters at the end of the story.

The one-day map does not have this problem, because hardly anybody goes bankrupt between yesterday and today. The longer the horizon, the larger the warning should be.

## When not to use it

A map like this fills the whole screen and answers questions about the whole: where the weight is, where the movement is, whether they coincide. To know which sector rose most, eleven sorted bars answer better and faster. Following one company over time calls for a line. And with fewer than thirty items a list almost always wins.

## Your version

Look for something with parts inside parts and also a change: your country's budget by ministry and programme, your household spending by type and shop, exports by sector and product. The area is this year's amount and the colour, how much it changed. Do the sum in step 2 first. If the total and the majority say different things, you have a title.

## Before you hand it in

- [ ] Do the areas add up to the total, with no box left out?
- [ ] Do the boxes stay in place when the colour changes?
- [ ] Does it say at what value the colour reaches full strength?
- [ ] Is the sign written, for those who cannot tell red from green?
- [ ] Do companies without data appear in grey, and is it explained?
- [ ] Does the return of the total use the weights at the start and not at the end?
- [ ] If the horizon is long, did I warn that only the survivors are there?

With this the seven challenges come to an end. Seen from a distance, all seven were solved in the same way. None came out of a button. We asked a question, chose what to leave in the background, wrote a rule for what the program did not know how to do and checked the title with a sum. One last thing remains, which is getting the chart out of your computer. A chart made once is a picture. One that can be made again tomorrow, without errors and with permission, is published work.

## Exercises

1. Change the one-day cap from 3% to 1% and then to 10%.
    a. How many companies are at full colour in each case?
    b. Which of the three maps is the most frightening? Did any figure change?
2. Replace green and red with blue and orange. What is lost for a reader from finance? Who gains?
3. Draw the map with all the boxes the same size. What title would you write now?
4. Calculate the ten-year return of the index in two ways, with today's weights and with those of ten years ago. Explain the difference in one sentence.
5. Harder: write the version in strips and measure, with the function `worst`, how stretched the average box is under each method.

## Further reading

The paper by Bruls, Huizing and van Wijk is ten pages long and draws the example of the seven boxes step by step. The Observable history shows the road from the hard disk to the stock market.

- Bruls, M., Huizing, K. and van Wijk, J. J. (2000). [Squarified Treemaps](https://doi.org/10.1007/978-3-7091-6783-0_4). *Data Visualization 2000*. Springer.
- Observable. [The history of treemaps](https://observablehq.com/blog/treemaps-history).
- Wattenberg, M. [Map of the Market](https://bewitched.com/marketmap.html). The stock market map of 1998.

**Data.** Simulated for this book with a fixed seed. The script that generates them is [simular.py](https://github.com/sebabecerra/graficos-para-economistas/blob/main/datos/simular.py). The companies do not exist.

Full code: [ch17.R](code/ch17.R) and [ch17.py](code/ch17.py). Data: [market.csv](data/market.csv).
