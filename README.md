![Introduction to plotnine](images/101_1_intro_banner.png)

# Data Viz with AI and plotnine

**Learn to think in layers, then let AI do the typing.**

Ask an AI for a chart and you'll get one. Whether it's the *right* one is still your job. This free course teaches you to sketch a chart in plain English, get AI to build it, and catch it when it's confidently wrong.

It's built on [plotnine](https://plotnine.org), a Python library where every chart is a stack of layers. Data at the bottom, then points, then a trend line, then labels. Each layer has a job, and any layer without a job gets fired.

**Who it's for:** Python programmers and vibe coders alike. You don't need any Python or Altair experience. Every idea comes with a picture, and reading the code is optional.

**By the end, you'll be able to:**

1. Sketch a chart idea in plain English and ask AI to build it
2. Spot a misleading chart and tell AI exactly what to fix
3. Decide when to use plotnine for a report, article, or presentation

## Course map

Click a badge to run a notebook in Google Colab (free, nothing to install), or open the HTML version to just read.

| # | Notebook | What you'll learn | Run it | Read it |
|---|---|---|---|---|
| 101 | [Introduction to plotnine](101_introduction_to_plotnine.ipynb) | The grammar of graphics in pictures, where plotnine came from, how it compares with Altair and friends, 10 fundamental charts, and how swapping one layer answers a new question. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ThatShelbs/data_viz_with_ai_and_plotnine/blob/main/101_introduction_to_plotnine.ipynb) | [HTML](portables/101_introduction_to_plotnine.html) |
| 102 | [Better Charts, One Layer at a Time](102_better_charts_one_layer_at_a_time.ipynb) | 10 design principles as before-and-after pairs. Each pair changes exactly one thing, so you can see which decision made the difference. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ThatShelbs/data_viz_with_ai_and_plotnine/blob/main/102_better_charts_one_layer_at_a_time.ipynb) | [HTML](portables/102_better_charts_one_layer_at_a_time.html) |
| 103 | [Effective AI Prompting](103_effective_ai_prompting_with_plotnine.ipynb) | Weak and strong prompts for 10 chart types, plus short follow-ups that fix specific mistakes, like counting rows when you asked for total sales. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ThatShelbs/data_viz_with_ai_and_plotnine/blob/main/103_effective_ai_prompting_with_plotnine.ipynb) | [HTML](portables/103_effective_ai_prompting_with_plotnine.html) |
| 201 | [Beyond Averages](201_beyond_averages_with_plotnine.ipynb) | What averages hide, and the layers that reveal it: jittered points, violins, intervals. Also when the plain bar chart wins. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ThatShelbs/data_viz_with_ai_and_plotnine/blob/main/201_beyond_averages_with_plotnine.ipynb) | [HTML](portables/201_beyond_averages_with_plotnine.html) |
| 202 | [From First Draft to Publication](202_from_first_draft_to_publication_with_plotnine.ipynb) | One messy chart, 5 editorial decisions, and 2 finished versions: one for a slide, one for an article. | [![Open In Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/ThatShelbs/data_viz_with_ai_and_plotnine/blob/main/202_from_first_draft_to_publication_with_plotnine.ipynb) | [HTML](portables/202_from_first_draft_to_publication_with_plotnine.html) |

New here? Start at 101. Already know ggplot2 or plotnine? Try 102 and 201 first.

GitHub shows HTML files as code. To read one, open it, click **Download raw file**, then double-click the file on your computer. It works offline, charts included.

### Coming soon on Gumroad

| # | Title | What it covers |
|---|---|---|
| 301 | Building a plotnine Skill | Build a basic AI skill that makes plotnine charts your way |
| 302 | Using plotnine in Data Science and ML | 15 charts, 5 each for exploration, classification, and regression, each tied to a business decision |
| 303 | Building a Chart Style Guide with plotnine | Turn a favorite chart into a reusable theme and apply it across a report |
| 999 | Shelb's plotnine Skill | A ready-to-use advanced skill for your AI assistant |

## Quick start on your own computer

Click the green **Code** button, choose **Download ZIP**, unzip it, and double-click the launcher for your computer:

| Computer | Launcher | Good to know |
|---|---|---|
| Windows | `start_jupyter.bat` | It also makes a **Start Jupyter** shortcut. Copy it to your desktop if you like |
| Mac | `start_jupyter.command` | If your Mac blocks it, open **System Settings**, then **Privacy & Security**, scroll down, and click **Open Anyway** |
| Linux | `sh start_jupyter.command` | Run it in a terminal from this folder |

The launcher does three things:

1. Installs [uv](https://docs.astral.sh/uv/), which manages Python for this course, if you don't have it
2. Installs the course packages into a private `.venv` folder
3. Opens JupyterLab in your browser

The first run takes a few minutes. Keep the black window open while you work, and close it when you're done.

Prefer typing? [Install uv](https://docs.astral.sh/uv/getting-started/installation/), then run these two commands from this folder:

```powershell
uv sync
```

```powershell
uv run jupyter lab
```

## What's in the repo

```text
101_ ... 202_*.ipynb   the course notebooks (start here)
portables/             each notebook as one HTML file that opens anywhere
images/                banners, diagrams, and every chart, numbered in notebook order
datasets/              every dataset as .csv and .parquet
scripts/               small helpers that rebuild the datasets, banners, and diagrams
start_jupyter.bat      double-click launcher for Windows
start_jupyter.command  launcher for Mac and Linux
pyproject.toml         the Python packages the course uses
```

<details>
<summary>Rebuilding things from scratch</summary>

Datasets, banners, and diagrams:

```powershell
uv run python scripts/build_datasets.py
```

```powershell
uv run python scripts/make_banners.py
```

```powershell
uv run python scripts/make_diagrams.py
```

Run a notebook from a clean kernel, then refresh its HTML version:

```powershell
uv run jupyter nbconvert --to notebook --execute --inplace 101_introduction_to_plotnine.ipynb
```

```powershell
uv run jupyter nbconvert --to html --embed-images --output-dir portables 101_introduction_to_plotnine.ipynb
```

</details>

## Datasets and credits

| Dataset | One row is | Source |
|---|---|---|
| `bob_ross` | One thing (from a list of 18) painted in one of the 403 episodes in the original run of *The Joy of Painting*. Six episodes have nothing on the list, so divide by 403, not by the episodes you can count here | [FiveThirtyEight](https://github.com/fivethirtyeight/data/tree/master/bob-ross), CC BY 4.0 |
| `park_visits` | One month of recreation visits at one of 63 U.S. national parks, 1979 to 2025. Some parks start later, and a few have missing or all-zero years | [National Park Service](https://www.nps.gov/subjects/socialscience/visitor-use-statistics.htm), U.S. government data |
| `old_faithful` | One eruption of the Old Faithful geyser, and the wait until the next | [R datasets](https://stat.ethz.ch/R-manual/R-devel/library/datasets/html/faithful.html), via plotnine |
| `squirrels` | One squirrel sighting in Central Park, October 2018 | [2018 Central Park Squirrel Census](https://data.cityofnewyork.us/d/vfnx-vebw), NYC Open Data |
| `kyoto_blossoms` | One year's peak cherry blossom date in Kyoto, going back to 812 | [Yasuyuki Aono, via Our World in Data](https://ourworldindata.org/grapher/date-of-the-peak-cherry-tree-blossom-in-kyoto), CC BY 4.0 |
| `mammal_sleep` | One mammal species, with its sleep and body weight | [Savage and West (2007)](https://ggplot2.tidyverse.org/reference/msleep.html), via plotnine |
| `diamonds` | One round-cut diamond | [ggplot2](https://ggplot2.tidyverse.org/reference/diamonds.html), via plotnine |
| `meat_production` | One year of U.S. production of one kind of meat | USDA, via plotnine |
| `datasaurus` | One dot in one of 13 tiny datasets that share the same averages | [Matejka and Fitzmaurice (2017)](https://www.research.autodesk.com/publications/same-stats-different-graphs/), via [datasauRus](https://github.com/jumpingrivers/datasauRus), MIT |
| `python_viz_libraries` | One Python charting library | GitHub and [pypistats.org](https://pypistats.org/), snapshot taken December 23, 2026 |
| `plant_shop` | One line on a receipt from *Frond of You*, a plant shop that doesn't exist | Synthetic, made by `scripts/build_datasets.py` |

## Keep learning

1. [plotnine documentation](https://plotnine.org) and its [gallery](https://plotnine.org/gallery/)
2. [ggplot2: Elegant Graphics for Data Analysis](https://ggplot2-book.org/), free online. It's written for R, but nearly every idea carries over
3. [Fundamentals of Data Visualization](https://clauswilke.com/dataviz/) by Claus O. Wilke, free online
4. The sister course, [Data Viz with AI and Vega-Altair](https://github.com/ThatShelbs/data_viz_with_ai_and_vega_altair), for interactive charts

## License

The notebooks, code, and images are released under the [MIT License](LICENSE). The datasets keep their original licenses, listed in [Datasets and credits](#datasets-and-credits).
