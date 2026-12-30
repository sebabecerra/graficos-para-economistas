# Relationships {#relationships}

In October 2012, the *New England Journal of Medicine*, one of the most respected medical journals in the world, published a short note with a memorable chart. The cardiologist Franz Messerli had put on one axis how much chocolate each person eats per year in 23 countries, and on the other how many Nobel prizes each country has won per 10 million people. The dots lined up. The correlation was 0.79, with Switzerland at the top on both counts.

Messerli suggested, with some humour, that the flavonoids in cocoa might improve a population's mind. He also admitted that it could be the other way round, that better-educated people might have a greater appreciation of chocolate. When Sven Lidin, who chaired the Nobel committee for chemistry, was asked, he said he saw no cause and effect and suggested looking at something else: GDP. Rich countries buy more chocolate, and they also fund more science.

The note makes us smile, but the headlines that followed were of the kind "eating chocolate may help you win a Nobel", and with less charming subjects that leap is made every day. A cloud of dots shows whether two things go together. It does not show why, nor what would happen if we changed one of them. In this chapter we learn to draw it well, which has an art of its own, and to write underneath only what it proves.

## Wealth and emissions

We are going to work with a more serious relationship. Do richer countries emit more CO₂? We have emissions per person and GDP per capita for 164 countries, from 1990 to 2022. GDP is in 2011 international dollars, which take out inflation and price differences between countries, so that a dollar buys roughly the same everywhere.

<<datos>>

One detail of the definition will matter later. Emissions are those that take place **within the territory**. If a country imports its steel, the CO₂ is recorded where it was made.

We put one dot per country and a straight line to sum them up.

<<primero>>

[[primero|Emissions and GDP per capita in 2022, on an ordinary scale.]]

There is a relationship in figure {f:primero}, but it is hard to see. Half the countries are squeezed into the corner, where one cannot be told from another. A single dot on the right, Qatar, stretches the axis and pulls on the line. And the line assumes something odd: that a thousand dollars more mean the same in Malawi, where they almost double income, as in Switzerland, where nobody would notice.

## Steps that multiply

The problem is that we are adding where we should be multiplying. On a **logarithmic scale**, each step of the axis multiplies instead of adding, so the distance between 1,000 and 10,000 is the same as between 10,000 and 100,000. It is useful when values run from very small to very large and the question is about proportions: how much more does a country emit if it is 10% richer?

<<modelo>>

Taking the logarithm of both variables also brings a gift. The slope can be read directly as a relationship between percentages, what in economics we call an **elasticity**. Here it is 1.05: a country with GDP per capita 1% higher emits, on average, 1.05% more per person. The confidence interval runs from 0.97 to 1.12, so the data are compatible with a one-to-one relationship.

The risk with this scale is that many people do not notice it. A ten-fold difference looks like a small step. That is why we label the axis with ordinary numbers, 1,000, 10,000 and 100,000, never with 3, 4 and 5, and also say so in the note. Nor should we forget that zero does not fit on a logarithmic scale. Values that are zero or negative vanish in silence.

## How big a country is

