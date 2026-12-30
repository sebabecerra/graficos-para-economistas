# The challenge of the curve that flips {#yield-curve}

On 14 August 2019 the Dow Jones index fell 800 points, its largest drop of the year so far. Two weeks earlier the Federal Reserve had cut interest rates, a measure that usually cheers the stock market. What frightened the market was two lines crossing. For a moment, lending to the United States government for ten years paid less than lending to it for two, something that had not happened since 2007.

The normal thing is the opposite. People who lend their money for longer usually ask for more. If you draw the interest rate against the length of the loan you get a line that slopes up, and it is called the **yield curve**. In the 1980s Campbell Harvey showed in his doctoral thesis that in the United States this curve turned upside down before recessions. Ever since, there have been people who look at it every morning.

[[final|Three curves, what each one expects of the future, and twenty years in a single map.]]

Figure {f:final} comes from one of the author's projects, a [terminal that estimates yield curves in the browser](https://sebabecerra.github.io/yield_curve/). It reads from top to bottom. First three moments, then what each one says about the future, and finally the whole history. The challenge is to get there starting from a table with nine columns.

::: {.aviso}
**These data are simulated.** They are 240 months of an invented country, with rates whose size and noise resemble real ones. We built them by adding three slow movements and a random error at each maturity. That is why the model in this chapter fits so well. With real data it fits a little worse.
:::

## What makes it hard

1. **There are few points and we want a curve.** The market shows nine maturities, and someone will ask about the seven-year rate.
2. **The axis deceives.** Between 1 and 3 months there are two months. Between 5 and 10 years there are sixty. In the table they are neighbouring columns.
3. **Joining the dots is not enough.** Two curves that look the same can expect very different futures.
4. **The curve moves.** There is a new one every month, and two hundred and forty lines on top of each other cannot be read.

## Try it first

Look at figure {f:final} again. How would you run a line through those points without deciding every stretch by hand? And how would you show twenty years without making a film?

<details>
<summary>Hint 1: how many different shapes do you see?</summary>

A curve can be higher or lower, more or less steep, and it can have a hump in the middle. Those three things describe almost everything it does.

</details>

<details>
<summary>Hint 2: how does that become a calculation?</summary>

If each shape is a fixed function of maturity, the curve is a sum of three columns with different weights. Finding the weights is a regression with nine data points.

</details>

<details>
<summary>Hint 3: and the twenty years?</summary>

A curve seen from above, with colour in place of height, takes up a very thin strip. Two hundred and forty of them fit side by side.

</details>

## Nine lines that tell the same story

Each row is a month and each column a maturity, in months. Let us look at the three moments in the final chart.

<<datos>>

Today, in month 240, lending for 1 month pays 4.34% and for 10 years 5.60%. In month 209 it was the other way round, 9.05 against 5.41%.

The first impulse is to draw the nine columns over time.

<<crudo>>

[[crudo|The nine rates month by month.]]

Figure {f:crudo} shows that the rates rise and fall together, and one suspects that the order of the colours sometimes changes. That change of order is the news, and readers have to discover it among nine lines. The trouble is that the question is about maturity, and maturity ended up hidden in the legend. It has to go on the axis.

## Maturity is a number

We take a single month, the 170th, and put maturity on the horizontal axis. There are two ways.

<<eje>>

[[eje|The same nine figures with two axes.]]

On the left of figure {f:eje}, the program received the maturities as labels and placed them at equal distances. The curve looks almost like a straight line. On the right they are where they belong, and we see that the rate rises quickly at first and then flattens. That is the true shape. Spreadsheets do the first without warning when you ask for a line chart.

A large gap remains between 60 and 120 months. The straight line that crosses it is an assumption, and we did not make it. The program did.

## Three pieces

In 1987 Charles Nelson and Andrew Siegel proposed a way of filling the gaps with very little. Every curve is the sum of three pieces, each with its weight:

