# Setting up the workshop {#setting-up-the-workshop}

In 2010, the economists Carmen Reinhart and Kenneth Rogoff published an article on public debt and growth. They found that countries with debt above 90% of GDP grew, on average, by −0.1% a year. Those were years of crisis, governments were debating how much to cut, and the figure was quoted again and again.

Three years later, Thomas Herndon, a graduate student at the University of Massachusetts Amherst, tried to obtain the same number as an exercise for a course, and could not. He asked the authors for their spreadsheet, they sent it to him, and when he opened it he found a formula that averaged fewer rows than it should have. Five countries had been left out: Australia, Austria, Belgium, Canada and Denmark. Together with his professors Michael Ash and Robert Pollin, Herndon corrected that mistake, and also objected to which data had been excluded and how each country was weighted. By their calculation the average was 2.2% and not −0.1%. Reinhart and Rogoff acknowledged the spreadsheet error and defended the rest of their decisions.

What people tend to remember from that story is the wrong formula. We are interested in another part of it. The mistake was in plain sight for years and nobody saw it, because it was inside a file that nobody else had opened. And it could be corrected because the authors shared it. If the spreadsheet had been lost, we would still be arguing.

A chart that nobody can redo is a photograph. One that can be redone with a single instruction is a tool: somebody else can check it, and next month, when the new figure arrives, it still works. In this chapter we set up the workshop that makes the second kind possible. You do not need to know much about computers. You need to take up a few habits and keep them.

## A file that only works today

Almost all of us started with a file like this one. It sits on the desktop and is called `final_chart_v3_really_final`.

```r
setwd("C:/Users/ana/Desktop/stuff")
data <- read.csv("new rate (2).csv")
# in Excel I changed the commas to points and deleted two rows
plot(data$date, data$rate, type = "l")
```

The code runs and the chart comes out. But it runs on that computer, and only while its owner remembers every step. The first line points to a folder that does not exist anywhere else. The second reads a file whose name does not say where it came from or when. The third confesses a change made by hand, which is impossible to repeat because we do not know which two rows they were. And nowhere does it say what has to be installed.

We are going to redo that job with the same data and solve each problem as it comes up. At the end you will have a complete project, which you can also [download here](code/rate-workshop.zip) to look at while you read. It has everything except the data, and putting them in will be your first job.

## The data as they arrived

The **monetary policy rate** is the interest rate that the Central Bank of Chile sets to keep inflation close to its target. We take its changes since it began to fall, in 2023. There are 14 rows, and we copied them just as the Central Bank shows them, with month names in Spanish and a decimal comma. The last one comes from the press release of 15 December 2026, and as in the others we use the business day after the meeting, which is when it takes effect.

<<datos>>

Now it is your turn. The Central Bank's terms of use require permission to distribute its material, so the project comes with an empty `data/raw/` folder. Open a text editor, type `fecha;tpm` on the first line and then the 14 rows of the table, with a semicolon between the date and the rate. The second line looks like this: `31 Jul 2023;10,25`. Save it in that folder as `policy_rate_raw.csv`. It takes five minutes, and from here on you will not type another figure by hand in this chapter.

A person reads that table without trouble. For R or Python they are letters, not dates or numbers, and you cannot draw with letters. What follows is a small decision on which everything else depends: do we fix the file, or do we fix the data *after* reading them?

If we open the file and change the commas by hand, the original disappears and the change leaves no record. That is why the rule of the workshop is that **raw data are never touched**. They are kept as they arrived, and every fix is written in code.

<<limpiar>>

The last lines do something we rarely do in a spreadsheet, which is to doubt. After cleaning, the code checks that nothing is missing, that the dates are in order, and that the rates have reasonable values and move in quarters of a point. If something does not add up, it stops. With 14 rows it looks excessive. The day someone types 525 instead of 5.25, you will be glad that the program stops before the chart reaches a meeting. A check like that, on how many countries went into the average, would have flagged the spreadsheet error of 2010.

## The chart, and a mistake that is not in the code

