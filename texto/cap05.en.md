# From API to chart {#from-api-to-chart}

How much did sales at Chilean supermarkets rise in September 2023? The question seems to have a single answer. The month is over, the receipts have been issued, and Chile's statistics office, the INE, did the sum. In the series that ended in October of that year, the rise from August was 0.7%, season already set aside.

Whoever consults the same INE series today will find another number for the same month: 2.7%. Almost four times as much. Nobody falsified anything and nobody made a mistake. Between one publication and the other the index changed its base year, corrected data came in, and the seasonal adjustment was calculated again, which uses the whole series, including what came later.

In the previous chapters the data were already there, in a file that someone gave us. In practice you have to go and get them, and go back for them every month. This chapter is about that journey. We are going to write a script that asks a source for a series, saves what it received, checks it and draws it, so that tomorrow it is enough to run it again. Along the way we will learn to be a little distrustful, because official data also change, arrive incomplete or contain errors.

## The past changes too

Let us start by looking closely at the supermarkets. We have the series in two versions, one with data to October 2023 and another to October 2026, and we compare the same months.

<<comparar>>

[[comparar|The same monthly change, according to the version of the series.]]

In figure {f:comparar}, the grey dot is what was known then and the orange one is what is known now. In a few months the two almost touch. In most there is a distance, and the largest is that of September 2023.

These changes are called **revisions**, and they are normal. A statistics office first publishes what it has, because waiting for the perfect figure would be useless to those who have to decide, and improves it when more information arrives. The problem is not that data are revised. The problem is not knowing which version you used.

Two habits follow. The first is to save every download with its date. If someone asks why your 2023 report said 0.7%, you can show them the file from that day. The second is to compare the new download with the previous one. Data added at the end are news. Data that change in the middle are a revision, and sometimes the revision is the news.

There is one case where this stops being tidiness and becomes fairness. If you evaluate a forecast made in 2023, compare it with what was known then. Judging it with the corrected series of 2026 means demanding information that nobody had.

## An address that replies with data

Downloading a file by hand works once. If the chart comes out every month, the download also has to be part of the code, and that is what **APIs** are for. An API is a web address made to be used by a program. You ask it for something in a fixed format and it replies with data, not with a page.

The simplest one possible is an address that always delivers the most recent file. That is how the financial stress index of the Office of Financial Research (OFR), an office of the US Treasury, works. The index gathers 33 market indicators into one daily number. Zero is the normal level, and the higher it is, the more tension there is in the markets. We will use it in the rest of the chapter.

<<datos>>

The function `download` does more than download. It writes the date into the name of the file and, if you already asked for it today, it uses the copy. With that we keep the first habit, and we also avoid bothering the server every time we change a colour. So that you get exactly the same as this chapter, we fixed the date at 29 December 2026. When you use it for real, remove that argument.

The data have arrived, so we can draw them.

<<primero>>

[[primero|The financial stress index, as it comes.]]

Figure {f:primero} already shows something interesting, two very high peaks separated by more than a decade. Whoever receives this image, however, does not know what it measures, whose it is or up to which day it runs. And there is something more worrying. If the download had failed halfway, we would not know either.

## Check before you draw

A download can fail without telling you. The file arrives empty, cut short or with its columns changed, and the program draws whatever is there. So between the download and the chart we put a customs post, with four questions that take a second to answer.

<<revisar>>

The first three are common sense: no missing values, dates in order and without repeats, and a recent last figure. The fourth is the best one. The index is divided into five parts, such as credit and volatility, which must add up to the total. If someone moved a column or a decimal got lost, the sum no longer works.

Economic data are full of equalities like that. Inflation is the weighted sum of its divisions, GDP that of its sectors, and in a balance sheet assets equal liabilities plus equity. When you find one, use it. It is a test that the data themselves give you for free.

The precaution is not theoretical. In 2026 the OFR itself announced that one of its sources had arrived with errors on four days in May, and corrected the series. Whoever downloaded the file that week and did not do it again still has the wrong numbers.

## When the answer comes in parts

The OFR delivers everything at once. Many other sources do not. If you ask for a long series they reply with the first page, just like a search engine, and expect you to ask for the rest. This is the quietest mistake of all, because nothing fails: you receive correct data, only they are a part.

The World Bank is a good example to learn from, because at the beginning of each reply it says how many pages there are in total. You have to read that number and keep asking until you get there.

<<paginas>>

The instruction `world_bank("NY.GDP.PCAP.PP.KD", "CHL")` asks for Chile's GDP per capita. We tested the function with a simulated three-page reply that follows the format in the documentation. The first time you use it with real data, compare a couple of values with those shown on the website, as we did with the income survey in [chapter 3](#choosing-the-form).

## Reading the documentation without getting lost

