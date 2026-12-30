# Interactivity with plotly {#interactivity}

In March 2016 the journalists who make some of the best charts in the world met in Pamplona, Spain. The *New York Times* was one of the most eagerly awaited guests, because its interactive graphics had marked an era, and one of them won the meeting's top prize that same year. Archie Tse, a senior graphics editor at the paper, titled his talk "Why We Are Doing Fewer Interactives".

The best summary came from Alberto Cairo, who was following the talk: as the team matured, it had realised that the best form of telling a story with data is often static. It was coming from the very people who were best at doing the opposite.

The experience is easy to check. A chart that moves impresses in a demonstration, and afterwards almost nobody touches it. People scroll down the page. If the message was hidden behind a button, they did not see it. That does not make interaction useless. At the end of [chapter 8](#relationships) we had 164 countries and room for a few names, and there hovering over a circle solves a real problem. In this chapter we build charts that can be touched, with a rule that we will put to the test at every step: **the message is understood without touching anything, and interaction adds the detail**.

## Where oil passes through

In [chapter 7](#comparing-assets-and-countries) we saw that oil reached more than double its price in 2026, and left the reason pending. Part of the answer is geographical. Almost all the oil that travels by sea passes through a few narrow places, the **straits**, and when one of them runs into trouble the effect is felt far away.

The EIA estimates how many barrels go through each one. We use its figures from 2020 to the first half of 2025, in millions of barrels a day.

<<datos>>

The last column compares each strait with the 79.8 million barrels a day that travel by sea worldwide. It does not add up to 100, nor should it. A barrel that goes from the Persian Gulf to China passes through Hormuz *and* through Malacca, and is counted in both. Keep this detail in mind, because later on it will rule out one form of chart.

::: {.aviso}
**The data end before the 2026 crisis.** They show the effect of the attacks on ships in the Red Sea since the end of 2023. They do not include what happened in 2026 in the Strait of Hormuz, which the EIA follows in its monthly short-term report. An interactive map looks "live", and that is why the date of the data has to be in view.
:::

## A map in one line

We use **plotly**, a library that exists for R and for Python and produces charts for the browser. With it, an interactive map takes a single instruction.

<<primero>>

Hover over a circle, or tap it if you are on a phone.

::: {.interactiva data-fig="ch09-primero"}
[Interactive map of the straits, before any fixes. It needs JavaScript.]{.fijo}
:::

The map responds instantly, and what it responds with is the latitude and longitude, which nobody asked for. It does not say which strait it is. If you do not touch it, it says nothing at all. It is interactive and it does not inform, the modern equivalent of the bars without a title in chapter 1.

## Let it speak before anyone touches it

We apply the rule in order, starting with what can be seen without touching. We write the names on the map, use colour to show whether more or less oil passes than in 2023, and add a title that claims something.

Then comes the text that appears on hovering. A good one has three parts: what it is, how much it is, and what to compare it with. All of it with units, and with the decimal and thousands marks that the reader uses.

<<mapa>>

::: {.interactiva data-fig="ch09-mapa"}
![](img/ch09-fija-r.png){.fijo width=100%}
:::

*Orange: less oil than in 2023. Blue: more. The area of the circle is the quantity in the first half of 2025. Source: EIA, March 2026.*

Look at the map without touching it. There is orange at the two doors of the Red Sea, Suez and Bab el-Mandeb, and the only large blue circle is at the southern tip of Africa. The ships that avoid the Red Sea go around the continent, and the title helps you see it.

There is also something the map does not say. Hormuz and Malacca are orange, just like Bab el-Mandeb, and the colour does not tell a small fall from an enormous one. Touch them. Hormuz fell by 4% and Bab el-Mandeb by 55%. Here hovering is doing its job, which is to add detail, and we make a note of a weakness that the static version at the end will have to solve.

There is a detail in the code worth copying. Setting the `dragmode` argument to false avoids a typical problem on phones, where readers try to scroll down the page and end up dragging the map.

## Did it have to be a map?

Having places in the data does not oblige us to make a map. A map answers *where*, and here it is justified because geography is the story: without seeing Africa the detour cannot be understood. If the question were *how much*, bars or dots win, because we already know how badly two circles are compared, and worse still if they are in different oceans.

Another popular option is the **treemap**, where each rectangle is a part of a total. It works with an investment portfolio, with exports by product or with government spending. Here it would be a mistake, and you already know why: the straits are not parts of a total, since the same barrel is counted in several.

Table {t:cuando} extends the question to interaction itself.

| Worth it | Not worth it |
|:--|:--|
| There are many cases and each reader looks for their own | There is one message and little data |
| Readers need the exact value | It will be printed or read as a PDF |
| Readers must choose the period or the country | It goes in a talk, where nobody else holds the cursor |
| It will be used many times, like a dashboard | It will be seen once, for ten seconds |

Table: (\#tab:c09cuando) When interaction is worth it.

## Where touching really helps

One situation meets almost the whole first column: a daily series that covers seven years. One reader cares about the last quarter and another about the whole history, and no static version pleases both. Three buttons solve it.

<<precio>>

::: {.interactiva data-fig="ch09-precio"}
[Daily price of Brent since 2020. It needs JavaScript.]{.fijo}
:::

*Daily data to 22 December 2026. Source: EIA.*

Try "3 months" and then "All". The vertical axis always starts at zero, not because of the rule for bars, which does not apply here, but so that the size of the rises can be compared between one window and another. If the axis adjusted itself, any quiet quarter would look like a storm.

Here is also the rest of the answer we were looking for. In December, the EIA attributed the high prices of late 2026 to transit through Hormuz still being restricted and to the attacks on oil facilities in the region. More than a quarter of the oil that travels by sea used to pass through that strait.

We could have animated the series, with the line moving forward by itself. We did not. An animation forces people to wait and to remember, and to compare two moments you need both in view at once.

## A file that lasts

The result is an HTML page that opens in any browser. There are two ways of saving it, and choosing the wrong one is paid for later.

<<publicar>>

With plotly *inside*, the file weighs about 4 MB, opens without internet, and will still work ten years from now. With plotly *linked*, it weighs very little, but needs a connection and needs the external server to go on existing. For sending by email or archiving, the first is better. For a page with several charts, the library is loaded only once, which is what this book does.

Plotly's maps also ask the internet for the outlines of countries. Many institutions block external sites, so try the file from inside their network before announcing it.

Try it on a real phone too. There is no cursor there, labels pile up, and your finger covers precisely the figure you want to see.

## The version nobody touches

There remains the chart that almost everyone will see. It is the one that goes in the report, in the email and on social media, and the one seen by whoever prints the page. It is not a poor copy of the map. Since the question is now how much each strait changed, the form changes too.

<<fija>>

[[fija|The change in each strait between 2023 and the first half of 2025.]]

Through Bab el-Mandeb, the entrance to the Red Sea, 55% less oil was passing than in 2023. Through the Suez Canal and its pipeline, 44% less. Around the Cape of Good Hope, 47% more. All of that is in figure {f:fija} without touching anything, and in Malacca and Hormuz we also see that the largest flows hardly moved.

Always add an **alternative text**, one or two sentences that describe the image for people who use a screen reader. Writing it is also a good test. If you cannot say in two sentences what the chart shows, it is not ready yet.

## Before you hand it in

- [ ] Can the message be understood without touching the chart?
- [ ] Does the hover text say what, how much and compared with what, with units?
- [ ] Do the numbers use the decimal and thousands marks of the reader's language?
- [ ] Did I try it on a phone, and can I scroll down the page without getting stuck?
- [ ] Is the date of the data in view?
- [ ] Is there a static version and an alternative text?
- [ ] Do I know whether the file needs the internet to work?

The second part ends here. We know how to find data, check them, compare them, relate them and decide whether it is worth making them move. Everything we showed, however, had already happened. In an institution the most delicate charts are others, those that speak about what has not happened yet. The next chapter walks into a central bank through that door and draws the inflation of the next two years without promising what nobody knows.

## Exercises

1. Look at the chapter's map for ten seconds without touching it.
    a. Write down what you understood. What is lost if readers never touch it?
    b. Do the same with an interactive chart from the press.
2. The file has data since 2020.
    a. Add the value for each year to the hover text.
    b. Now add a menu to choose the year of comparison. Did it get better or just more complicated?
3. Find data that really are parts of a total, such as exports by product.
    a. Make a treemap and draw the same thing with bars.
    b. Which would you use with five products? And with fifty?

## Further reading

Nieman Lab's note on the 2016 meeting summarises Tse's talk and the reactions it provoked. The article by Hohman and co-authors defends the other side, with examples where interaction teaches what a still figure cannot.

- Hohman, F., Conlen, M., Heer, J. and Chau, D. H. (2020). [Communicating with Interactive Articles](https://distill.pub/2020/communicating-with-interactive-articles/). *Distill*.
- Nieman Lab (2016). [At the Malofiej Infographics World Summit, the best form of storytelling is often static](https://www.niemanlab.org/2016/03/at-the-malofiej-infographics-world-summit-the-best-form-of-storytelling-is-often-static/).

**Data.** U.S. Energy Information Administration (2026): [World Oil Transit Chokepoints](https://www.eia.gov/international/content/analysis/special_topics/World_Oil_Transit_Chokepoints), updated in March 2026 (Panama is reported by fiscal year, and Suez includes the SUMED pipeline); [Short-Term Energy Outlook, December 2026](https://www.eia.gov/outlooks/steo/pdf/steo_full.pdf); and [Brent spot price](https://www.eia.gov/dnav/pet/hist/RBRTED.htm), taken from [github.com/datasets/oil-prices](https://github.com/datasets/oil-prices). Map outlines: [Natural Earth](https://www.naturalearthdata.com/), public domain.

Full code: [ch09.R](code/ch09.R) and [ch09.py](code/ch09.py). Data: [chokepoints.csv](data/chokepoints.csv) and [brent_price.csv](data/brent_price.csv).
