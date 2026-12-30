# Publish it well {#publish-it-well}

In 2010 two Harvard economists, Carmen Reinhart and Kenneth Rogoff, published a short paper with a result that was easy to remember. When a country's debt goes above 90% of its output, average growth turns negative, −0.1%. The figure was quoted in parliaments and ministries during the austerity years that followed the crisis.

Three years later Thomas Herndon, a doctoral student at the University of Massachusetts, tried to repeat the calculation and could not. He asked the authors for the spreadsheet and they sent it. Inside was an averaging formula that stopped too early and left five countries out. With his professors Michael Ash and Robert Pollin he also found differences in which years had been included and in how they were weighted. With their corrections, growth above the threshold was 2.2%. Reinhart and Rogoff acknowledged the spreadsheet error and rejected the other criticisms.

The underlying debate went on. What matters to us is something else. **Nobody looking at the result could see the flaw**, and it was found only because someone was able to redo the work. This chapter is about what happens between a good chart and a published chart. There are three problems: making many charts look like the work of one hand, being able to redo a report without copying anything, and keeping in what should not go out.

## A style that lives in code

At first, the BBC data team adjusted every chart made in R by hand to take it from the look of the program to the look of the broadcaster. They solved it with a function. Today anyone on the team makes a chart, adds one line and gets the house style. Many institutions still have the opposite, a forty-page PDF saying which blue to use that nobody opens.

Ours fits on one screen.

<<datos>>

<<estilo>>

Look at what it takes. There is one type size, `base`, and all the others are computed from it. We will see why in a moment.

<<comparar>>

[[estilo|Above, the charts as the program draws them. Below, the same ones with the style function.]]

None of the lower charts in figure {f:estilo} is a masterpiece. But they look like parts of the same report, and a reader who learned to read the first already knows how to read the second. That is what a style buys, **fewer things to learn on each page**.

A good style function decides what repeats, such as type, colours, lines and the position of the title. It does not decide what changes, which is the form, the title and what to highlight. If you find yourself adding options for every odd case, leave it as it was and fix the odd case separately.

### One chart, two sizes {-}

The same chart goes into the report and into the presentation. The usual thing is to copy it from one and stretch it in the other.

[[lamina|The same chart on a projector, with two type sizes.]]

The slide on the left uses the report's type. On paper it was easy to read, because paper is forty centimetres away. The one on the right can be read from the back row. Since everything in the function depends on `base`, it is enough to say where the chart will be used.

<<medidas>>

The numbers are a starting point. The real test is to project the slide and stand at the back of the room.

## A report that writes itself

It is the night before publication and a figure changes. The chart has to be redone, and so does the sentence in the second paragraph that mentions it, and the summary, and slide seven. Most errors in reports are born there, in a number that was copied by hand and went stale.

The solution is never to copy. If the chart comes from the data, the sentence can too.

<<parrafo>>

The function has more to do with writing than with programming. Someone had to think about which words fit when inflation is above the target, below it or exactly on it, and when it is worth saying "the highest since". Let us try it with a different figure and with the report from four months earlier.

<<cambio>>

The number changed and "above" became "below". With a sentence written by hand, the number gets corrected and the word stays.

Do not write the whole report like this. It works for what repeats every month. The interpretation, the *why* and the *what it means*, is written by a person, and afresh each time.

### The document {-}