Every API has its manual, and they tend to be long. Fortunately almost everything you need to know fits in five questions. What is the address, and which part changes with the series and the dates? Does it ask for a key? If it does, the key goes outside the code, as in [chapter 4](#setting-up-the-workshop). In what format does it reply? A CSV is read directly, while a JSON brings the data inside several layers that have to be opened. How much does it deliver at once? And lastly, what does it allow you to do with the data? Being able to download them does not always mean being able to publish them.

Table {t:fuentes} gives the main answers for the sources that appear in this book. Conditions change, so always check the current documentation.

| Source | Key | Format | Watch out for |
|:--|:--|:--|:--|
| Central Bank of Chile | Yes | JSON | Days without data are marked "ND" |
| CMF, Chile's financial regulator | Yes | JSON, XML | Numbers use a decimal comma |
| Chile's pension supervisor | No API | Files | Their structure changes between years |
| INE, Chile's statistics office | No API | Excel | Footnotes sit inside the table |
| World Bank | No | JSON, XML | It replies in pages |
| FRED | Yes | JSON, XML | Terms of use: read those of each series |
| OFR | No | CSV, JSON | Corrections are announced on the page |

Table: (\#tab:c05fuentes) Sources that appear in this book.

The "ND" in the first row hides a classic trap. A day without data is not a zero. If the program turns them into zeros, a public holiday will look like a collapse. FRED, the portal of the Federal Reserve Bank of St. Louis, also deserves a word. It distributes series from many institutions, and the source to cite is the one that produces the data, which is hardly ever FRED. This book does not include its data. If you want a series from there, download it with your own key.

## A chart that writes itself

We have the download, the dated copy and the check. What is missing is the drawing, and with it a new problem. In [chapter 1](#a-chart-is-an-argument) we said that the title should claim something. What does the title claim in a chart that will be redone tomorrow with a figure we do not know yet?

The answer is that the title also has to depend on the data. The function receives the table and the download date, looks at the last value and chooses the sentence.

<<final>>

[[final|The OFR's financial stress index. The code writes the title, the last value and the dates.]]

It is worth separating what is written by hand in figure {f:final} from what is not. The names of the two historical episodes are, because they have already happened: the peak of 29.3 in October 2008, in the middle of the financial crisis, and the jump to 10.3 in March 2020, at the start of the pandemic. The last value, −2.4, the dates in the note and the title are decided by the data. If one day the index turns positive, the title changes. An automatic chart with a fixed title ends up, sooner or later, claiming something false.

With the script ready, all that is missing is someone to run it. On your computer the system's scheduler does it, called `cron` on Mac and Linux and Task Scheduler on Windows. On the web, a service such as GitHub Actions does it. Either way it is best to set a rule beforehand: if the checks fail, the old chart stays where it is and you get a warning. Yesterday's chart with its date in view is better than today's with broken data.

## Before you hand it in

- [ ] Does the script download, save, check and draw, in that order?
- [ ] Is every download saved with its date?
- [ ] Do I know how many rows should have arrived, and up to which day?
- [ ] Is there at least one check that uses a sum or equality in the data?
- [ ] If something fails, is the previous chart kept?
- [ ] Does the note say up to when the data run and when they were downloaded?
- [ ] Will the title still be true if the last figure changes?
- [ ] Did I check the terms of use before publishing?

Let us go back to the supermarkets for a moment. We said that sales rose "from August" and "season set aside", as if both expressions were obvious. They are not. In October 2026 the same series rose and fell at once, depending on how you look at it. The next chapter explains why, and how to choose the comparison.

## Exercises

1. Download the same series twice, one month apart.
    a. Did any figure from the past change? For which months?
    b. Write a function that takes the two versions and returns only the changes.
2. Break the check on purpose.
    a. Delete a column from the file, repeat a date and change a value, each one separately. Which of the four checks detects each case?
    b. Add one point to the total and also to one of its parts. Does any check notice? What would you add?
3. Write `download`, `check_data` and `update_chart` for a series you use at work or in a course.
    a. Which equality can you check?
    b. What are the two or three possible titles, and which figure decides between them?

## Further reading

FRED has a sister site called ALFRED that keeps the old versions of each series. It is the best way to see famous revisions, such as those of US GDP. The OFR's page explains how the index is built and publishes its corrections.

- FRED. [API terms of use](https://fred.stlouisfed.org/docs/api/terms_of_use.html) and [FRED versus ALFRED](https://fred.stlouisfed.org/docs/api/fred/fred_vs_alfred.html).
- Office of Financial Research (2026). [OFR Financial Stress Index](https://www.financialresearch.gov/financial-stress-index/).
- World Bank. [API basic call structures](https://datahelpdesk.worldbank.org/knowledgebase/articles/898581).

**Data.** OFR Financial Stress Index to 25 December 2026. INE (2026), [monthly supermarket sales](https://www.ine.gob.cl/estadisticas-por-tema/comercio-y-servicios/ventas-mensuales-de-supermercados) (in Spanish), spliced series with base years 2014 and 2018.

Full code: [ch05.R](code/ch05.R) and [ch05.py](code/ch05.py).