$$y(\tau) = \beta_1 + \beta_2 \, \frac{1 - e^{-\lambda \tau}}{\lambda \tau} + \beta_3 \left( \frac{1 - e^{-\lambda \tau}}{\lambda \tau} - e^{-\lambda \tau} \right)$$

Here $\tau$ is the maturity in months, $y(\tau)$ the rate at that maturity and $\lambda$ a number that decides where the hump goes. The formula is more frightening than the drawing.

<<cargas>>

<<piezas>>

[[piezas|The three pieces of the model.]]

In figure {f:piezas}, the first piece is worth the same at every maturity. If it grows, the whole curve goes up, and so it is called the **level**. The second weighs a lot at short maturities and almost nothing at long ones, so it tilts the curve. It is the **slope**. The third weighs most in the middle and makes the hump. It is the **curvature**.

The value $\lambda = 0.0609$ comes from Diebold and Li, who chose it so that the hump falls at 30 months. We could estimate it every month. Keeping it fixed means that the pieces are always the same and the three weights can be compared between dates.

With the pieces fixed, finding the weights is an ordinary regression.

<<ajuste>>

Each month of nine figures has been summed up in three numbers. The slope has a confusing sign: it is **negative when the curve goes up**, because it subtracts at the short maturities. In month 209 it is 3.72, positive, and the curve is inverted. The typical error is 0.05 points, and the worst of the 2,160 figures is off by 0.23.

## Why not go through every point?

An error of zero sounds better than one of 0.05. There is a tool for that, the **cubic spline**, which joins the points with smooth curves and misses none. The original terminal offers both. To choose, we have to ask each curve what it expects of the future.

If a one-year loan pays 4% and a two-year loan pays 5%, the second year has to pay about 6% for the sums to work. Nobody signed that 6%, but it is inside the other two rates. It is called a **forward rate**, and it can be calculated for any moment ahead.

<<forward>>

[[forward|The same information fitted in two ways.]]

In the left-hand panel of figure {f:forward} the two curves almost cover each other. In the right-hand one they seem to belong to different countries. According to the spline, the rate rises to 6.1% in less than four years, drops to 5.1% at five and ends at 7.1%. There is no story behind that swing. It is the noise in each point, which the forward multiplies because it depends on the steepness of the curve and not on its height.

Nelson and Siegel miss each point by a little and in exchange tell a believable future. **To go through every point is to obey the error as well.** The lesson holds for any smooth line you draw over noisy data.

## Checking the title

Before drawing the final chart we need to know what it says. We subtract the 1-month rate from the 10-year rate and count the months in a row in which the result is negative.

<<titulo>>

There were two episodes, one of 25 months and another of 37, which ended in month 225. The worst moment was month 209, with a gap of 3.64 points. Today the gap is 1.26 in favour of the long maturity. The title comes from there, and it uses the observed rate, not the model's.

## All together

<<final>>

The colours do a single job throughout the figure. Amber is today, white is the inverted curve and blue the steep one. The same three marks appear on the map, and readers can place each curve in its month without reading a legend.