With the data clean we can draw. It is a time series, so we ask for a line, as we learned in [chapter 3](#choosing-the-form).

<<primero>>

[[primero|The monetary policy rate, with the points joined by a line.]]

Figure {f:primero} joins each decision to the next with a diagonal, and so it suggests that the rate rose little by little during 2026. That did not happen. It spent a whole year at 4.5% and changed in one day. A line assumes that between two data points there are values in the middle, and that is true of inflation or employment, not of a rate that is decided in a meeting.

The right form is a staircase. Each step begins on the day the new rate takes effect and lasts until the next decision.

<<final>>

[[final|The same rate, drawn as what it is: decisions that hold until the next one.]]

Figure {f:final} shows what the diagonal was hiding. Between 2023 and 2024 there were many short steps, one after another. Then the changes became less frequent, and the last long stretch ends in a rise. No package warns you about this mistake, because the code of the first version was also correctly written.

## A folder with fixed places

Now let us tidy up what we have: some raw data, some clean data, two steps of code and an image. Each thing will have its place.

```
rate-workshop/
├── README.md           what it is and how to run it
├── run.R               the only command
├── run.py              the same, in Python
├── requirements.txt    Python packages
├── .env.example        which key is needed, without the key
├── .gitignore          what Git must not keep
├── code/
│   ├── 0_download      optional, uses the API
│   ├── 1_clean         from raw to clean
│   └── 2_chart         from clean to charts
├── data/
│   ├── raw/            as they arrived, never touched
│   └── clean/          written by the code
└── charts/             the result
```

The steps are numbered because nobody should have to guess the order. Paths inside the code are always relative to the folder, `data/raw/...` and never `C:/Users/...`, and so the project works wherever you copy it.

There is a quick test to find out whether the folder is healthy. Delete `clean` and `charts` and run everything again. If they come back the same, the project stands on its own. If something does not return, there was a step done by hand and you have just found it.

## The programs we use

Your computer needs R, which you can download from [CRAN](https://cran.r-project.org), or Python, from [python.org](https://www.python.org/downloads/). You do not need both. Choose one and use the tabs in this book to look at the other when you are curious. To write code, pick an editor and stay with it: [RStudio](https://posit.co/download/rstudio-desktop/) is comfortable for R, and [VS Code](https://code.visualstudio.com) or [Positron](https://positron.posit.co) work for both languages.

On top of that come **packages**, pieces of code made by others, such as ggplot2 or pandas. Packages change. A chart that comes out perfectly today may fail two years from now because a function changed its name. The solution is to write down which version you used, so that somebody else, or you in the future, can install the same one. That set of versions is called an **environment**.

:::: {.tabs}

::: {.tab data-lang="R"}

```r
install.packages("renv")
renv::init()       # once: creates an environment for this project
renv::snapshot()   # records the versions in renv.lock
renv::restore()    # on the other computer: installs the same ones
```

:::

::: {.tab data-lang="Python"}

```bash
python -m venv .venv                   # once: creates the environment
source .venv/bin/activate              # on Windows: .venv\Scripts\activate
pip install -r requirements.txt        # installs what the project asks for
pip freeze > requirements-pinned.txt   # records the exact versions
```

:::

::::

The example project includes the list of Python packages. In R it only needs ggplot2, so we leave `renv` for the exercises.

## The history of the project

The name `final_chart_v3_really_final` is an attempt to keep a history. It exists because someone was afraid of losing the previous version. **Git** does that same job in an orderly way: it keeps each version with a date, an author and an explanation, and lets you go back to any of them.

If you work alone, four instructions are enough.

```bash
git init                                # once per project
git add .                               # choose what to save
git commit -m "Add the December rate"   # save it, and say why
git log --oneline                       # look at the history
```

The valuable part is the message. "Fix the October date, it applied from the 18th" saves an afternoon for whoever reads it a year from now, who will probably be you. "Changes" is of no use to anyone.

In a team there is one more habit: nobody edits the good version directly. Each person works on a copy, which is called a **branch**, and someone else reviews it before it is merged. That is what was missing in the story that opened the chapter, a second pair of eyes on the calculation and not only on the result.

```bash
git switch -c new-december-figure   # your working copy
git push -u origin new-december-figure
```

Not everything should be kept in Git. Very large data, results that can be redone and keys are listed in the file `.gitignore`, which tells it what to skip.

## Keys go somewhere else

Copying 14 rows by hand is fine once. For a daily series it is better for the program to ask the Central Bank for the data directly, through a web address for programs that is called an API and that we will see in the [next chapter](#from-api-to-chart). The service asks for a personal key, and with it comes a new risk. That key is like the one to your email. If you write it in the code, everyone who receives the code receives the key.

The way out is to keep it on the computer and not in the project. The program looks for it in an **environment variable**, a value that the system remembers and that any program can look up by name.

<<clave>>

Here the variable is called `BDE_TOKEN`. In R you define it in a file called `.Renviron`. In Python, before running, with `export BDE_TOKEN=...` on Mac or Linux and `$env:BDE_TOKEN="..."` in PowerShell. The project's `.env.example` file tells others what is missing without revealing anything.

You get the key with an account at the Central Bank's Statistics Database: you have to enable the API and copy the "Apikey Token" from My Account. It lasts one year. This step is optional in the project. We tested the function with a simulated reply that follows the format in the documentation, not with a real key, so check the first result you download with care.

::: {.aviso}
**If you uploaded a key to Git, deleting it is not enough.** It is still in the history, in view of anyone who knows how to look. Renew it at once on the site that gave it to you and then clean the repository. Watch error messages and screenshots too: in this API the key travels inside the web address.
:::

## A single instruction

All the pieces come together in one file that runs the steps in order, from the raw data to the image.

:::: {.tabs}

::: {.tab data-lang="R"}

```bash
Rscript run.R
```

```{.salida}
Done: charts/rate-r.png
```

:::

::: {.tab data-lang="Python"}

```bash
python run.py
```

```{.salida}
Done: charts/rate-py.png
```

:::

::::

The real test is still missing. "It works on my computer" proves nothing, because your computer remembers things you forgot. Unzip the project in a new folder, better still on another machine, follow your own `README.md` to the letter and see where it falls over.

We did it with this one, and it fell over. The first R version of the Spanish project stopped at the word "aquí". The test computer was not set up to read accents, and we had asked R to translate the file. Removing that instruction was enough. On a well-configured computer the problem does not show, and that is precisely why we would not have discovered it without leaving our own.

## Before you hand it in

- [ ] Does the whole project run with one instruction?
- [ ] Are all paths relative to the folder?
- [ ] Are the raw data intact, and is it known where they came from and when?
- [ ] Can I delete the clean data and the charts, and get them back?
- [ ] Does the code stop if the data come in wrong?
- [ ] Is there a list of packages with their versions?
- [ ] Are keys absent from the code and from the Git history?
- [ ] Did I try it in a new folder following only the README?

With this the foundations are complete. We know what we want to say, which forms are easy to read, which one suits each question, and how to leave the work in a state that others can repeat. All of it with data that someone had already handed us. In the second part we go out and get them, and the first surprise is that an official figure can change after it has been published.

## Exercises

1. Give the example project, or one of your own, to another person.
    a. Write down every question they ask you. Each one is a pending fix.
    b. Correct the `README.md` until a third person does not need to ask.
2. Break the project on purpose.
    a. In the raw data, change a 5,25 to 525 and run it. What happens?
    b. Repeat a date. Does the error message tell you what to check? Improve it.
    c. Write a check that would have detected the five rows missing from the 2010 spreadsheet.
3. Take a chart you made months ago and put it into this structure.
    a. How long did it take you to find out where the data came from?
    b. Did you find any step done by hand?
4. In R, run `renv::init()` inside the example project. Which files appeared, and which should be kept in Git?

## Further reading

The article by Herndon, Ash and Pollin (2014) is a complete lesson in how to check someone else's result, and it shows that the spreadsheet formula was only one part of the disagreement. The introduction to renv calmly explains what we squeezed into four lines here.

- Herndon, T., Ash, M. and Pollin, R. (2014). [Does high public debt consistently stifle economic growth? A critique of Reinhart and Rogoff](https://doi.org/10.1093/cje/bet075). *Cambridge Journal of Economics*, 38(2), 257-279. First version, from 2013, at the [Political Economy Research Institute](https://peri.umass.edu/publication/does-high-public-debt-consistently-stifle-economic-growth-a-critique-of-reinhart-and-rogoff/).
- Posit. [Introduction to renv](https://rstudio.github.io/renv/articles/renv.html).
- Reinhart, C. M. and Rogoff, K. S. (2010). [Growth in a Time of Debt](https://doi.org/10.1257/aer.100.2.573). *American Economic Review*, 100(2), 573-578.

**Data.** Central Bank of Chile: [monetary policy rate, table with effective dates](https://si3.bcentral.cl/estadisticas/Principal1/enlaces/Informes/BOLETIN/listado/BB032_2_g_Coment.pdf) (in Spanish), [press release of the December 2026 meeting](https://www.bcentral.cl/web/banco-central/content/-/detalle/prensa/comunicados-rpm/comunicado-rpm-diciembre-2026) (in Spanish), [API documentation](https://si3.bcentral.cl/estadisticas/Principal1/Web_Services/documentacion_en.html) and [access](https://si3.bcentral.cl/estadisticas/Principal1/Web_Services/acceso_api_en.html).

Example project: [rate-workshop.zip](code/rate-workshop.zip). Chapter code: [ch04.R](code/ch04.R) and [ch04.py](code/ch04.py).
