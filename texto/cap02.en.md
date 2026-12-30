# How the eye reads {#how-the-eye-reads}

In the early 1980s, the statisticians William Cleveland and Robert McGill ran an experiment that anyone could repeat in a classroom. They took sets of five numbers and drew each one twice, once as a pie and once as bars. Then they showed them to 54 people and asked which of the five values was the largest, and what percentage of that value each of the others represented.

The numbers were the same in both versions, so a perfect reader would have given the same answers. People did not: they made much larger errors with the pies. The result was published in 1984 and changed the way this subject is discussed, because until then choosing between a pie and bars was a matter of taste. From then on there was evidence.

In the previous chapter we left a question open. We assumed that readers see in the bars the same thing we do. Now we are going to examine that assumption. A chart turns numbers into shapes, and whoever looks at it has to make the return journey, from the shape to the number. Some shapes allow an almost exact return, and others lose the figure along the way.

## Five banks and a pie

To judge a chart it helps to know the answer beforehand. That is why this chapter uses made-up data: five banks, from Bank 1 to Bank 5, with similar market shares.

<<datos>>

The differences are one or two points. It is the hard case and also the most common one, because in economics almost everything interesting happens in small differences: an interest rate that rises by a quarter of a point, unemployment that goes from 8.5 to 8.9%.

The shares add up to 100, they are parts of a total, and custom says that this is drawn as a pie.

<<primero>>

[[primero|Market share of five banks, as a pie.]]

Try to answer from figure {f:primero} which one is larger, Bank 1 or Bank 4. The difference is one point and the pie does not let you see it. To look for it you had to find a colour, go to the legend, come back to the pie, repeat the whole thing for the second bank and only then compare two angles that point in different directions. That is four jobs for one question, and at the end you are still in doubt.

The five colours did not help either. Colour is the most eye-catching tool we have, and here we spent it on repeating what the letter already said.

## A scale of precision

Cleveland and McGill also compared other forms, and with their results and what was known about perception they proposed an order, from most to least precise. In 2010, Jeffrey Heer and Michael Bostock repeated part of the work with online participants and found a very similar order. Table {t:rank} sums it up.

| Rank | How the number is shown | Where it appears |
|--:|:--|:--|
| 1 | Position on a common scale | Dots, lines |
| 2 | Length | Bars, stacked bars |
| 3 | Angle | Pies |
| 4 | Area | Bubbles, treemaps |
| 5 | Colour intensity | Heatmaps |

