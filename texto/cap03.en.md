# Choosing the form {#choosing-the-form}

"Women earn 21.7% less than men." The sentence is correct. It comes from the income survey that Chile's statistics office, the INE, ran in 2025, and it sums up in one number what millions of people earn. It can be quoted in a news story, a speech or a report, and nobody will have to correct it.

Now imagine that you have to do something with it. If you work at a ministry, you will want to know whether the gap has been shrinking. If you run a university, whether it is different among people who studied longer. If you design a subsidy, whether it hits those who earn little or those who earn a lot. There is one figure and there are three different questions. No two of them are answered by the same chart.

In the previous chapter we saw which forms the eye reads well. It remains to decide which one suits each case, and this is where many people start the wrong way round, asking themselves whether to make bars or lines. We will take another path. We will choose a single subject, the income gap between women and men, and ask it five questions. Each will call for its own form, and the last one will take us to a result that the average gives no hint of.

## A survey that stands for a country

Every year, between October and December, the INE's Supplementary Income Survey (ESI, by its Spanish initials) asks employed people in Chile how much they earn. We use an extract from the public 2025 database, with 38,729 people and seven columns. Income is the net monthly amount from the main job, that is, what is left after deductions.

<<datos>>

The column `weight` deserves attention. Several million people work in Chile and the survey spoke to some 39,000, so each of them stands for many others. The **survey weight** says how many. If you forget it and calculate a simple average, you describe the sample and not the country.

With the weights we get 1,062,864 pesos for men and 832,566 for women. These are the same figures the INE publishes, and we did not look for them out of curiosity. Reproducing an official number before charting is the cheapest check there is: if it does not match, a filter or a weight is wrong, and it is better to know now.

## Two bars that say nothing

We have two groups and one number for each. Custom suggests two bars.

<<primero>>

[[primero|Average income of employed men and women, 2025.]]

By what we learned in chapter 2, figure {f:primero} is well made: it uses length, starts at zero and does not lie. But it takes half a page to show two numbers that fit in one sentence, and it does not say whether the gap changed, where it is largest or whom it affects. The problem is not the bars. We chose the form without having asked a question.

## The question first

It is worth actually writing the question down, question mark included. It sounds like a school exercise and it works, because the words you use lead you to the form. Table {t:mapa} gathers the most common cases in economics.

