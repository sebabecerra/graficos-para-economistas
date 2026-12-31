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

## One more piece

In 1994 Lars Svensson added a fourth piece, another hump with its own $\lambda$. It helps when the curve bends twice, and several central banks use it. The original terminal sets it at $\lambda_2 = 0.2$, very close to the start.

<<svensson>>

The typical error falls from 0.046 to 0.041. Is it better, then? With more pieces the error always falls, so that number cannot answer. We need a harder test: hide one maturity, fit with the other eight, and see how far off the model is at the one it did not see.

<<prueba>>

[[prueba|The error at the points each method saw and at the one it did not.]]

In figure {f:prueba} the lines cross. The spline never misses what it already knows and is the worst when it has to guess. Svensson beats Nelson-Siegel on the points it saw and loses by a little on the ones it did not. These data were made with three pieces, and the fourth spends its time chasing noise. With other data the result may differ, and the test is the same.

## A model with a memory

So far each month is fitted on its own, as if the previous one did not exist. But if the curvature was −1.5 last month, it is odd for it to be 2 today. A jump like that is probably noise.

The first step is to measure the memory. For each weight we ask how much of one month's value carries over to the next. It is another regression, of each month on the previous one.

<<memoria>>

The first group of numbers is the memory. The slope keeps 99% from one month to the next and the curvature 85%. The second is how much each weight moves by surprise in a month. The third is the noise in each maturity.

With that we can build a **Kalman filter**. The name comes from Rudolf Kalman, who published it in 1960, and the idea is what any sensible person does with a piece of news. They expect something, look at the data, measure the surprise and correct their opinion only in part. They correct more if the data are reliable and less if they tend to be noisy.

<<kalman>>

The first four steps go forward, month by month. The fifth goes back, because what we learned in March helps us understand February. The result is the same three weights, only calmer.

<<factores>>

[[factores|The three weights, with one regression per month and with a memory.]]

In figure {f:factores} the level and the slope barely change. The curvature, which was the most nervous one, used to move 0.54 points a month and now moves 0.41. We did not lose the big turns. We lost some of the trembling.

## What about next year?

Memory also works forwards. If we know how much each weight keeps from one month to the next, we repeat it twelve times and build the curve with the weights that come out. Doubt grows at every step, and we can keep track of it.

<<proyeccion>>

<<abanico>>

[[abanico|Two rates and what the model expects from them.]]