Table: (\#tab:c02rank) From the most precise reading to the least. Simplified version of Cleveland and McGill (1984).

The first row speaks of **position on a common scale**. It is what you do when you read a thermometer: you look at where the mark is, and all marks share the same ruler. The second speaks of **length**, which is what you compare when you put two pencils side by side. Bars that start from a common line offer both things at once, because it is enough to see where each one ends. In a stacked bar only the bottom segment keeps that advantage. The others float, and you have to judge their length with nothing to rest it on.

Further down, reading becomes approximate. We notice that one circle is larger than another, but struggle to say whether it is twice or three times as large. Something similar happens with shades of a colour: we see that one is darker, and that is all.

The order does not forbid any form. A heatmap is good for finding a hot spot among 300 cells, and 300 bars cannot do that. What follows from the table is a priority: **the most important data go into the most precise form we can give them**, and the less precise forms are left for what is secondary.

You do not have to take it on trust. Below is a short version of the experiment. You will see two shapes, nine times, and you will have to estimate what percentage of the large one the small one represents. At the end you get your error for each type.

<div class="ojo-vivo"></div>

If your error with circles was larger than with bars, the same happened to you as to most people. If not, that is not strange either, because nine answers are few and chance weighs a lot. Exercise 3 comes back to this.

## Why we believe in length

In [chapter 1](#a-chart-is-an-argument) we saw that cutting the axis of a bar chart deceives even when the numbers are written correctly. Now we can say why. A bar communicates through its length, and length is perceived at a glance. The axis label has to be read, and it is read later, if at all. By then the impression has already formed.

It is easy to see with the banks, because the cut looks harmless. Someone wants the differences to be noticed, so they make the axis start at 16.

<<cortado>>

[[cortado|The same five shares, with the axis cut and from zero.]]

In the left-hand panel of figure {f:cortado}, Bank 2's bar is seven times as long as Bank 3's. In the data Bank 2 is just 1.35 times as large, as the right-hand panel shows. The first tells of one dominant bank and one that has almost vanished. The second, of five banks of similar size. A regulator who received one or the other would make different decisions.

This gives us one of the few rules without exceptions in this book: bars start at zero. The rule does not extend to every chart. A line and a dot communicate through position rather than length, so they can use another range if the scale is clear. In fact, sometimes they should. Inflation that moves between 3 and 5%, drawn from zero, can look flat just when something is going on.

::: {.aviso}
**If it is a bar, from zero. If it is a line, use judgement.** When a series does not start at zero, ask yourself whether the range you chose exaggerates a normal movement or hides an important one, and label the scale so that readers can ask themselves too.
:::

## The three jobs of colour

Colour comes last on the scale when it is used to measure, and yet it is the first thing we see. That is why we have to decide what it is there for. It almost always does one of three jobs, and each calls for a different palette.

The first is **telling categories apart**, such as banks or countries. Here we want different hues, none of which looks greater than another, and few of them. Beyond five or six, readers stop remembering which was which. The second is **showing a magnitude**, for example the unemployment rate in each region. Then a single hue that goes from light to dark works best, because its order is understood without a legend. The third is **showing a deviation**, such as being above or below the inflation target. For that we use two hues that move away from a neutral centre.

The best-known mistake is to use the colours of the rainbow for a magnitude. For years it was the default in many programs, and it still turns up in maps and heatmaps. To understand what is wrong with it we need a tool: a function that takes a colour and tells us how it looks when printed in grey, and another that does the same for a person with colour blindness.

<<colores>>

The last line tries the function on a red and a green. For many people they are two opposite colours. For someone who does not see green well, they end up as two almost identical shades of brown. We will come back to this in a moment.

First, the rainbow. The four panels of figure {f:mapa} show the same surface, which rises gently from the corners towards the centre. Think of a hill seen from above.

<<mapa>>

[[mapa|A smooth surface, with a rainbow and with a single hue, in colour and in grey.]]

In the rainbow, rings appear, as if the hill had steps. It has none. The eye sees an edge where the colour changes its name, from light blue to yellow or from yellow to red, even though the number has changed very little. In grey it is worse still: the centre, which is the maximum, turns out as dark as the corners, which are the minimum. Someone who prints the report in black and white will read a hill as if it were a crater.

With a single hue, darker means more, on screen and on paper. In practice this is a useful test for any figure: turn it to grey and see whether the message survives.

## So that everyone can see it

About 8% of men and 0.4% of women of European descent have difficulty telling red from green (Birch, 2012). The proportion changes in other populations, but the problem exists there too. In a room with 25 men, you should expect one or two. If you present to a committee, it is likely that someone there does not see your colours the way you do, and does not say so.

<<daltonismo>>

[[daltonismo|Two series, in two pairs of colours, seen with and without simulated deuteranopia.]]

The bottom row of figure {f:daltonismo} simulates **deuteranopia**, the absence of the cones that are sensitive to green. With red and green there is no way of knowing which series rises and which falls. With blue and orange they can still be told apart, and that is why those two colours appear throughout this book. The simulation is approximate. It helps to detect problems, not to know what another person feels.

Even so, changing the pair of colours is only half the solution. The other half, and the better one, is not to depend on colour. If the name of each series is written next to its line, the chart works for everyone, and we also save ourselves the legend, which forced readers to go back and forth.

## Back to the banks

We can now judge the pie with something more than an opinion. We draw the five shares in four ways, in a single colour and always from Bank 1 to Bank 5, so that the order gives no hints.

<<final>>

[[final|The same five numbers, read through angle, area, colour and length.]]

Look for the second-largest bank in each panel of figure {f:final}. In the bars it takes you an instant: it is Bank 4. In the pie, the circles and the colours you have to go comparing in pairs, and perhaps you are still not sure. The figures are identical in all four. The only thing that changed is the return journey.

Should pies be banned? No. They work with two or three very different parts, such as 75 and 25%, when what matters is the idea of a total being shared out. Bubbles also have their moment, when size goes along with two other variables, and we will use them that way in [chapter 8](#relationships). What we should not do is ask them to show differences of one point.

Adding a decorative third dimension does not help either. Perspective enlarges what is in front and shrinks what is behind. In other words, it alters precisely the lengths and angles that readers need to compare.

## Before you hand it in

To the list from chapter 1 we add the questions from this one:

- [ ] Are the most important data in position or in length?
- [ ] Do all bars start at zero?
- [ ] If I used areas, is the number proportional to the area and not to the radius?
- [ ] Does the palette match the job: categories, magnitude or deviation?
- [ ] Can it be understood in grey?
- [ ] Can it be understood without telling red from green?
- [ ] Are the names next to the data, and not in a distant legend?

We know which forms are easy to read. We still have to decide which one to use. Bars won in this chapter because the question was which one is larger, but not every question is that one. What do we do if we want to know how something changed, or how it is spread among people? The next chapter takes a single subject, the income gap between women and men, and asks it five different questions.

## Exercises

1. Take a chart of your own, or one from a report, and turn it to grey with the function from this chapter.
    a. What can no longer be understood?
    b. Fix it without adding new colours.
    c. Is the fixed version also better in colour? Why?
2. Find a pie with five or more parts in a report.
    a. Draw it with sorted bars. What difference appears that could not be seen before?
    b. Was anything lost by giving up the pie? How would you bring it back?
3. Take the chapter's test three times and write down your error for each type of shape. Ask two other people to do it too.
    a. Does Cleveland and McGill's order hold?
    b. Cleveland and McGill worked with dozens of people. Why are your nine answers not enough?
4. Draw inflation that moves between 3 and 5% over two years, with the axis from zero and with the axis between 2 and 6.
    a. Which would you use if the target is 3%?
    b. What would you write in the note so that nobody accuses you of exaggerating?

## Further reading

Cleveland and McGill's original article (1984) is easy to read and worth it for the way the experiment is set up. Heer and Bostock (2010) show that it can be repeated online at low cost. Borland and Taylor (2007) gather the arguments against the rainbow in four pages, useful if you need to convince someone.

- Birch, J. (2012). [Worldwide prevalence of red-green color deficiency](https://doi.org/10.1364/josaa.29.000313). *Journal of the Optical Society of America A*.
- Borland, D. and Taylor, R. M. (2007). [Rainbow Color Map (Still) Considered Harmful](https://doi.org/10.1109/mcg.2007.323435). *IEEE Computer Graphics and Applications*.
- Cleveland, W. S. and McGill, R. (1984). [Graphical Perception: Theory, Experimentation, and Application to the Development of Graphical Methods](https://doi.org/10.1080/01621459.1984.10478080). *Journal of the American Statistical Association*.
- Heer, J. and Bostock, M. (2010). [Crowdsourcing graphical perception](https://doi.org/10.1145/1753326.1753357). *CHI 2010*.
- Machado, G. M., Oliveira, M. M. and Fernandes, L. A. F. (2009). [A Physiologically-based Model for Simulation of Color Vision Deficiency](https://doi.org/10.1109/tvcg.2009.113). *IEEE Transactions on Visualization and Computer Graphics*. The deuteranopia matrix comes from here.

**Data.** The banks' market shares and the example series are made up. The design of the 1984 experiment is also summarised in these [slides from Cornell University](https://info3312.infosci.cornell.edu/slides/04-graphical-perception.html).

Full code: [ch02.R](code/ch02.R) and [ch02.py](code/ch02.py).