The map is the curve seen from above. Each column is a month, height is maturity and lightness is the rate. A single hue from dark to light is enough, because the rate is a magnitude, as we saw in [chapter 2](#how-the-eye-reads). A normal column gets lighter towards the top. In the two episodes the opposite happens, and the glow gathers at the bottom. The white strip confirms it for anyone who does not notice.

Do not expect to read an exact rate on the map. The panels above are there for that. The map answers how many times it happened, how long it lasted and whether today looks like anything before.

## The film

The original project also has an animation with every date. On paper it cannot be done, and on a screen it is useful for one very specific thing, which is to see *how* the curve flips. Move the control or play the film from month 176.

<div class="curva-viva"></div>

Notice which end moves more. The long maturity moves much less. The short one goes up and down as if the curve were a ruler held at its tip. The curve does not flip because long rates fall, but because short ones rise until they pass them. The faint lines are the previous twelve months.

## Does this announce a recession?

In our invented country, no. We gave it no recessions, and an inverted curve announces nothing.

In the real world the relationship exists and has been studied at length for the United States. Even so, the chart does not show it. After that August of 2019 there was a recession, which began in February 2020 and was brought by a pandemic. Does it count as a hit? It depends on whom you ask, and the chart cannot decide.

What you can write underneath is what the curve contains. In month 209 forward rates went down from almost 9% to about 5% in two years. That says that those who lent at long maturities accepted rates much lower than that day's. One part is what they expect, and another is what they charge for the risk of waiting. Separating them takes another model.

## Your version

The United States Treasury publishes its curve every day, and its data are public. Download a year, fit the three pieces and choose three dates. Before drawing, write down what you expect to find in each. If you prefer another subject, look for a measure that depends on a number and changes over time: wages by age, electricity use by hour, the price of a car by its years of use. They are all curves that move.

## Before you hand it in

- [ ] Is maturity on the axis as a number, with its true distances?
- [ ] Can the observed data be seen as well as the model's line?
- [ ] Did I say which model it is and how wrong it is?
- [ ] Did I look at the forward rate before trusting a smooth curve?
- [ ] Does the map use a single hue, and can each highlighted date be found in it?
- [ ] Does the title come from observed data, and can it be counted?
- [ ] Did I avoid announcing a recession that the chart does not show?
- [ ] Does it say that the data are simulated?

With this the six challenges come to an end. Seen from a distance, all six were solved in the same way. None came out of a button. We asked a question, chose what to leave in the background, wrote a rule for what the program did not know how to do and checked the title with a calculation. The last thing remains, which is getting the chart out of your computer. A chart made once is an image. One that can be made again tomorrow, without errors and with permission, is published work.

## Exercises

1. Repeat the fit with $\lambda = 0.03$ and with $\lambda = 0.12$.
    a. At what maturity does the hump fall in each case?
    b. Does the typical error change? And today's forward rate?
2. Remove the 120-month figure and fit month 240 again with both methods. What 10-year rate does each one predict?
3. Draw the three weights over time instead of the nine rates.
    a. Can the two episodes be seen?
    b. To whom would you show this chart, and to whom the one in the chapter?
4. Change the vertical axis of the map to a logarithmic scale. Which maturities gain space, and which part of the story can be seen better?
5. Harder: add Svensson's fourth piece, another hump with its own $\lambda$. How much does the error fall, and what happens to the forward rate?

## Further reading

The article by Diebold and Li explains why the three pieces can be read as level, slope and curvature, and uses them for forecasting. The one by Alfaro, Becerra and Sagner applies the same model to Chile.

- Alfaro, R., Becerra, S. and Sagner, A. (2011). [Estimación de la estructura de tasas nominales de Chile: aplicación del modelo dinámico Nelson-Siegel](https://ideas.repec.org/a/chb/bcchec/v14y2011i3p57-74.html). *Economía Chilena*, 14(3), 57–74.
- Diebold, F. X. and Li, C. (2006). [Forecasting the term structure of government bond yields](https://www.nber.org/papers/w10048). *Journal of Econometrics*, 130(2), 337–364.
- Estrella, A. and Mishkin, F. S. (1998). [Predicting U.S. Recessions: Financial Variables as Leading Indicators](https://doi.org/10.1162/003465398557320). *The Review of Economics and Statistics*, 80(1).
- Nelson, C. R. and Siegel, A. F. (1987). [Parsimonious Modeling of Yield Curves](https://doi.org/10.1086/296409). *The Journal of Business*, 60(4).

**Sources for the story.** The fall of 14 August 2019: [PBS NewsHour](https://www.pbs.org/newshour/economy/dow-slumps-800-points-as-bond-yield-spooks-investors). Harvey's thesis: [NPR](https://www.npr.org/sections/money/2018/08/09/637226188/the-og-yield-curve-whisperer).

**Data.** Simulated for this book with a fixed seed, with the script `simular.py`. They do not describe Chile or any other country.

Full code: [ch16.R](code/ch16.R) and [ch16.py](code/ch16.py). Data: [yields.csv](data/yields.csv).