All the dots in the first figure weigh the same, and yet one is India and another is Luxembourg. We can show population with the size of the circle. It is a good idea, and it has a trap that we met from afar in [chapter 2](#how-the-eye-reads).

India has 73 times the population of Chile. If we make the **radius** 73 times larger, the area grows more than 5,000 times, and what the eye compares is the area.

<<circulos>>

[[circulos|The same three populations, depending on which part of the circle stands for the data.]]

On the left of figure {f:circulos}, Chile is a speck of dust and Brazil looks insignificant. On the right, the areas respect the data. In ggplot2 this is solved by `scale_size_area()`, and in matplotlib the `s` argument of `scatter` is already an area. Even so, we know that people judge areas badly. Size is for the secondary variable, and the axes for what matters.

## What the line does not know

A line drawn with a firm stroke conveys a certainty it does not have. It should be accompanied by a band, and here a very widespread confusion appears, because there are two possible bands and they answer different questions.

<<bandas>>

[[bandas|The band for the average and the band for one country.]]

The narrow band in figure {f:bandas} is called the **confidence interval** and says where the line may be, that is, the *average* of countries with a certain income. The wide one is the **prediction interval** and says where *one* country may fall. For Chile's income the model expects 4.8 tonnes per person. Any one country with that income, however, could be between 1.5 and 15.1. Chile emits 4.2.

Most software draws the narrow band without saying so. Readers assume that almost all the dots should fall inside it, see that they do not, and conclude that the model is wrong or that the countries are anomalies. One line in the note saying which of the two it is avoids this. The output of the model also brings an **R²** of 0.83, which measures how close the dots are to the line. It does not measure whether the line is right.

There is another question to ask the line, and it is who is holding it up. Some dots weigh much more than others. **Cook's distance** calculates how much the line would change if we removed each one.

<<influye>>

They are North Korea, the Democratic Republic of the Congo, Switzerland, Norway and Malawi: countries that are very poor, very rich or very far from the others. That a dot is influential is no reason to delete it. It is a reason to check it, because North Korea's GDP, for example, is an estimate made from outside, and to report what happens without it. In Messerli's note that dot was Sweden, which had more than twice as many prizes as its chocolate called for.

## A photograph is not a film

We come to the most tempting mistake. If the cloud shows that richer countries emit more, it seems to follow that when a country gets richer it climbs along the line. We read the figure as a film in which each country walks to the right and upwards.

But the cloud is a photograph, a single year with 164 different countries. To see the film we have to follow each country through time, and we have the data to do it.

<<sendas>>

[[sendas|The path of six countries between 1990 and 2022.]]

In figure {f:sendas}, China, India and Chile walk as the photograph suggested: more income and more emissions. The United Kingdom and Sweden go in the opposite direction. Between 1990 and 2022 British GDP per capita grew by 46% and emissions per person fell by 57%. In Sweden the figures were 68 and 47%. The relationship between countries is true, and it does not describe what each one did.

Does this show that growth lowers emissions? No, and it would be making the same mistake in the opposite direction. Those countries replaced coal with other sources, their economies moved towards services, and part of what they consume is now made elsewhere, so the CO₂ is recorded there. This is where the definition at the beginning, within the territory, changes the reading.

## Before writing "cause"

Let us return to the chocolate, because it sorts out the alternatives well. When two things A and B go together, there are at least four explanations other than "A causes B".

It may be the other way round, with B causing A, as Messerli himself suggested. There may be a **third factor** that moves both, such as the income of countries. It may be **selection**, if we only see the cases that made it into the sample: 23 countries chosen because there were data on chocolate are not the world. And it may be chance, especially if someone tried twenty relationships and showed the only one that worked.

Ruling them out is the job of econometrics, and a chart does not replace it. What we can do is take care with the verb. "Generates", "leads to" and "drives" claim a cause. "Goes along with" and "is higher in" describe what can be seen. In [chapter 3](#choosing-the-form) we did the same with the income gap and hours of work.

With time series we must be twice as careful, because almost everything that grows correlates with anything else that grows. In [chapter 7](#comparing-assets-and-countries), oil and the Norwegian krone went from 0.54 to 0.14 when we stopped comparing levels and compared changes.

## The complete cloud

We bring the decisions of the chapter together in a single figure.

<<final>>

[[final|CO₂ emissions and income in 164 countries, 2022.]]

In figure {f:final} both scales are logarithmic, the area of each circle is the population, and the line with its band stays grey, at the back, because it is the reference and not the news. The names appear only where they help: the large countries, those that stray from the line, and Chile, in orange. Labelling all 164 would be labelling none.

Look at South Africa and Switzerland. South Africa has less than a fifth of Swiss income and emits almost twice as much per person. Between two countries with similar incomes there is room for differences of several times, and that is why the title ends with "huge differences". A title saying "growth increases emissions" would have the same evidence as the one about chocolate.

## Before you hand it in

- [ ] Do the axes have a name and a unit?
- [ ] If the scale is logarithmic, are the labels ordinary numbers and does the note say so?
- [ ] Does the size of the circles represent the data through area?
- [ ] Did I say whether the band is for the average or for one case?
- [ ] Do I know which dots hold up the line, and did I try without them?
- [ ] Does the line end where the data end?
- [ ] Does the text avoid verbs that claim causes?
- [ ] Did I name the cases that stray?

With 164 countries, each reader will want to look for their own, and we could only write a few names. It is the kind of problem for which charts that can be touched exist. Would it be enough to hover over each circle? The next chapter shows that sometimes it is, and that very often nobody does it.

## Exercises

1. Remove the five most influential countries and calculate the slope again.
    a. Does the story change?
    b. Would you remove them from the chart? What would you write in the note?
2. Repeat the regression with the 1990 data.
    a. Was the slope larger or smaller?
    b. Propose two reasons, and say what data you would need to tell them apart.
3. Find a news story saying that something "increases" something else on the basis of a correlation.
    a. Which of the four alternatives seems most likely to you?
    b. Rewrite the headline so that it is true.
4. The World Bank publishes similar indicators. Use the function from chapter 5 to repeat the exercise and compare the slope.

## Further reading

Messerli's note (2012) is three pages long and a pleasure. Read it with the four alternatives in view. Kayser's comment (2013) summarises it and shows what happens when Sweden is removed.

- Kayser, M. (2013). [Editors' pick: Christmas is coming, time for chocolate to get ready for your Nobel Prize](https://pmc.ncbi.nlm.nih.gov/articles/PMC3544694). *Investigative Genetics*.
- Messerli, F. H. (2012). [Chocolate Consumption, Cognitive Function, and Nobel Laureates](https://doi.org/10.1056/NEJMon1211064). *New England Journal of Medicine*, 367, 1562-1564. Sven Lidin's remarks are in [CBS News](https://www.cbsnews.com/news/eating-chocolate-may-help-you-win-nobel-prize).

**Data.** Global Carbon Project and Maddison Project, compiled by Our World in Data: [CO₂ and greenhouse gas data](https://github.com/owid/co2-data), CC BY licence.

Full code: [ch08.R](code/ch08.R) and [ch08.py](code/ch08.py). Data: [co2_gdp.csv](data/co2_gdp.csv).
