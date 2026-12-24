# Draws the concept diagrams used in the notebooks and saves them to images/.
# Run from the repo root:  uv run python scripts/make_diagrams.py

import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyBboxPatch, Polygon

plt.rcParams["font.family"] = ["Segoe UI", "Helvetica Neue", "Arial", "DejaVu Sans"]
plt.set_loglevel("error")

INK, MUTED, CARD, LINE = "#1F2937", "#5B6472", "#F6F7FA", "#D9DDE6"
BLUE, ORANGE, GRAY = "#2B6CB0", "#E8601C", "#B8BCC6"
MONO = ["Cascadia Mono", "Consolas", "Menlo", "DejaVu Sans Mono"]
# Viridis steps dark enough to carry white text
STEPS = ["#440154", "#472D7B", "#3B528B", "#2C728E", "#21818B", "#1E8077", "#2A7F5F"]


def canvas(height, title, subtitle):
    """A white page 1600 units wide, with a title in the top left corner."""
    fig = plt.figure(figsize=(16, height / 100), dpi=100)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set(xlim=(0, 1600), ylim=(height, 0))  # y runs down the page
    ax.axis("off")
    ax.text(60, 52, title, fontsize=28, weight="bold", color=INK, va="center")
    ax.text(60, 96, subtitle, fontsize=17, color=MUTED, va="center")
    return fig, ax


def card(ax, x, y, w, h, face=CARD, edge=LINE):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=14",
                                facecolor=face, edgecolor=edge, lw=1.5))


def save(fig, path):
    fig.savefig(path)
    plt.close(fig)
    print("saved", path)


# ---------------------------------------------------------------------------
# 101: a chart is a stack of layers
# ---------------------------------------------------------------------------
fig, ax = canvas(760, "A plotnine chart is a stack of layers",
                 "Start at the bottom. Each + lays one more sheet on top.")
layers = [
    ("Theme", "How should it look?", "+ theme_minimal()"),
    ("Labels", "What should readers notice?", '+ labs(title="...")'),
    ("Facets", "Should it split into panels?", '+ facet_wrap("season")'),
    ("Scales", "How do values become positions and colors?", "+ scale_x_log10()"),
    ("Geoms", "What shape draws each row?", "+ geom_point()"),
    ("Aesthetics", "Which column goes where?", 'aes(x="length", y="wait")'),
    ("Data", "What table are we plotting?", "ggplot(eruptions, ...)"),
]
for i, (name, question, code) in enumerate(layers):
    y = 150 + i * 80
    ax.add_patch(Polygon([(110, y), (400, y), (350, y + 62), (60, y + 62)], facecolor=STEPS[6 - i], edgecolor="white", lw=2))
    ax.text(230, y + 31, name, fontsize=20, weight="bold", color="white", ha="center", va="center")
    ax.text(440, y + 31, question, fontsize=18, color=INK, va="center")
    ax.text(1010, y + 31, code, fontsize=17, color=MUTED, va="center", family=MONO)
ax.text(60, 732, "Only the bottom three are required. plotnine picks sensible defaults for the rest.",
        fontsize=16, color=MUTED, va="center")
save(fig, "images/101_3_grammar_of_graphics.png")

# ---------------------------------------------------------------------------
# 102: the 10 principles
# ---------------------------------------------------------------------------
fig, ax = canvas(720, "10 principles, one change each",
                 "Every before-and-after pair in this notebook differs by a single decision.")
