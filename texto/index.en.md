# Preface {- #index}

<img class="tapa" src="img/tapa.jpg" width="800" height="1131" alt="Cover of Visualizing the Economy, by Sebastián Becerra">

[A book for learning to make economic charts that people understand. It is for students, analysts in their first job, and anyone who uses data and never had a course on this. Free to read online.]{.entrada}

[Start reading](#a-chart-is-an-argument){.boton} [Buy on Amazon (Kindle)](https://www.amazon.com/dp/B0HYP1YRC6){.boton .suave} [Code and data](https://github.com/sebabecerra/graficos-para-economistas){.boton .suave}

Economists spend years learning to estimate and almost no time learning to show. At university we argue carefully about whether a coefficient is well identified, and then paste the result into a slide in whatever colours the software gives us. The problem surfaces in the first job. People who read a report, a news story or a presentation do not check the regression. They look at the charts, read the titles and decide. If the chart cannot be understood, the analysis behind it might as well not exist.

This book is about that last stretch, the one that runs from a correct result to a person who understands it. We travel it with economic problems and with data that are real or similar to real ones: inflation and its target, the gender pay gap, the price of oil, CO₂ emissions, the funds that invest in other funds. In each case we start from the data as they usually arrive, make the chart anyone would make first, look at why it falls short, and improve it until it says something.

![Inflation in an invented country and its projection, with simulated data. We build this chart in [chapter 10](#inflation-fan).](img/ch10-final-r.png){width=100%}

This figure shows where we are heading. At first sight it is a line and a blue smudge, but every element is a decision. The title states a conclusion rather than the name of the series. The black line stops where the observed data end. The smudge widens because uncertainty grows with time, and its three shades say how much confidence each part deserves. The note at the bottom warns that the data are simulated and separates what the central bank projects from what we calculated ourselves. As you move through the book you will be able to make those decisions on your own, and to argue with the ones other people made.

## Who it is for {-}

We wrote it with beginners in mind: economics students, analysts in their first job, and people who already work with data and never had a course on this. We assume you know what a percentage change and an average are. We do not assume you can code well, although it helps to have opened R or Python at least once. [Chapter 4](#setting-up-the-workshop) explains how to set up your computer from scratch.

Every chart is built in both languages, and you can stick to one for the whole book. The code goes along with the text and does not replace it. If you would rather skip the code blocks on a first reading, the argument still holds together.

## How it is organised {-}

The first four chapters are the foundations. We begin with the question almost everyone skips, what a chart is trying to say ([chapter 1](#a-chart-is-an-argument)). We move on to how the eye reads lengths, angles and colours ([chapter 2](#how-the-eye-reads)), and with that we can choose the right form for each question ([chapter 3](#choosing-the-form)). Chapter 4 puts the workshop in order, so that somebody else can redo our work.

The second part deals with the data economists use every day. We learn to fetch them from their source and to distrust them a little ([chapter 5](#from-api-to-chart)), to read a series that rises and falls with the seasons ([chapter 6](#time-series)), to compare things measured in different units ([chapter 7](#comparing-assets-and-countries)), and to look at relationships without mistaking them for causes ([chapter 8](#relationships)). [Chapter 9](#interactivity) asks when it is worth making a chart that readers can touch, and [chapter 10](#inflation-fan) draws what has not happened yet.

The third part is a challenge. It has six charts that look hard, and are: a funnel of the oil that crosses Hormuz ([chapter 11](#oil-funnel)), a histogram made of years ([chapter 12](#histogram-of-years)), a series with its episodes annotated ([chapter 13](#series-with-episodes)), a network of hundreds of funds ([chapter 14](#fund-network)), one year against all the others ([chapter 15](#year-against-years)) and a yield curve that flips ([chapter 16](#yield-curve)). They come from projects by the author. In each one you see the finished chart first, try to solve it with hints, and then we build it part by part.

The last part is about what happens after a good chart is made: making many in the same style, redoing them when the data change and not revealing what must stay private ([chapter 18](#publish-it-well)). The book ends with a project in which you make your own one-page report ([chapter 19](#final-project)).

The chapters are meant to be read in order, because ideas and several datasets come back. The oil we compare with currencies in chapter 7, for instance, is the same oil that crosses the straits on the map in chapter 9. Still, if you are looking for something specific you can go straight there.

## Conventions used in this book {-}

Code appears in boxes with two tabs, R and Python. Once you choose one, the rest of the book opens in that language. Below the code, with a grey line on the left, is the result you should see on your screen. File, function and column names are written `like this`.

Figures carry the number of their chapter, so figure 3.2 is the second one in chapter 3. Almost every chapter ends with a checklist for your own charts and with exercises.

## About the data {-}

Most figures come from public sources, and every chart cites its own. Chapters 2, 4, 10, 12, 13, 14, 16 and 17 and sections of chapters 15 and 18 use simulated data, similar to real ones, and they say so. The banks, funds and firms in those data are invented. We also say when a figure is our own calculation. Many examples come from Chile, and each is explained from the beginning for readers who have never seen them. Opinions do not represent any institution.

You can read the whole book here and use its code to learn. Everything is in the [GitHub repository](https://github.com/sebabecerra/graficos-para-economistas). The text and figures are © Sebastián Becerra, and republishing them requires permission. Each dataset keeps the terms of use of its source.

## What is ready {-}

All nineteen chapters are complete. The book keeps being corrected with what its readers find.

## Comments and errors {-}

If you find a mistake, code that does not run or an explanation that is hard to follow, tell us by [opening an issue on GitHub](https://github.com/sebabecerra/graficos-para-economistas/issues/new). Mention the chapter and, if it is about code, the message you got. You need a free GitHub account, and your comment will be public.