| If you ask... | You are looking at... | Start with... |
|:--|:--|:--|
| How much is it? | A figure | The number, no chart |
| How did it change? | A series | Line |
| Where is it largest? | A comparison | Bars or dots, sorted |
| How is it spread? | A distribution | Histogram, percentiles |
| What is it made of? | Parts of a whole | 100% stacked bar |
| Do they move together? | A relationship | Scatter plot ([chapter 8](#relationships)) |

Table: (\#tab:c03mapa) From the question to the form.

The table is a starting point, not a law. Here you can walk through it with the gap: tap a question and see how the chart changes.

<div class="forma-vivo"></div>

In what follows we build each one and read what it says.

## How did it change?

When the question is about time, the answer is a line. Time moves forward in order, and the line connects each year with the next, so the slope is there to be seen.

<<serie>>

[[serie|The gap in average income, 2018 to 2025.]]

In figure {f:serie} the gap is drawn as a negative number, what is missing to reach equality, which is the zero at the top. Between 2018 and 2025 it went from 27.1 to 21.7%. The INE considers that fall statistically significant, meaning that it is hard to put down merely to the luck of who was surveyed.

The temptation is in the last stretch. The line improves between 2024 and 2025, and one feels like making a headline of it. The INE itself warns that this difference is not significant. A line that ends on an improvement invites celebration, so it pays to check that last step before writing the title. In this case we can speak of seven years, not of the last one.

## Where is it largest?

The second question compares groups, and for that we use bars or dots. We want to know whether the gap differs by level of education. We use the hourly income of employees, so that it does not get mixed up with the fact that some work more hours than others.

<<orden>>

[[orden|Hourly income of women and men in employment by education, 2025.]]

Figure {f:orden} rests on two decisions. The first is the **order**. The rows are sorted by the size of the gap, and with that the pattern appears without our looking for it. In alphabetical order, readers would have to do the ranking in their heads. The second is the grey bar that joins the two dots in each row. What we care about is not how much each group earns but the distance between them, and the bar turns that distance into a length, the form we read best along with position.

We have to be careful with what that length measures. In pesos, the gap among people with a postgraduate degree looks enormous beside the one for secondary education. In percentages it is 23.4 against 15.1: larger, though not by as much as the drawing suggests. The same amount of pesos weighs differently on a high wage and on a low one. That is why the percentage is written next to each row.

Notice too that we did not join the levels of education with a line. Between "technical" and "university" there are no values in the middle, and a line would suggest them.

## How is it spread?

So far everything has been averages. An **average** sums up millions of people in one point, and that summary can hide almost anything. To see the people behind it, we count how many there are in each income bracket. That is a **histogram**.

<<distribucion>>

[[distribucion|How employed people are spread by monthly income, 2025.]]

Most of the bars in figure {f:distribucion} pile up on the left, and to the right there is a long, low tail. The last bar rises again, but that is our doing: it gathers everyone who earns 3 million or more. Grouping the tail is legitimate as long as the axis says so.

With a shape like this, the average and the **median** part ways. The median is the income of the person who stands exactly in the middle of the line. Half of women earn 600,253 pesos or less, and half of men 701,985 or less. In both groups the average is a good deal higher, because a few very high incomes push it up.

The consequence is awkward. Measured with averages the gap is 21.7%, and measured with medians it is 14.5%. Both figures are correct. The first compares everything each group earns, shared out in equal parts. The second compares the person in the middle. Whoever quotes one should say which it is.

Now look at the first two bars in each panel. Below 400,000 pesos we find 24% of women and 14% of men. Why are there so many women in the low brackets?

## What is it made of?

One clue lies in the hours. We divide each group by how much people work per week, and since the parts add up to 100, we use a stacked bar.

<<partes>>

[[partes|Employed people by weekly hours of work, 2025.]]

26% of women and 15% of men work 30 hours or less. Figure {f:partes} puts that segment in orange and against the left edge, and it is no accident. In chapter 2 we saw that in a stacked bar only the segment that touches the common line can be compared well. The most important segment goes there.

It is true that these are parts of a whole, and someone will ask about the pie. A pie is justified when there is a single total, two or three parts and an obvious difference. Here we have two totals, and two pies side by side force us to compare angles between different circles.

## The missing question

The four answers so far leave a suspicion. There are more women with low incomes, and there are more women with short working weeks. Could the gap be the same for those who earn little and for those who earn a lot?

To find out we do a mental exercise. We line up all women from lowest to highest income, and all men in another line. Then we compare those who stand at the same place in each line. That place is called a **percentile**: the 10th percentile is the person who earns more than 10% of their group, and the 50th is the median we already know.

<<final>>

[[final|The gap at each place in the income line, for all employed people and for those who work more than 30 hours.]]

Start with the grey line in figure {f:final}, which includes all employed people. At the 10th percentile the gap is 50%: that woman earns half as much as the man who stands at the same place. Towards the middle it falls to 14.5%, and at the 95th percentile it rises again, to 24%. The dotted line is the 21.7% average we opened the chapter with. Hardly anyone lives that gap.

The orange line keeps only those who work more than 30 hours a week. On the left, the gap at the 10th percentile plunges from 50 to 6.5%. On the right it hardly moves: at the 95th percentile it is still 20%. These are two different gaps with the same name. The one at low incomes is mostly related to hours of paid work. The one at high incomes is not.

For someone who designs policy the difference is enormous, because a measure that helped people work longer hours would touch the first and leave the second intact. None of the previous charts showed it, and the average least of all.

## What the figure does not say

A striking result is the best moment to cool down and review what we are claiming.

The figure does not compare equal jobs. It mixes occupations, sectors and ages, and so it does not prove that two people are paid differently for doing the same thing. Nor are hours a neutral explanation. Working fewer paid hours can be a choice, or it can be what is left after caring for others. The survey lets us see the difference and is silent about the reason.

The teeth in the line mean nothing either. People report round figures, such as 500,000 or 600,000 pesos, and that creates steps. To find out which part of the drawing is solid, we repeated the calculation 300 times with samples drawn at random from the same survey. This technique is called the **bootstrap**, and it answers a simple question: if we had surveyed other people, how much would the result change? At the 10th percentile the overall gap stayed between 47 and 50%, and at the 95th, between 19 and 29%. Both gaps hold up. The small jumps do not.

One last clash is possible. Companies that report to Chile's financial regulator, the CMF, under its rule NCG 461 publish their own gap, and in the report with 2024 data it was 8.2% in administrative and middle positions and 10.2% in executive ones. That is far less than 21.7%. Nobody is lying: that measure uses gross base salary, compares within the same type of position and covers only the companies that report. When two figures on the same subject do not fit, the first thing to look for is the definition.

## Before you hand it in

We add these questions to our list:

- [ ] Can I write the chart's question in one line? Does the form answer that question and not another?
- [ ] If it is a single figure, was it not enough to write it?
- [ ] Do the categories follow an order that helps to read them?
- [ ] If I show an average, do I know how far it is from the median?
- [ ] Do the parts add up to 100, and are there five or fewer?
- [ ] Did I use the survey weights and reproduce an official figure?
- [ ] Does the title avoid claiming a cause that the data do not prove?

In this chapter we made six charts from the same data, and if someone asks for them again next year, when the 2026 survey comes out, all of them will have to be redone. Could you? Could somebody else, on another computer, without calling you? The next chapter makes sure that the answer is yes.

## Exercises

1. Take a subject you know, such as unemployment or credit.
    a. Write a question for each row of table {t:mapa}.
    b. Which one can you not answer with the data you have? What data are you missing?
2. Repeat the final chart with other groups.
    a. Do it only with employees. Are there still two gaps?
    b. Do it only with people who have a university education. What changes at low incomes?
    c. How many people are left in each case? Do you trust the extremes just as much?
3. Find a news story that quotes an average income.
    a. With the survey, calculate what percentage of employed people earn less than that figure.
    b. Rewrite the headline so that it cannot be misread.

## Further reading

The survey database and its manual are on the INE's website, in Spanish, and it is a good place to practise, because the survey has many more columns than the seven we used. The report on companies that report to the CMF shows very well how much a gap changes with its definition.

- INE (2026). [Encuesta Suplementaria de Ingresos](https://www.ine.gob.cl/estadisticas-por-tema/mercado-laboral/encuesta-suplementaria-de-ingresos), database, summary of results and user manual, 2025.
- Ministry of Finance, Ministry of Economy and Fundación ChileMujeres (2026). [VII Reporte de Indicadores de Género en las Empresas en Chile 2025](https://cms.hacienda.cl/pub/asset/2a974661eaa96/archivo).

**Data.** The averages and their evolution are INE figures. The calculations by percentile, bracket and hours are the book's own.

Full code: [ch03.R](code/ch03.R) and [ch03.py](code/ch03.py). Data: [income_2025.csv](data/income_2025.csv).