[Quarto](https://quarto.org) is a free program that combines text and code and produces a PDF, a Word file or a web page. The file is plain text. The paragraph above would look like this:

<pre class="sourceCode"><code>---
title: "Monthly price report"
format: pdf
---
&#8203;
&#96;&#96;&#96;{python}
&#35;| echo: false
from report import cpi, paragraph, line_chart, check
assert check(cpi, "2026-11-01") == "Data are up to date"
&#96;&#96;&#96;
&#8203;
&#96;{python} paragraph(cpi)&#96;
&#8203;
&#96;&#96;&#96;{python}
&#35;| echo: false
line_chart()
&#96;&#96;&#96;</code></pre>

Here `report.py` would be a file of yours with the functions from this chapter. In R you write the same, changing `{python}` to `{r}`. When the new figure arrives you build the document again and everything changes together. This book is made with the same idea: no result you see below a block of code was copied by hand.

### Make it stop when something is wrong {-}

Automation has a danger. A report that builds itself also builds itself from bad data. That is why a check comes before the first chart.

<<revisar>>

The first line is the real series. The second is a copy damaged on purpose, with a month missing, 48% inflation and the wrong cut-off date. A spreadsheet would have drawn it without complaint. This function stops it and says why. The cut-off date looks like a detail, and it is the one that catches the most common error, publishing the December report with November data.

## What you cannot show

People who work at a central bank, a regulator or a statistics office see data on firms and people by name. They may publish totals and never individual cases. It sounds easy: add up sales by sector and that is it.

::: {.aviso}
**The thirty firms in this section are invented.** It is the only way to show a confidentiality error without committing one.
:::

[[secreto|Sales by sector, before and after grouping.]]

The upper chart names nobody and gives several firms away. There are two ports. The manager of one knows its own sales, 172, subtracts them from the total of 412 and gets the competitor's, 240, with no error at all. In energy there are three firms, which looks better. But one is huge. The second subtracts its own 61 and reaches 948, when the true figure is 910. It is off by 4%.

So counting firms is not enough. You have to put yourself in the place of the second largest and ask how close it could get.

<<secreto>>

The error column says by what percentage that competitor would miss. Here we ask for two things before publishing, at least four firms and an error of 20% or more. These thresholds are examples. Each office sets its own, and many do not disclose them. Statistics offices call these tests the *frequency rule* and the *p% rule*.

What if we delete the two orange bars? Do the subtraction. If the total for the economy, 4,264, was published anywhere, someone can take away the four visible sectors and get the sum of the two hidden ones. With a single sector deleted they would have the exact figure. **A hidden number that can be calculated is not hidden.**

The cleanest way out is to group.

<<agrupar>>

<<barras>>

Some detail was lost, and now it can be published. The new group has five firms, and the second largest would be off by almost 30%. The note should say that two sectors go together and why. Readers understand, and nobody thinks something was hidden for convenience.

The same care applies to maps with one dot per firm, averages of small groups and charts where an extreme case can be seen. It also applies to files: a chart pasted into a presentation sometimes carries the whole spreadsheet inside.

## Having permission

Being able to download a dataset does not mean you can publish it again. While preparing this book we met three different situations.

- Chile's National Statistics Institute allows its data to be reused if it is cited and if anything derived from them is shared under the same licence. They are included.
- The Central Bank of Chile requires permission to distribute its material. We did not need it to teach a method, and so the rate in [chapter 4](#setting-up-the-workshop) and the projections in [chapter 10](#inflation-fan) are invented.
- Data from the EIA, part of the US government, are in the public domain. We cite them anyway, because the citation is for the reader and not for the lawyer.

When there is no permission, one path remains, the one we used in chapters 4, 10, 12, 13 and 14: simulate data with the same shape and say so in the figure itself. It works for teaching a method. It does not work for claiming anything about the world.

## Before you publish

- [ ] Can someone else redo everything with what I hand over?
- [ ] Does every number in the text come from code?
- [ ] Does the report stop if the data arrive incomplete or late?
- [ ] Is the cut-off date in plain view?
- [ ] Can it be read from the back of the room, if it is a slide?
- [ ] Could anyone work out a firm's or a person's figure by subtracting?
- [ ] Do I have permission to publish every dataset, and did I cite them all?
- [ ] Has someone who did not make it read it?

The last one is the cheapest, and it finds the most errors. What remains is to use all of this together and without a guide. In the next chapter, the report is yours.

## Exercises

1. Apply `house_style` to three old charts of yours. Note what had to be fixed by hand in each. Does anything repeat, so that it should be in the function?
2. Add to `paragraph` the case where inflation has risen for three months in a row. Which sentence fits?
3. Write one more test for `check`, the one that would have caught an error you have already made.
4. With the data in `firms.csv`:
    a. Add transport to the group as well. How much does the error change? What is lost?
    b. Raise the threshold from 20% to 35%. Which groupings still comply?
5. Harder: suppose the total by sector is published and so is the total by region. How could someone combine the two tables to uncover a firm?

## Further reading

The paper by Herndon, Ash and Pollin reads well without any macroeconomics and is the best defence there is of handing over your code. The guide by Australia's statistics office explains the confidentiality rules with short examples.

- Australian Bureau of Statistics. [Treating aggregate data](https://www.abs.gov.au/about/data-services/data-confidentiality-guide/treating-aggregate-data).
- BBC Visual and Data Journalism. [How the BBC Visual and Data Journalism team works with graphics in R](https://medium.com/bbc-visual-and-data-journalism/how-the-bbc-visual-and-data-journalism-team-works-with-graphics-in-r-ed0b35693535).
- Herndon, T., Ash, M. and Pollin, R. (2014). [Does high public debt consistently stifle economic growth? A critique of Reinhart and Rogoff](https://doi.org/10.1093/cje/bet075). *Cambridge Journal of Economics*, 38(2).
- Wickham, H. (2010). [A Layered Grammar of Graphics](https://doi.org/10.1198/jcgs.2009.07098). *Journal of Computational and Graphical Statistics*, 19(1).

**Data.** Inflation: INE. Oil: EIA. Firms: simulated for this book with [simular.py](https://github.com/sebabecerra/graficos-para-economistas/blob/main/datos/simular.py).

Full code: [ch16.R](code/ch16.R) and [ch16.py](code/ch16.py). Data: [cpi_chile.csv](data/cpi_chile.csv), [daily_prices.csv](data/daily_prices.csv) and [firms.csv](data/firms.csv).