The central line in figure {f:abanico} is boring. It goes from 4.32 to 4.22%. The important part is the band, which runs from 2.59 to 5.85%. The ten-year rate has a narrower band, from 4.41 to 6.42%, because it depends almost entirely on the level. The one-month rate adds up the surprises in the level and those in the slope. Anyone who shows only the line is hiding what the model really knows, which is little. We saw this with inflation in [chapter 10](#inflation-fan).

## The terminal

We now have every piece of the original project: the model, the forward rate, the filter, the comparison between dates and the projection. All that is left is to put them together.

<<terminal>>

[[lado|On the left, the original terminal fed with this chapter's simulated data. On the right, the one this code produces.]]

[[terminal|Today against a year ago, and what comes next.]]

For figure {f:lado} to compare like with like, we loaded our 240 months into the terminal, gave them dates and projected one month at a time. We also had to write $\lambda$ differently. The terminal measures maturities in years, and 0.0609 per month is 0.7308 per year. **A parameter without its unit is half a piece of information.** With the wrong number the program gives no warning, and draws a smooth, false curve.

In figure {f:terminal} both rows use the same scale. You can see that over a year short rates fell and long ones rose a little, and that the projection expects almost the same curve, slightly lower.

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

The original project can be moved. You choose the date, the model and what to compare with, and there is an animation with every month. On paper we keep figure {f:terminal}. On a screen you can drive your own.

The animation is useful for one very specific thing, which is to see *how* the curve flips. Play the film from month 176.

<div class="curva-viva"></div>

Notice which end moves more. The long maturity moves much less. The short one goes up and down as if the curve were a ruler held at its tip. The curve does not flip because long rates fall, but because short ones rise until they pass them. The faint lines are the previous twelve months. Then stop at 209, switch the model to spline and look only at the panel on the right.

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
- [ ] Did I test the model on data it had not seen?
- [ ] If I projected, is the band visible and not just the line?
- [ ] Does every parameter have its unit?
- [ ] Does the map use a single hue, and can each highlighted date be found in it?
- [ ] Does the title come from observed data, and can it be counted?
- [ ] Did I avoid announcing a recession that the chart does not show?
- [ ] Does it say that the data are simulated?

Until now time was in almost every challenge. The last one puts it aside. It is a whole stock market seen on a single day, with hundreds of companies that fit on one screen because each takes up exactly what it weighs.

## Exercises

1. Repeat the fit with $\lambda = 0.03$ and with $\lambda = 0.12$.
    a. At what maturity does the hump fall in each case?
    b. Does the typical error change? And today's forward rate?
2. Remove the 120-month figure and fit month 240 again with both methods. What 10-year rate does each one predict?
3. Draw the three weights over time instead of the nine rates.
    a. Can the two episodes be seen?
    b. To whom would you show this chart, and to whom the one in the chapter?
4. Change the vertical axis of the map to a logarithmic scale. Which maturities gain space, and which part of the story can be seen better?
5. Try Svensson with other values of $\lambda_2$, from 0.01 to 0.5.
    a. Does any of them beat Nelson-Siegel at the hidden point?
    b. With 0.01, look at the four weights in month 240. Can they still be read as level and slope?
6. Harder: project twelve months ahead from month 200 and compare with what happened. Did the 1-month rate stay inside the band? Repeat from other months and count how often it does.

## Further reading

The article by Diebold and Li explains why the three pieces can be read as level, slope and curvature, and uses them for forecasting. The one by Diebold, Rudebusch and Aruoba adds the Kalman filter. The one by Alfaro, Becerra and Sagner applies the same model to Chile.

- Alfaro, R., Becerra, S. and Sagner, A. (2011). [Estimación de la estructura de tasas nominales de Chile: aplicación del modelo dinámico Nelson-Siegel](https://ideas.repec.org/a/chb/bcchec/v14y2011i3p57-74.html). *Economía Chilena*, 14(3), 57–74.
- Diebold, F. X. and Li, C. (2006). [Forecasting the term structure of government bond yields](https://www.nber.org/papers/w10048). *Journal of Econometrics*, 130(2), 337–364.
- Diebold, F. X., Rudebusch, G. D. and Aruoba, S. B. (2006). [The macroeconomy and the yield curve: a dynamic latent factor approach](https://www.nber.org/papers/w10616). *Journal of Econometrics*, 131(1-2), 309–338.
- Estrella, A. and Mishkin, F. S. (1998). [Predicting U.S. Recessions: Financial Variables as Leading Indicators](https://doi.org/10.1162/003465398557320). *The Review of Economics and Statistics*, 80(1).
- Nelson, C. R. and Siegel, A. F. (1987). [Parsimonious Modeling of Yield Curves](https://doi.org/10.1086/296409). *The Journal of Business*, 60(4).
- Svensson, L. E. O. (1994). [Estimating and Interpreting Forward Interest Rates: Sweden 1992-1994](https://www.nber.org/papers/w4871). NBER Working Paper 4871.

**Sources for the story.** The fall of 14 August 2019: [PBS NewsHour](https://www.pbs.org/newshour/economy/dow-slumps-800-points-as-bond-yield-spooks-investors). Harvey's thesis: [NPR](https://www.npr.org/sections/money/2018/08/09/637226188/the-og-yield-curve-whisperer).

**Data.** Simulated for this book with a fixed seed, with the script `simular.py`. They do not describe Chile or any other country.

Full code: [ch16.R](code/ch16.R) and [ch16.py](code/ch16.py). Data: [yields.csv](data/yields.csv).
