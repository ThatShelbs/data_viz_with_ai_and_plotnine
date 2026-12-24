# CLAUDE.md

Guidance for Claude Code when working in this repository.

## Project Purpose

This is an AI-first Python course for plotnine. It's for Python programmers and vibe coders alike. No Python or Altair experience required. Reading the code is optional.

Teach the grammar of graphics through pictures. Start with a question, build a chart one layer at a time, and show what each change helps the reader see. Use fresh datasets and examples so people who took the Altair course learn something new.

By the end, learners should be able to:

- Sketch a chart idea in plain English and ask AI to build it.
- Spot a misleading chart and tell AI exactly what to fix.
- Decide when to use plotnine for a report, article, or presentation.

## Project Methodology

- Teach in Jupyter notebooks. Use Markdown for lessons, fenced `text` blocks for copyable AI prompts, and Python cells for runnable code. GitHub strips `<textarea>` boxes from notebook previews.
- Show the chart before explaining the syntax. When introducing a layer, let readers see the chart with and without it.
- Give each notebook a clean, consistent banner with its actual title. Add diagrams when they make a concept easier to grasp.
- Manage Python with `uv`. Save every chart in `images/` and make sure it displays in the notebook and portable HTML export.
- Link each public notebook to Colab from the README.

## Project Rules

- Start with an interesting dataset and a question worth answering. Explain what one row represents and what each mark on the chart represents.
- Make every layer earn its place. If a trend line, label, or splash of color adds nothing, take it out.
- Prefer Viridis and Inferno for ordered values. Use a few distinct colors for categories. Try small multiples when a legend gets crowded.
- Sort deliberately, label directly when practical, and avoid overlapping or angled text. Keep scales comparable across panels when readers need to compare magnitudes.
- Check counts, summaries, grouping, and axis limits against the data. A beautiful chart can still be confidently wrong.
- Keep Python short and readable. Write plotnine layers on separate lines inside parentheses. Skip abstractions unless they make the lesson easier to follow.
- Write like a human. Cut filler, avoid em dashes, and work in the occasional joke. Use lists of 3, 5, 10, or 15 when they fit.
- Apply the Walmart parking lot test. If someone found the printed lesson in the parking lot, could they follow it without running a single cell?
- Research factual claims, credit datasets, and link to useful further reading.
- Before finishing, run each changed notebook from a clean kernel. Check the charts, image paths, HTML exports, and Colab links.

## Repository Layout

- `README.md` covers the course map, quick start, and Colab links.
- `datasets/` holds local CSV and Parquet copies of imported, synthetic, and added datasets.
- `images/` holds banners, diagrams, and charts in notebook order, starting with `101_1_intro_banner.png`.
- `portables/` holds one standalone HTML export per notebook.
- `scripts/` holds small helpers for rebuilding datasets, banners, and diagrams.
- `start_jupyter.bat` and `start_jupyter.command` install uv if needed, run `uv sync`, and open JupyterLab in the repo. Keep the Windows shortcut gitignored and use `images/jupyter_logo.ico`. Preserve CRLF for Windows and executable LF scripts for Mac/Linux.

## Public Course

- **101** `101_introduction_to_plotnine.ipynb` introduces plotnine, its ggplot2 roots, and how it compares with Altair and other Python libraries. Build 10 fundamental charts. Show how the same data can answer a different question by changing just one layer.
- **102** `102_better_charts_one_layer_at_a_time.ipynb` teaches 10 design principles through before-and-after charts. Change one thing at a time so readers can see which decision made the difference.
- **103** `103_effective_ai_prompting_with_plotnine.ipynb` pairs weak and strong prompts for 10 chart types. Include follow-up prompts that fix specific mistakes, like counting rows when the reader asked for total sales.
- **201** `201_beyond_averages_with_plotnine.ipynb` explores what averages hide. Compare simple charts with layered alternatives such as jittered points over box plots, violins with medians, and estimates with uncertainty intervals. Explain when the simpler chart wins.
- **202** `202_from_first_draft_to_publication_with_plotnine.ipynb` takes one messy chart through 5 editorial decisions covering facets, color, annotations, typography, and layout. Finish with versions for a slide and an article. Show both at their intended size.

## Coming Soon on Gumroad

List these in the README only. Keep the paid material out of the public repo.

- `301_building_a_plotnine_skill.ipynb` teaches readers to build a basic AI skill for plotnine.
- `302_using_plotnine_in_ds_ml.ipynb` covers 15 charts, 5 each for exploration, classification, and regression. Tie each chart to a business decision.
- `303_building_a_chart_style_guide_with_plotnine.ipynb` turns a favorite chart into a reusable theme and applies it across a report.
- `999_shelbs_plotnine_skill/` includes a ready-to-use advanced `SKILL.md`.
