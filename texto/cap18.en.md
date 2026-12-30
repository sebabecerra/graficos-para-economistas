# Final project {#final-project}

This chapter does not teach a new technique. It asks for something you may not have done yet, a complete report of your own. It is **one page** long, and not for convenience. On one page there is nowhere to hide a chart that adds nothing.

This is the result we are aiming for. It is made only with data that have already appeared in the book.

[[pagina|A one-page report, generated entirely by a program.]]

Yours does not have to look like it. It can be about your town, your degree, a football team or the price of bread. It has to meet three conditions: it answers a question, it can be rebuilt with a single command, and someone who never studied economics understands it.

## The question

Almost everyone starts from the data they have at hand, and the result is a collection of unrelated charts. Start from a question somebody cares about. Ours was: *oil rose a lot in 2026, how unusual was that and what was it connected to?*

A good question for a project like this is easy to recognise. It can be written in one line, its answer could go either way, and there are public data to settle it. "The Chilean economy" is not a question. "Did rents rise more than wages?" is.

Before writing any code, also write down **what answer you expect**. At the end it will tell you whether you learned something.

## Three messages

Three ideas fit on a page. Write them as full sentences, with a verb, before you draw. They are the titles of your charts. These were ours.

1. No year had started like this since 1988.
2. Inflation in Chile left the range.
3. The exposed shipping passage was one of the largest in the world.

Now run the test that saves the most reports. Read only the three sentences, in order. Do they tell something? Is one of them unnecessary? While building this page we left out the dollar in reais and in yen, which has an interesting chart in chapter 15 and does not help answer this question. Removing a chart that took work hurts, and it almost always improves the page.

## The data, and the figures apart

Each message needs its source. Write down where each file comes from, up to what date it runs and whether you may publish it.

<<datos>>

Then comes a step that saves many errors. We compute **in a single place** every figure that will appear on the page. The rest of the program takes them from there, and if something looks odd you know where to look.

<<cifras>>

The average price went from 69 to 96 dollars. That backs the word "expensive" in the headline. A headline is a claim too, and it needs its number even if it does not show it.

Two sentences remain to be checked, the ones that say "more than" and "the highest since".

<<comprobar>>

In no previous year had Brent risen more than 72.4% within the first 66 trading days, and in 2026 it reached 125%. The last time inflation stood at 4.8% or more was March 2025. Both sentences hold.

## The page

Paper first. Draw a rectangle and divide the space according to how much each message matters. In ours the first takes almost half and the other two share what is left. The three large figures at the top are for someone who will look for only five seconds.

In code, first the parts that repeat.

<<piezas>>

And then the assembly. It is long, but there is nothing in it we have not seen: the grey lines from chapter 15, the target band from chapter 10 and the bars from chapter 3.

<<pagina>>

Colours do a job here. Orange is oil, blue is inflation and black is Hormuz, both in the figure at the top and in its chart below. The reader joins the two parts without reading a legend.

Look at the footnote. It says that oil and inflation are shown *together, not as cause and effect*. Putting two charts on the same page suggests that one explains the other. That may be true, because oil moves the price of petrol. But this report does not prove it, and Chilean inflation also depends on the dollar, on food and on demand. The honest thing is to say so right there.

::: {.aviso}
**The page has a flaw we left in on purpose.** The figures change by themselves when new data arrive, but "7 April", "March 2025" and "in February" are written by hand in the text. Next month they could be false. With the functions from [chapter 17](#publish-it-well) you know how to fix it, and that is the first exercise.
:::

## The review

Before showing it, review it yourself with this table. It gathers what matters from the lists in every chapter. Give each row 0 to 2 points.

| | 0 | 1 | 2 |
|:--|:--|:--|:--|
| **Message** | Titles name topics | Some make a claim | All three read in a row and tell something |
| **Form** | The chart closest to hand | It works | It is the one that best answers *that* question |
| **Data** | No source or no date | With a source | With source, cut-off date and permission |
| **Honesty** | Suggests more than it proves | Correct if read carefully | Says what is not known |
| **Reading** | It has to be explained | Understood with effort | Understood on its own, in black and white too |
| **Code** | There are manual steps | Runs on my computer | Runs on someone else's |

With 9 points or more, publish it. If any row has a zero, fix that one before improving the others.

Then comes the review you cannot do. Give the page to someone who is not an economist, wait a minute, take it away and ask what it said. What they tell you is your report. What you thought you had written no longer matters.

## Five minutes

Sooner or later you will have to present it. A simple order helps.

1. **The answer**, in the first sentence. "The year started like no other in almost four decades of data."
2. **How to read** the main chart, before saying what it shows. "Each grey line is a year. The orange one is this one."
3. **The evidence**, one chart per message, one minute each.
4. **What we do not know.** Said by you, it sounds serious. Said by someone in the audience, it does not.
5. **What would change** the conclusion, or what to watch next month.

Do not read the slide aloud. The audience reads it faster than you do.

## Before you hand it in

- [ ] Does the question fit on one line?
- [ ] Does each chart answer a part of it, with none left over?
- [ ] Do all the figures on the page come from the same place?
- [ ] Did I check every "more than", "never" and "since"?
- [ ] Can the page be rebuilt with a single command?
- [ ] Did someone who is not an economist tell me the three messages?

## To finish

We began this book by saying that a chart is an argument. We have seen lines, dots, maps, fans, funnels and networks, and none of them was the important part. What repeated itself in every chapter was a way of working. First the question. Then the form that answers it, the calculation that checks the title, and the care to say what is not known.

Programs will change. Much of the code in these pages will be written differently in a few years, or a machine will write it. Deciding what is worth showing, and answering for it, will still be your job.

Now close the book and make one.

## Exercises

1. Change the messages of the three figures so that the dates also come from the data. Test it by removing the last month of inflation.
2. Make a second version of the page with half the elements. Which one does a friend prefer?
3. Write the same report for a twelve-year-old. Which chart survives?
4. **The project.** Hand in a folder with the data, a program, the page and a text file with the question, the sources and what you could not find out. Ask someone else to run it without help.

## Further reading

Two books to keep close when this one falls short. The first is about telling stories with data at work, and the second is the clearest reference we know on what makes a chart good. Schwabish wrote his article with economists in mind.

- Knaflic, C. N. (2015). *Storytelling with Data*. Wiley.
- Schwabish, J. A. (2014). [An Economist's Guide to Visualizing Data](https://doi.org/10.1257/jep.28.1.209). *Journal of Economic Perspectives*, 28(1).
- Wilke, C. O. (2019). [Fundamentals of Data Visualization](https://clauswilke.com/dataviz/). O'Reilly.

**Data.** Oil and passages: EIA. Inflation: INE.

Full code: [ch18.R](code/ch18.R) and [ch18.py](code/ch18.py). Data: [daily_prices.csv](data/daily_prices.csv), [cpi_chile.csv](data/cpi_chile.csv) and [chokepoints.csv](data/chokepoints.csv).
