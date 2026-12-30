# A chart is an argument {#a-chart-is-an-argument}

In 1786, a Scottish engineer and economist called William Playfair published an atlas in London that contained no maps. It had 44 plates, and almost all of them showed the same thing: how England's trade and accounts had changed, year after year, drawn as lines. Today it seems natural that time runs to the right and money goes up. Back then it had to be explained.

One plate was different. Playfair wanted to show Scotland's trade, but he did not have a series of years. He had a single year, 1781, and 17 places that Scotland traded with. Without time there could be no line, so he drew one bar for each import and another for each export. It is usually considered the first bar chart, and it was born because the data to do something else were missing.

There is a lesson in that story that runs through this book. Playfair did not start from a type of chart. He started from something he wanted to show, and the form came later. Today we do the opposite. The software offers a menu of shapes, we pick one, and only when the chart is finished do we ask what it says. Sometimes we discover that it says nothing.

In this chapter we take a table with 16 rows and two columns of numbers and show it in several ways. The data will not change at any point. What will change, a great deal, is what people understand when they look at them.

## A table and its questions

Our table is the final standings of Chile's top football league, the Liga de Primera, in 2026. We chose football for a practical reason: a ranking of teams has the same structure as a ranking of banks by arrears or of countries by inflation, and it is easier to discuss without economics getting in the way. You do not need to know anything about football. Each team played 30 matches and collected points. The team with the most points is champion, and the bottom two go down to the second division. If two teams are level on points, **goal difference** decides, that is, goals scored minus goals conceded.

<<datos>>

Before drawing anything, it is worth recognising what the table already does well. If someone asks how many points Coquimbo Unido got, the answer turns up in a couple of seconds and it is exact. No chart improves on that. Tables are made for **looking up** a value.

Now suppose the question is another one: was it a close season? The answer is in the same numbers, but to find it you would have to subtract each row from the next and remember fifteen results. Hardly anyone does. When what matters is a pattern, a comparison or an exception, the table holds the answer and hides it at the same time. That is where a chart starts to work.

## The chart that makes itself

The shortest path is to hand the software the column of teams and the column of points, and ask for bars.

<<primero>>