principles = [
    ("Give bars a zero, give lines room", "Length needs zero. Position doesn't."),
    ("Sort on purpose", "Alphabetical order is rarely the story"),
    ("Lay long labels flat", "Your reader's neck will thank you"),
    ("Line up what you compare", "Shared baselines beat floating pieces"),
    ("Turn counts into shares", "Big groups win every count"),
    ("Unpile the points", "50,000 dots make one blob"),
    ("Match the scale to the data", "Mice and elephants need a log axis"),
    ("Give ordered values ordered colors", "Rainbows have no obvious top"),
    ("Label the line, skip the legend", "Stop the ping-pong eye workout"),
    ("Keep panels on the same ruler", "Or small things will look huge"),
]
for i, (rule, note) in enumerate(principles):
    x, y = 60 + (i // 5) * 760, 145 + (i % 5) * 112
    color = plt.get_cmap("viridis")(i / 12)
    card(ax, x, y, 720, 92)
    ax.scatter(x + 50, y + 46, s=2000, color=color)
    ax.text(x + 50, y + 47, str(i + 1), fontsize=20, weight="bold", ha="center", va="center",
            color="white" if i < 7 else INK)
    ax.text(x + 100, y + 32, rule, fontsize=19, weight="bold", color=INK, va="center")
    ax.text(x + 100, y + 65, note, fontsize=15, color=MUTED, va="center")
save(fig, "images/102_2_ten_principles.png")

# ---------------------------------------------------------------------------
# 103: the five-part prompt
# ---------------------------------------------------------------------------
fig, ax = canvas(690, "Anatomy of a strong chart prompt",
                 "Five parts. Skip one and the AI fills the gap with a guess.")
parts = [
    ("QUESTION", "What should the chart answer?", "Which plants bring in the most money?"),
    ("DATA", "File, columns, and what one row means", "plant_shop.csv. One row is one line on a receipt."),
    ("MARKS", "Chart type, x, y, color, sort", "Horizontal bars. Sum of sales by plant, biggest on top."),
    ("LOOK", "Palette, labels, title, size", "One blue. Dollar labels on the bars. No legend."),
    ("PROOF", "Numbers you can check", "Print the totals. They should add up to the full year."),
]
for i, (tag, question, example) in enumerate(parts):
    y = 145 + i * 104
    card(ax, 60, y, 1480, 86)
    card(ax, 60, y, 200, 86, face=STEPS[i], edge=STEPS[i])
    ax.text(160, y + 43, tag, fontsize=18, weight="bold", color="white", ha="center", va="center")
    ax.text(290, y + 43, question, fontsize=17, weight="bold", color=INK, va="center")
    ax.text(860, y + 43, example, fontsize=17, color=MUTED, va="center")
save(fig, "images/103_2_prompt_anatomy.png")

# ---------------------------------------------------------------------------
# 201: five things an average can hide
# ---------------------------------------------------------------------------
fig, ax = canvas(620, "Five things an average can hide",
                 "Orange is the average, or the average trend. Blue is everything it left out.")
titles = ["Two humps", "A tiny group", "A long tail", "A third variable", "Uncertainty"]
fixes = ["Histogram or violin", "Jittered points on a box", "All the dots, plus median", "Split into groups", "Points with intervals"]
rng = np.random.default_rng(4)
for i, (name, fix) in enumerate(zip(titles, fixes)):
    x = 60 + i * 302
    card(ax, x, 145, 272, 420)
    ax.text(x + 136, 185, name, fontsize=19, weight="bold", color=INK, ha="center", va="center")
    ax.text(x + 136, 492, "Try:", fontsize=14, color=MUTED, ha="center", va="center")
    ax.text(x + 136, 524, fix, fontsize=13, weight="bold", color=INK, ha="center", va="center")
    left, base = x + 26, 440
    ax.plot([left, left + 220], [base, base], color=GRAY, lw=1.5)
    if i in (0, 2):
        bars = [30, 95, 120, 50, 18, 55, 140, 165, 80, 25] if i == 0 else [175, 130, 80, 48, 28, 16, 9, 5, 0, 12]
        for b, h in enumerate(bars):
            ax.add_patch(plt.Rectangle((left + b * 22, base - h), 19, h, color=BLUE))
        ax.plot([left + (112 if i == 0 else 47)] * 2, [225, base], color=ORANGE, lw=3.5)
    if i == 2:
        ax.plot([left + 34] * 2, [225, base], color=INK, lw=2.5, ls="--")
        ax.text(left + 34, 214, "median", fontsize=12, color=INK, ha="center", va="center")
        ax.text(left + 54, 236, "average", fontsize=12, color=ORANGE, va="center")
    if i == 1:
        for g, (count, middle) in enumerate([(40, 350), (4, 300)]):
            ys = middle + rng.normal(0, 28, count) if g == 0 else np.array([235, 250, 330, 390])
            ax.scatter(left + 60 + g * 105 + rng.uniform(-24, 24, count), ys, s=38, color=BLUE, alpha=0.7, lw=0)
            ax.plot([left + 25 + g * 105, left + 95 + g * 105], [ys.mean()] * 2, color=ORANGE, lw=3.5)
    if i == 3:
        for dx, dy in [(0, 0), (75, -65), (150, -130)]:
            xs = np.linspace(8, 62, 9)
            ax.scatter(left + dx + xs, 385 + dy + xs * 0.75 + rng.normal(0, 6, 9), s=38, color=BLUE, alpha=0.8, lw=0)
        ax.plot([left + 5, left + 215], [400, 262], color=ORANGE, lw=3.5)
    if i == 4:
        for g, (mid, half) in enumerate([(330, 85), (300, 45), (345, 25), (290, 14)]):
            px = left + 30 + g * 53
            ax.plot([px, px], [mid - half, mid + half], color=BLUE, lw=4)
            ax.scatter(px, mid, s=110, color=ORANGE, zorder=3)
save(fig, "images/201_2_what_averages_hide.png")

# ---------------------------------------------------------------------------
# 202: five editorial decisions
# ---------------------------------------------------------------------------
fig, ax = canvas(430, "Five decisions between a draft and a finished chart",
                 "Make them in this order. Each one is easier once the one before it is settled.")
decisions = [
    ("Facets", "Split the tangle"), ("Color", "Spotlight the story"), ("Annotations", "Explain the surprise"),
    ("Typography", "Set the reading order"), ("Layout", "Fit the page"),
]
for i, (name, job) in enumerate(decisions):
    x = 60 + i * 302
    card(ax, x, 150, 256, 220)
    ax.scatter(x + 128, 208, s=2600, color=STEPS[i])
    ax.text(x + 128, 209, str(i + 1), fontsize=24, weight="bold", color="white", ha="center", va="center")
    ax.text(x + 128, 286, name, fontsize=20, weight="bold", color=INK, ha="center", va="center")
    ax.text(x + 128, 326, job, fontsize=16, color=MUTED, ha="center", va="center")
    if i < 4:
        ax.annotate("", xy=(x + 298, 260), xytext=(x + 260, 260), arrowprops=dict(arrowstyle="-|>", color=MUTED, lw=2.5))
save(fig, "images/202_2_five_decisions.png")
