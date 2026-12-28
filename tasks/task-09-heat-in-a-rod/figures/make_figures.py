"""Draw the figures used in the Task 09 lesson."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # save plots to files, no window needed
import matplotlib.pyplot as plt
import numpy as np

FOLDER = Path(__file__).resolve().parent
BLUE, ORANGE, GREY, INK = "#257de0", "#f47230", "#666666", "#191919"
ARROW = {"arrowstyle": "-|>", "linewidth": 2.5, "mutation_scale": 20}

# Figure 1: the rod, and its temperature at the start
x = np.linspace(0, 10, 201)
start = 25 + 65 * np.sin(np.pi * x / 10)
points = np.linspace(0, 10, 11)

fig, (rod, graph) = plt.subplots(
    2, 1, figsize=(9, 5.6), sharex=True, height_ratios=[1, 2.4], layout="constrained"
)
image = rod.imshow(
    start[None, :], extent=[0, 10, 0, 1], aspect="auto", cmap="Oranges", vmin=25, vmax=90
)
rod.plot(points, np.full(11, 0.5), "o", color="white", markeredgecolor=INK, markersize=8, clip_on=False)
for tail, head in [(4.3, 2.3), (5.7, 7.7)]:
    rod.annotate("", (head, 1.3), (tail, 1.3), arrowprops=ARROW | {"color": GREY}, annotation_clip=False)
rod.text(5, 1.3, "heat flows", ha="center", va="center", color=INK)
rod.set_ylim(0, 1.6)
rod.set_yticks([])
rod.spines[:].set_visible(False)
rod.tick_params(bottom=False)
rod.set_title("A steel rod: hot in the middle, held at 25 °C at both ends")
fig.colorbar(image, ax=[rod, graph], label="Temperature (°C)")
graph.plot(x, start, color=ORANGE, linewidth=2)
graph.plot(points, 25 + 65 * np.sin(np.pi * points / 10), "o", color="white", markeredgecolor=INK, markersize=8, clip_on=False)
graph.annotate("90 °C in the middle", (5, 90), (6.4, 93), va="center")
graph.annotate("Held at 25 °C", (0, 25), (0.4, 22), va="center")
graph.annotate("Held at 25 °C", (10, 25), (9.6, 22), va="center", ha="right")
graph.set_ylim(15, 100)
graph.set_xlabel("Position along the rod (cm)")
graph.set_ylabel("Temperature (°C)")
graph.grid(alpha=0.25)
fig.savefig(FOLDER / "1_the_problem.png", dpi=150)
plt.close(fig)

# Figure 2: each point moves towards the average of its neighbours
cases = [([60, 50, 60], "Heats up"), ([60, 70, 60], "Cools down"), ([60, 65, 70], "No change")]
fig, axes = plt.subplots(1, 3, figsize=(11, 4), sharey=True, layout="constrained")
for ax, (values, result) in zip(axes, cases):
    left, middle, right = values
    average = (left + right) / 2
    bend = left - 2 * middle + right
    ax.plot([0, 2], [left, right], "--", color=GREY, label="Average of the neighbours")
    ax.plot([0, 2], [left, right], "o", color=BLUE, markersize=16, label="Neighbours")
    ax.plot(1, middle, "o", color=ORANGE, markersize=16, label="Middle point")
    if middle != average:
        gap = 1.2 if average > middle else -1.2
        ax.annotate("", (1, average), (1, middle + gap), arrowprops=ARROW | {"color": ORANGE})
    for position, value in enumerate(values):
        ax.text(position + 0.14, value - 1.6, f"{value} °C", color=INK)
    ax.set_title(f"{result}\nbend = {left} - 2 x {middle} + {right} = {bend}")
    ax.set_xticks([0, 1, 2], ["Left", "Middle", "Right"])
    ax.set_xlim(-0.4, 2.7)
    ax.set_ylim(44, 76)
    ax.grid(alpha=0.25)
axes[0].set_ylabel("Temperature (°C)")
handles, labels = axes[0].get_legend_handles_labels()
fig.legend(handles, labels, loc="outside lower center", ncols=3, markerscale=0.6)
fig.savefig(FOLDER / "2_neighbours.png", dpi=150)
plt.close(fig)

# Figure 3: one time step for one point (dx = 1 cm, dt = 1 s, alpha = 0.12)
new = 50 + 0.12 * (60 - 2 * 50 + 60) * 1
fig, ax = plt.subplots(figsize=(9, 4), layout="constrained")
colours = plt.get_cmap("Oranges")
for position, name, value in [(0, "left", 60), (1, "middle", 50), (2, "right", 60)]:
    ax.annotate("", (1, 0.82), (position, 0.2), arrowprops=ARROW | {"color": GREY, "shrinkB": 6})
    ax.text(position, 0, f"{name}\n{value} °C", ha="center", va="center", size=13, color=INK,
            bbox={"boxstyle": "round,pad=0.6", "facecolor": colours((value - 25) / 65 * 0.7), "edgecolor": INK})
ax.text(1, 1, f"new middle\n{new:.1f} °C", ha="center", va="center", size=13, color=INK,
        bbox={"boxstyle": "round,pad=0.6", "facecolor": colours((new - 25) / 65 * 0.7), "edgecolor": ORANGE, "linewidth": 3})
ax.text(-0.75, 0, "Now", ha="center", va="center", size=13)
ax.text(-0.75, 1, "1 second\nlater", ha="center", va="center", size=13)
ax.text(1.75, 1, "bend = 60 - 2 x 50 + 60 = 20\nnew = 50 + 0.12 x 20 x 1 = 52.4", va="center", size=12)
ax.set_xlim(-1.1, 3.2)
ax.set_ylim(-0.3, 1.3)
ax.axis("off")
fig.savefig(FOLDER / "3_one_step.png", dpi=150)
print("Figures saved to", FOLDER)
