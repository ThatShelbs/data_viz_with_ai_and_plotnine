# Draws the opening banner for every notebook and saves it to images/.
# Run from the repo root:  uv run python scripts/make_banners.py
#
# Drawn with matplotlib, which plotnine already installs. The doodle on the right is
# the course in one picture: points, then a trend, then a highlight, one layer at a time.
# To add a notebook, add one entry to BANNERS and run the script again.

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, Rectangle

plt.rcParams["font.family"] = ["Segoe UI", "Helvetica Neue", "Arial", "DejaVu Sans"]
plt.set_loglevel("error")

BANNERS = [
    ("images/101_1_intro_banner.png", "101", "Introduction\nto plotnine",
     "Meet the library that builds charts like sandwiches."),
    ("images/102_1_better_charts_banner.png", "102", "Better Charts,\nOne Layer at a Time",
     "10 principles. Each one changes exactly one thing."),
    ("images/103_1_ai_prompting_banner.png", "103", "Effective AI Prompting\nwith plotnine",
     "Say what you mean, get the chart you meant."),
    ("images/201_1_beyond_averages_banner.png", "201", "Beyond Averages\nwith plotnine",
     "The average hides things. Let's go look for them."),
    ("images/202_1_publication_banner.png", "202", "From First Draft to\nPublication with plotnine",
     "One messy chart, 5 decisions, 2 finished versions."),
]

INFERNO = plt.get_cmap("inferno")
VIRIDIS = plt.get_cmap("viridis")

for path, number, title, tagline in BANNERS:
    fig = plt.figure(figsize=(16, 4.4), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, 1600), ylim=(0, 440))
    ax.axis("off")

    # Dark background with a viridis stripe along the bottom
    ax.add_patch(Rectangle((0, 0), 1600, 440, color="#101427"))
    ax.imshow(np.linspace(0, 1, 400).reshape(1, -1), cmap=VIRIDIS, extent=(0, 1600, 0, 14), aspect="auto", zorder=2)

    # Words on the left
    ax.text(80, 372, "DATA VIZ WITH AI + PLOTNINE", fontsize=17, weight="bold", color="#FCA50A", va="center")
    ax.add_patch(FancyBboxPatch((88, 306), 170, 28, boxstyle="round,pad=8", color="#35B779", lw=0))
    ax.text(173, 320, f"NOTEBOOK {number}", fontsize=15, weight="bold", color="#101427", ha="center", va="center")
    ax.text(80, 192, title, fontsize=44, weight="bold", color="white", va="center", linespacing=1.15)
    ax.text(80, 62, tagline, fontsize=21, color="#C9CDE3", va="center")

    # Three see-through sheets on the right, stacked like plot layers
    sheets = [(980, 60, "data"), (1070, 100, "+ points"), (1160, 140, "+ trend")]
    x = np.linspace(20, 300, 13)
    y = 40 + 0.42 * x + 22 * np.sin(x / 26)
    for i, (left, bottom, label) in enumerate(sheets):
        ax.add_patch(FancyBboxPatch((left, bottom), 340, 210, boxstyle="round,pad=0,rounding_size=14",
                                    facecolor="#1C2340", edgecolor="#5B658F", lw=1.5, alpha=0.93, zorder=3 + i))
        for line in (55, 105, 155):
            ax.plot([left + 18, left + 322], [bottom + line] * 2, color="#333C63", lw=1, zorder=3.1 + i)
        ax.text(left + 14, bottom + 190, label, fontsize=13, color="#C9CDE3", va="center", zorder=3.2 + i)
        if i >= 1:
            ax.scatter(left + x, bottom + y, s=70, c=VIRIDIS(np.linspace(0.25, 1, 13)), zorder=3.4 + i)
        if i == 2:
            ax.plot(left + x, bottom + 40 + 0.42 * x, color=INFERNO(0.72), lw=4, zorder=3.3 + i)

    fig.savefig(path)
    plt.close(fig)
    print("saved", path)
