# The fund network challenge {#fund-network}

On 3 April 1933 the *New York Times* published an interview with the psychiatrist Jacob Moreno under a headline that promised a new geography of the emotions. The drawing it showed was made of triangles and circles joined by lines. The triangles were boys, the circles were girls, and the lines said who was friends with whom in a fourth-grade class. At a glance you could see that almost no line crossed from one group to the other.

Moreno called those drawings **sociograms**, and he had a rule for making them well: the fewer lines that cross, the better. With one class you can follow it by hand. With six hundred points you have to ask physics for help.

[[final|Six hundred and fifty-nine funds that invest in one another.]]

An investment fund can buy shares in another fund, which in turn buys those of a third. People who invest in the first one usually do not know where their money ended up, and a supervisor very much wants to. Figure {f:final} shows that web. The challenge is to draw it from scratch.

::: {.aviso}
**This network is simulated.** The [original chart](https://sebabecerra.github.io/redes-interconexion/) shows 744 Chilean funds and their 1,541 cross-holdings in 2024, each with its name. Here the funds and the managers are invented. We kept the proportions that give it its shape: the three types of fund, a few large managers and a majority of investments within the same firm.
:::

## What makes it hard

1. **The points have no place.** In every earlier chart the data said where each thing went. Here we only know who is connected to whom. The place has to be invented.
2. **It is very easy to make a hairball.** With 1,500 lines, almost any drawing ends in a tangle that impresses and says nothing.
3. **Each point has four things to say**: what type of fund it is, who runs it, how sought after it is, and where its arrows go.
4. **Readers will believe that closeness means something**, even though part of it is an accident of the drawing.

## Try it first

Take five coins and put them on the table. Decide that 1 is connected to 2, 2 to 3, 3 to 1, and 4 to 5. Now arrange them so that it makes sense. What did you do? Most likely you moved the connected ones closer and the others apart. That is the whole algorithm.

<details>
<summary>Hint 1: how do you store a network?</summary>

In two tables. One has a row per point, with its characteristics. The other has a row per line, with two columns: from and to.

</details>

<details>
<summary>Hint 2: how do you explain the coins to a computer?</summary>

With forces. Imagine that all the coins are magnets that repel each other and that each connection is a rubber band. You let everything go and wait until it stops moving.

</details>

<details>
<summary>Hint 3: why does it not keep shaking?</summary>

Because each step allows a little less movement than the one before. At first the points cross the map, and by the end they barely adjust.

</details>

## Two tables

<<datos>>

We need numbers to work with the lines, so we replace each name with its position in the table of funds. With that, counting connections is immediate. The **degree** of a point is how many lines touch it.

<<numeros>>

Of the 1,500 investments, 75% go to a fund with the same manager. That is the conclusion of the chart, and we know it before drawing. It is worth remembering. With networks the temptation is to draw first and look for the story later, and in a tangle you always find one.

## The forces

Network packages, `igraph` in R and `networkx` in Python, have this ready made. We write it by hand once because it is twenty lines and because that is how you understand what the software is making up when it places a point.

<<fuerzas>>

There are three forces. Everyone pushes, and those with more connections push harder, so that they do not end up buried. Connected funds attract each other. And a gentle gravity pulls towards the centre, because without it loose funds would drift off to infinity. The constants, 0.02, 1.5 and 0.05, were chosen by trying.

We start with the funds in a circle, sorted by manager. This is not required, and many programs start from random positions. With a fixed start the drawing comes out the same every time, which is what you want when the chart goes in a report.

<<inicio>>

<<colores>>

<<pasos>>

[[pasos|The same network at the start, after 30 steps and after 300.]]

In figure {f:pasos} you can see the groups appear. The forces know nothing about managers. They only know about lines. That the colours end up together is a result, and it confirms the 75%.

This is the same trick we used to separate the names in [chapter 11](#oil-funnel). There we pushed labels along a line. Here we push points on a plane, and we add rubber bands.

## Let each signal say one thing

There are four pieces of data per point, and they have to be shared among the signals we saw in [chapter 2](#how-the-eye-reads). **Colour** is the manager. **Shape** is the type of fund. **Size** is how many other funds invest in it. **Arrows** take the colour of the investor.

The most useful decision was to give something up. There are forty managers and the eye cannot tell forty colours apart. We painted the eight largest, wrote their name on the group and left the rest in grey. Private funds, which belong to none, are black.

<<final>>

The lines are curved and transparent for a practical reason. Where many meet, the area darkens by itself, and two funds that invest in each other show two arcs instead of one line on top of another.

## The full map

Some readers do not want the conclusion. Someone who supervises funds looks one up by name, and for that person our grey is missing information. The original is made for them: every fund with its name, a colour for each manager and thicker arrows where more money is committed.

Forty colours do not fit in a palette the eye can tell apart. The trick is to start from nine that can be told apart and fill the gaps between them with blends. R has this in `colorRampPalette`. In Python it takes two lines.

<<cuarenta>>

Colour no longer identifies on its own. What it does is show neighbourhoods, and the name under each shape confirms which one it is. We already have the positions, so all that is left is to draw.

<<total>>

[[lado|On the left, the original chart, shrunk on purpose so that the real names cannot be read. On the right, the one this code produces.]]

[[total|The 659 funds with their names and the forty managers with their colours.]]

Figure {f:total} is a large file. On paper you need a magnifying glass for the names, and on screen you have to zoom in. That is normal. A map like this works like a city street guide, which nobody reads from cover to cover.

Which of the two should you use? Figure {f:final} goes in a report, because it says one thing. Figure {f:total} goes in a reference tool. The mistake is to put the second where the first belonged.

## Finding a fund

The original has a list to choose a fund and switch off everything else. That is what turns the tangle into something you can look things up in. Here is ours. Type a code, tap a point, zoom in with the buttons, or drag a shape to clear the area.

<div class="red-viva"></div>

On paper nothing can be tapped, so we have to choose for the reader. Take G01-04 and draw only its neighbours. Those who invest in it go on the left and those it invests in go on the right. Now that there are twenty-three arrows, position can mean something: they are sorted by percentage.

<<vecinos>>

[[vecinos|Who invests in G01-04 and whom it invests in.]]

Figure {f:vecinos} shows something the map hides. G01-27 and G01-31 appear on both sides. G01-31 put 10.6% of its portfolio into G01-04, which in turn holds 0.4% in G01-31. These are funds that buy each other, and a supervisor would start there.

## What you can and cannot read

The position of each point **has no units**. There is no horizontal or vertical axis. If you flip the map like a mirror, it says the same. The only thing that matters is who is near whom, and even that is not exact: two funds can end up together because they share neighbours, or because there was nowhere else to put them.

You can read, then, that there are groups, that some funds act as bridges and that a few receive from many. You cannot read that G08 is "far" from G01 in any economic sense. When you need to compare quantities, use bars. That is why we counted before drawing.

## Being connected is not being in danger

A chart like this invites a supervisor's question: if one fund is in trouble, who feels it? Take the most sought after, G01-17. We can follow the arrows backwards, to those who invest in it, to those who invest in them, and so on.

There are two ways to count. One is to see who is connected. The other is to see how much they have at stake, multiplying the percentages along the way. If a fund put 10% into another that holds 5% in G01-17, what it has at risk is 0.5%.

<<ola>>

<<impacto>>

[[ola|Connected to G01-17 and exposed to G01-17.]]

There are 314 connected funds, almost half of the network. Only 24 have more than 0.1% of their portfolio at stake, and 14 have more than 1%. Both figures come from the same data. The one on the left is good for scaring people and the one on the right for getting work done.

The second one has a limit too. It assumes that losses are shared in proportion and that nobody runs for the door. In a real crisis people withdraw their money out of fear, and then connections weigh more than the multiplication says.

## Your version

Networks are everywhere: which countries trade with each other, which directors sit on several boards, which courses require which in your degree. Start with fewer than fifty points. Write the conclusion as a number before drawing, and check afterwards whether the drawing shows it. If it does not, perhaps it was a table.

## Before you hand it in

- [ ] Do I have a conclusion in numbers that does not depend on the drawing?
- [ ] Do colour, size and shape each mean a single thing?
- [ ] In the chart that carries the conclusion, am I using eight colours or fewer, with the rest in grey?
- [ ] If someone will consult the map, can they look up a name?
- [ ] Does the chart warn that position has no units?
- [ ] Does it come out the same if I run it again?
- [ ] Did I separate being connected from having something at stake?
- [ ] If the data are real, am I allowed to publish the names?

With six hundred points we learned to turn almost everything off so that eight could be seen. The next challenge takes that idea to the limit. There are thirty-nine lines and only one matters.

## Exercises

1. Start from random positions, with a fixed seed, and compare the map with the one in the chapter.
    a. What changed? What stayed the same?
    b. Which of those two would you put in the title?
2. Change gravity from 0.05 to 0.5 and then to 0. Describe what it does in one sentence.
3. Repeat the exposure calculation with G10-12, the second most sought after. How many funds have more than 0.1% at risk?
4. Draw the neighbours of G01-17 and write the title. How many funds appear on both sides?
5. Make the full map with eight colours repeated five times instead of the blends. What mistake can someone make at a quick glance?
6. Harder: show the 75% without any network, using a coloured table in which rows are the managers that invest and columns the ones that receive. Which one does someone who has never seen a network understand faster?

## Further reading

The article by Venturini, Jacomy and Jensen explains what can and cannot be read in a network map, and tells the history from Moreno onwards. Fruchterman and Reingold published in 1991 the recipe of forces from which almost all others derive, including ours.

- Fruchterman, T. M. J. and Reingold, E. M. (1991). [Graph drawing by force-directed placement](https://doi.org/10.1002/spe.4380211102). *Software: Practice and Experience*, 21(11).
- History of Information. [Jacob Moreno's map of emotions in the *New York Times*](https://www.historyofinformation.com/detail.php?id=3334), 3 April 1933.
- Venturini, T., Jacomy, M. and Jensen, P. (2021). [What do we see when we look at networks](https://doi.org/10.1177/20539517211018488). *Big Data & Society*, 8(1).

**Data.** Simulated for this book with a fixed seed, with the script [simular.py](https://github.com/sebabecerra/graficos-para-economistas/blob/main/datos/simular.py). The funds and the managers do not exist.

Full code: [ch14.R](code/ch14.R) and [ch14.py](code/ch14.py). Data: [fund_nodes.csv](data/fund_nodes.csv) and [fund_edges.csv](data/fund_edges.csv).
