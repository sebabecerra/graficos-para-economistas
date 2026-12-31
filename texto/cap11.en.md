# The oil funnel challenge {#oil-funnel}

Start at the end. This is the chart you are going to make.

[[final|Crude oil passing through Hormuz, from the countries that sell it to the ones that buy it.]]

The shape takes one second to understand. Some countries sell, some countries buy, and between them is a narrow door that everything must pass through. The width of each ribbon says how much. No function in ggplot2 or matplotlib draws it, and you will not find a `geom_funnel` for it anywhere.

The idea that the width of a line can be a quantity has a history. Charles Minard used it in his maps of freight in the middle of the nineteenth century. In 1898 an Irish engineer, Captain Matthew Sankey, drew the heat of a steam engine this way: a river that enters the boiler wide and loses a branch at every point of waste. His surname stuck to the whole family, the **Sankey diagrams**. Ours is a relative with a throat in the middle.

In earlier chapters we improved charts that the software already knew how to make. In this part of the book the deal changes. Each chapter shows a finished chart, the kind that makes people ask *how do you make that?*, and challenges you to build it. All of them come from real projects. The original of this one is [online](https://sebabecerra.github.io/oil-price/exports/), written in another language. The shape is the same, and here we use data for the first half of 2025.

## What makes it hard

Look at figure {f:final} as if you had to dictate it to someone over the phone. Four problems appear.

1. **The quantity has to be in the width twice.** Each ribbon starts wide at the top and ends narrow at the throat. The proportions must be the same at both ends, or the chart lies.
2. **The edges are curves.** With straight lines it looks like a broken star.
3. **Top and bottom have to match.** The throat is the same width on both sides, because everything that goes in comes out.
4. **There are fifteen names and little room.** The ribbons for Qatar and "Other" are narrower than their own labels.

Notice that only the second is a drawing problem. The rest are arithmetic, and they are solved before you open the chart.

## Try it first

Take a sheet of paper and draw a single ribbon. Mark the points you would need for a computer to repeat it. Then open the hints one at a time, only if you get stuck.

<details>
<summary>Hint 1: what is a ribbon to a computer?</summary>

A polygon. A list of points that goes down the left edge and back up the right one. `geom_polygon()` in R and `ax.fill()` in Python fill any list of points.

</details>

<details>
<summary>Hint 2: where does each ribbon start?</summary>

Where the previous one ended, plus a gap. It is a running total. You need it twice, once for the wide edge and once for the throat, where the gap is zero.

</details>

<details>
<summary>Hint 3: where does the curve come from?</summary>

From four points: the start, the end, and two that pull on the line without touching it. It is what you do in a drawing program when you drag the handles of a curve. It is called a **Bézier curve** and takes two lines of code.

</details>

## First, make the numbers match

The EIA publishes the origin and destination of crude oil for six maritime chokepoints. We start with one.

<<datos>>

Origins add up to 14.73 million barrels a day and destinations to 14.76. The gap is rounding in the source, and from here on we say 14.7. This is the first test and it is not a formality, because a funnel with two truly different totals cannot be drawn.

One detail matters. In [chapter 9](#interactivity) we said that 20.9 million barrels passed through Hormuz. That figure included petrol, diesel and other products. This one counts only crude oil and condensate, which is what can be tracked from country to country.

## The piece that shares out the width

The next function takes quantities and returns where each one starts and ends. The quantities share whatever is left after taking out the gaps. We use it twice: 720 units wide with gaps of 18 for the outer edge, and 302 units with no gaps for the throat. The units are arbitrary and only the proportion matters.

<<repartir>>

The first row is the left edge of each ribbon and the second is the right edge. At the throat, each ribbon starts exactly where the previous one ended. At the top they are apart. That solves problems 1 and 3 before drawing anything.

## The piece that bends

A Bézier curve mixes four points with weights that change as `t` moves from 0 to 1. At the beginning the first point rules, and at the end the last one does. The two in the middle pull.

<<bezier>>

A ribbon is two curves, one for each edge, and the second is walked backwards to close the shape. Compare it with what you would get by joining the same points with straight lines.

<<curva>>

[[curva|The same ribbon with straight edges and with Bézier curves. The yellow dots are the four points that define the left edge.]]

The trick is in points 2 and 3 of figure {f:curva}. Point 2 sits right below point 1, and point 3 right above point 4, so the curve leaves vertically and arrives vertically. That is why the ribbon seems to flow, and why the ribbons above and below continue each other across the throat.

Change the values 0.42 and 0.74 and see what happens. If both get close to 0.5 the curve becomes abrupt. There is no correct value. You have to try.

## The piece that arranges the names

The fourth problem remains. If each name is centred on its ribbon, the ones on the right pile up. We move them as little as possible: when two neighbours are too close, each gives up half of the missing distance, and we repeat until nobody collides.

<<separar>>

It is a modest solution and it works for many charts, such as names at the end of several lines. In [chapter 14](#fund-network) the same idea returns, pushing apart what is too close, applied to hundreds of points at once.

## The whole funnel

Now we draw. The function goes through both sides. For each one it shares out the widths, draws the ribbons and writes the names. Destinations are the same as origins, turned upside down.

<<embudo>>

With the function ready, the chart from the beginning takes a few lines. Half of them go to the title, the subtitle and the source.

<<final>>

The title is a sum that readers should not have to do. China, India, South Korea, Japan and the rest of Asia and Oceania buy 13.2 of the 14.7 million, or 89%. Green and red separate the two sides and nothing else, and for anyone who cannot tell them apart, the words "origin" and "destination" are there too.

[[lado|On the left, the original chart. On the right, the one this code produces.]]

Put them side by side. The shape is the same. The numbers change slightly because the original uses the first quarter of 2025 and here we have the half-year. We also changed three things on purpose: the order, from largest to smallest so that it is clear who dominates; the title, which states the conclusion; and the names of the narrow ribbons, which touch in the original and here go through `spread`.

## The next level: six funnels

This is where writing functions pays off. The [original](https://sebabecerra.github.io/oil-price/chokepoints/) has a menu to choose the chokepoint. On a printed page we show them all together, and it is enough to call the same function six times.

<<todos>>

[[todos|Origin and destination of crude oil at six maritime chokepoints.]]

Six funnels together say something that one could not. Half of the crude crossing the Danish Straits is Russian, and the main destination of what passes there is India, on the other side of the world. In the Turkish Straits the leader is Kazakhstan, a country with no access to the ocean.

Six panels meant giving something up. Only ribbons of 8% or more carry a name, and the subtitle says so. The version you can touch does not have that limit.

<div class="embudo-vivo"></div>

## What this chart does not say

Choose "Sum of all chokepoints" in the menu. You get a beautiful funnel, and it is a trap.

It shows each chokepoint's share of the total of the eight that the EIA follows. The problem is that this total does not exist. A barrel leaving the Persian Gulf for China crosses Hormuz *and* Malacca, and it is counted twice there. The percentages add up to 100 and still are not parts of the world's oil. In chapter 9 we ruled out the treemap for this very reason.

The rule works for every flow chart: **width only means something if the ribbons can be added up**. In Hormuz they can, because each barrel has one origin and one destination. Between chokepoints they cannot.

There is a second limit, and it is subtler. The funnel says how much leaves Iraq and how much reaches China. It does not say how much of Iraq's crude goes to China. For that you would have to cross the two sides, and the source does not publish it in this format. If someone asks, the honest answer is "this chart cannot tell you".

## Your version

The challenge ends when you make one with other data. Anything will do that comes from several places, passes through one point and goes out to others: a government's income and spending, your salary and where it goes, a university's funding. Before drawing, check that both sides add up to the same number. If they do not, a ribbon is missing, and it is usually the most interesting one. In government accounts it is called the deficit.

## Before you hand it in

- [ ] Can the ribbons be added up, or is something counted twice?
- [ ] Do both sides give the same total, and is that total written down?
- [ ] Is each ribbon's width proportional at both ends?
- [ ] Can every name be read, or does the chart say which are missing?
- [ ] Is it clear without telling green from red?
- [ ] Does the title say something the reader would otherwise have had to add up?

This chapter's figure had fifteen ribbons to share out. The next one has a century and a half of years, one by one, and each of them wants its name to be read.

## Exercises

1. Change the order of the countries from largest to smallest to alphabetical.
    a. What is lost? Is anything gained?
    b. The original uses alphabetical order. Which reader would prefer it?
2. Draw the funnel for the Turkish Straits with the `funnel` function and give it a title that states a conclusion.
3. Show the same Hormuz data with two bar charts, origins and destinations.
    a. In which one is it easier to compare Iran and Kuwait? Remember [chapter 2](#how-the-eye-reads).
    b. What does the funnel say that the bars do not? When would you choose each?
4. Harder: give the ribbons of Asian countries their own shade and turn the rest grey. Does the title come across faster?

## Further reading

Schmidt tells the history of these diagrams, from the steam engine to environmental accounting. The EIA report explains each chokepoint and which alternative routes exist.

- Kennedy, A. B. W. and Sankey, H. R. (1898). [The Thermal Efficiency of Steam Engines](https://doi.org/10.1680/imotp.1898.19100). *Minutes of the Proceedings of the Institution of Civil Engineers*, 134.
- Schmidt, M. (2008). [The Sankey Diagram in Energy and Material Flow Management. Part I: History](https://doi.org/10.1111/j.1530-9290.2008.00004.x). *Journal of Industrial Ecology*, 12(1).

**Data.** U.S. Energy Information Administration (2026): [World Oil Transit Chokepoints](https://www.eia.gov/international/content/analysis/special_topics/World_Oil_Transit_Chokepoints), figures 3, 5, 7, 9, 11 and 14, first half of 2025, with ship tracking by Vortexa. Each side shows the seven largest places and puts the rest under "Other".

Full code: [ch11.R](code/ch11.R) and [ch11.py](code/ch11.py). Data: [strait_flows.csv](data/strait_flows.csv).