[[primero|Points by team, with the software's default options.]]

The code runs without errors, and that tends to give us a confidence it has not earned. The software checked that the instructions were written correctly. It did not check that anyone could understand the result. In figure {f:primero} the names of the teams overlap until they cannot be read. The bars follow alphabetical order, because the software does not know this is a competition, and with that the ranking disappears. There is no title either, so a reader who receives only the image has no way of knowing what is being measured or in which year.

These are easy faults to fix. If we lay the bars on their side, the names fit. If we keep the order of the table, the ranking returns. And if we write each value at the end of its bar, the axis no longer adds anything and can go.

<<neutro>>

[[neutro|The same data, sorted and readable.]]

Figure {f:neutro} is another matter. It reads from top to bottom without effort and contains no mistakes. It could go into a report and nobody would object.

Nobody would remember it either. Its title, "Points by team", is the name of a column. The 16 bars have the same colour and the same weight, so the chart hands over the data neatly sorted and leaves readers to work out whether there is anything interesting in there. We will call this kind of chart **neutral**. It is useful for exploring, when we are the ones still searching. As a way of communicating it stops halfway, and a good share of economic reports stop at exactly this point.

## The same data, three readers

What figure {f:neutro} is missing is not in the code. It has not decided who it is for.

Think of three people who receive it. A fan wants to know who won and by how much. For the fan the news is in the first row: Colo Colo finished on 65 points, 8 more than Universidad de Chile. The person who runs the league looks at the whole, because a season in which everyone has a chance until the end fills more stadiums. That person cares about the distances between teams. A journalist, in turn, will look for the story at the bottom of the table, where relegation is decided.

| Who is looking | What they ask | What the chart could say |
|:--|:--|:--|
| Fan | Who won? | Colo Colo took the title by 8 points |
| League official | Was the season close? | Three teams played a different championship |
| Journalist | What is the story? | Unión La Calera went down on the same points as Cobresal |

Table: (\#tab:c01msj) One table of data, three audiences, three messages.

The sentences in the last column of table {t:msj} have something in common. They are complete sentences, they have a verb, and they could be false. "Points by team" cannot be false, and for that very reason it does not inform. A sentence of that kind, which claims something debatable and backs it with evidence, is what we call an **argument**, and that is where the title of the chapter comes from. A finished chart is an argument whose evidence is in plain sight.

This gives us a test we will use many times. Before you go on polishing a chart, write down in one sentence what you want someone to remember from it. That sentence will be the title. If you cannot write it, the problem is not one of design: you do not yet know what you found, and it is better to go back to the data.

You can check it here. The data are always the same and only the question changes.

<div class="argumento-vivo"></div>

## Directing the eye

Once we know what to say, we have to make sure it is seen. The quickest tool is colour, and it works by contrast: a blue bar stands out at once among grey bars, and gets lost among bars of 16 colours. So it pays to proceed in two steps. First we switch everything off, and then we light up only what holds up the sentence.

Since we are going to repeat the operation with different messages, we write it once as a function. It takes the teams we want to highlight, their colours, the title and a subtitle, the smaller line under the title.

<<funcion>>

Let us start with the league official's message. We want people to see that the top three pulled away from the rest.

<<lideres>>

[[lideres|The message for the person who runs the league.]]

The bars in figure {f:lideres} measure exactly the same as those in the neutral chart. One sentence and the colour of three rectangles have changed, and yet the first thing you now notice is the step between Universidad Católica, on 55 points, and Everton, on 44.

The subtitle adds something that was hard to spot in the table. There are 11 points between third and fourth, and another 11 between fourth and fifteenth. A single step of the ranking is as large as the next eleven put together. This kind of discovery is common: you think you are drawing to show what you already knew, and in looking for the precise sentence you end up understanding the data better.

It is tempting to use the momentum and mark the relegated teams as well. It is not a good idea. With two messages in the same figure the eye goes from one to the other and settles on neither. If there are two things to say, make two charts.

## Putting the evidence in view

The journalist's message is more demanding. Cobresal and Unión La Calera both finished on 33 points, one stayed up and the other went down. If we merely colour the two bars, readers will see two identical rectangles under a title that claims they met different fates. The chart would raise a question without answering it.

The answer is in the column we have not used so far. Cobresal finished with a goal difference of −11 and Unión La Calera with −16. Five goals, spread over 30 matches, separated one from the other. If the title depends on that fact, the fact has to appear, and the best place is next to the bars, where the eye is already going to be.

<<final>>

[[final|The message for the journalist, with the evidence that holds it up.]]

In figure {f:final} we use two colours rather than one, because the two teams had different fates and colour helps to tell them apart. Universidad de Concepción also went down, on 26 points, and it stays grey because the title is about the tie. It is still in the chart, though, and anyone can see it. Highlighting one thing does not oblige us to hide the rest.

It is worth going back for a moment to figure {f:primero}. Between that image and this one there is not a single new piece of data, nor any sophisticated technique. There is a decision about what to say, taken before touching the colours.

## Arguing is not manipulating

At this point a doubt is reasonable. If the same data can tell three stories, what stops us from telling a false one?

Consider a very common trick. In figure {f:eje} the bars are the same and the numbers written on them are correct. The only difference is that in the right-hand panel the axis starts at 25 rather than zero.

<<eje>>

[[eje|The top and bottom of the table, with the axis from zero and with the axis cut.]]

Colo Colo won 65 points and Universidad de Concepción 26, which means the champions collected two and a half times as many points as the last team. On the left, the bars respect that proportion. On the right, one measures 40 units and the other just 1, so the eye sees a forty-fold difference. Nobody wrote a false figure, and even so the drawing lies. In [chapter 2](#how-the-eye-reads) we will see why the eye believes the length before the number.

The difference between arguing and manipulating lies in what readers are able to check. Choosing a message is part of the craft, and every chart does it, even the one that calls itself neutral, which simply chose not to say which message is its own. What is not legitimate is to prevent someone else from reaching a different conclusion. Highlighting three teams and leaving the other thirteen in view is arguing. Deleting them because they weaken the story is manipulating. The same goes for a title that claims more than the data show, or for a figure that does not say where it came from.

One way of testing yourself is to imagine that the chart is going to the person who disagrees with you the most. That person may dispute the conclusion, and is entitled to. What they should not be able to say is that you hid something from them.

In economics this matters more than in football. A badly drawn ranking of banks can worry the depositors of a healthy institution, and inflation on a cut axis can look like a crisis or look like calm, whichever is convenient. We will return to that limit in chapter 10, when the chart is about a future nobody knows, and in chapter 19, when the problem is what cannot be shown.

## When you do not need a chart

The first message in table {t:msj} was left undrawn, and that was on purpose. "Colo Colo took the title by 8 points" is fully understood on reading it. A chart would take half a page to repeat it.

With what we have seen in this chapter we can state a simple rule. A single number is written in a sentence. A set of exact values that someone will look up is delivered in a table. When what matters is the relation between the values, a pattern, a comparison or an exception, we make a chart. A short report usually has all three, and part of the job is to share them out well.

## Before you hand it in

These questions sum up the chapter. We will use them as a checklist in the rest of the book, and each chapter will add a few of its own.

- [ ] Can I state the message in a sentence with a verb, and is that sentence the title?
- [ ] Do I know who will look at it and what they have to decide?
- [ ] Is there a single idea, marked with colour, while the rest stays in the background?
- [ ] Does the order help to compare?
- [ ] Can everything the title claims be checked in the figure?
- [ ] Are the unit, the source and the date there?
- [ ] Would a sentence or a table not do it better?

There is a question the list does not include yet. We assumed that readers see in the bars the same thing we do, and that they can tell blue from orange even when the report is printed in black and white. That is not always so. The next chapter is about how the eye reads, what it compares well and where it goes wrong.

## Exercises

1. Find a chart in today's economic press.
    a. Write its conclusion as a sentence with a verb. Does it match the title?
    b. Who does it seem to be made for? What would you change if someone else were going to read it?
    c. Does the title claim anything that cannot be checked in the figure?
2. Ñublense finished eighth, in the top half of the table, with a goal difference of −7.
    a. Draw the goal difference of all 16 teams. What do you do with zero?
    b. Write a title for what you find and highlight whatever needs it.
    c. Everton and Coquimbo Unido tied on 44 points. Is that as good a story as Cobresal and Unión La Calera? Why?
3. Imagine that the 16 teams are banks and that points measure their solvency.
    a. Write a title for a regulator, one for an investor and one for a customer.
    b. Which of those charts would you not publish, even if the data were correct?

## Further reading

Schwabish's article (2014) is written for economists and is the best next step after this chapter: it takes charts that were already published and redesigns them. Tufte's book (2001) is the classic on honesty in charts, and much of what passes for good taste in the field comes from it, although some of its recommendations are stricter than a report needs. Knaflic (2015) works with business examples and develops in more detail the idea of deciding the message before the form.

- Knaflic, C. N. (2015). *Storytelling with Data*. Wiley.
- Schwabish, J. A. (2014). [An Economist's Guide to Visualizing Data](https://doi.org/10.1257/jep.28.1.209). *Journal of Economic Perspectives*, 28(1), 209-234.
- Tufte, E. R. (2001). *The Visual Display of Quantitative Information*, 2nd edition. Graphics Press.

**Sources for the data and the story.** Final table of the 2026 Liga de Primera, in Spanish: [La Tercera](https://www.latercera.com/el-deportivo/noticia/quien-descendio-que-equipos-van-a-copas-interncionales-revisa-como-quedo-la-tabla-de-la-liga-de-primera/) and [Pasión de Hincha](https://pasiondehincha.cl/resultados-fecha-30-asi-termino-la-liga-de-primera-2026/). On Playfair: [M. Friendly, *HistDataVis*, chapter 5](https://friendly.github.io/HistDataVis/ch05-playfair.html), and [Wikipedia, William Playfair](https://en.wikipedia.org/wiki/William_Playfair).

Full code: [ch01.R](code/ch01.R) and [ch01.py](code/ch01.py). Data: [league_2026.csv](data/league_2026.csv).
