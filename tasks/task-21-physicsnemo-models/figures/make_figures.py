"""Draw the figures used in the Task 21 lesson."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # save plots to files, no window needed
import matplotlib.pyplot as plt
import numpy as np

FOLDER = Path(__file__).resolve().parent
BLUE, ORANGE, RED, BLACK = "#257de0", "#f47230", "#dc3c3d", "#191919"

# Figure 1: the whole map that the network learns
t, k = np.meshgrid(np.linspace(0, 60, 241), np.linspace(0.02, 0.10, 161))
T = 25 + 65 * np.exp(-k * t)
motors = [(0.10, BLUE, "motor-01, strong fan"), (0.05, ORANGE, "motor-02, normal"), (0.02, RED, "motor-03, blocked fan")]
fig, (a, b) = plt.subplots(1, 2, figsize=(12.5, 4.6), layout="constrained")
image = a.pcolormesh(t, k, T, cmap="Oranges", shading="auto")
fig.colorbar(image, ax=a, label="Temperature (°C)")
for value, colour, name in motors:
    a.plot([0, 60], [value, value], color="white", linewidth=9, clip_on=False, zorder=3)
    a.plot([0, 60], [value, value], color=colour, linewidth=4, clip_on=False, zorder=4)
    b.plot(t[0], 25 + 65 * np.exp(-value * t[0]), color=colour, linewidth=2.5, label=f"{name} (k = {value:.2f})")
a.set(xlabel="Input 1: time (minutes)", ylabel="Input 2: k (cooling rate)", title="The model learns this whole map", ylim=(0.02, 0.10))
b.set(xlabel="Time (minutes)", ylabel="Temperature (°C)", title="Each motor is one line across the map")
b.grid(alpha=0.25)
b.legend()
fig.savefig(FOLDER / "1_many_motors.png", dpi=150)
plt.close(fig)


def box(ax, x, y, w, h, text, colour, size=11):
    ax.add_patch(plt.Rectangle((x, y), w, h, facecolor=colour, alpha=0.15, edgecolor="none"))
    ax.add_patch(plt.Rectangle((x, y), w, h, fill=False, edgecolor=colour, linewidth=2))
    ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", size=size, color=BLACK)


# Figure 2: what a .mdlus file keeps
fig, ax = plt.subplots(figsize=(11.5, 3.8), layout="constrained")
box(ax, 0, 1, 2.6, 2, "Your notebook\n\ntrain the model", ORANGE)
box(ax, 4, 0.2, 3.6, 3.6, "", BLUE)
ax.text(5.8, 3.4, "motor_family.mdlus", ha="center", va="center", size=12, weight="bold", color=BLACK)
for y, text in [(2.3, "Type: FullyConnected"), (1.4, "Settings: 2 inputs, 3 layers of 64"), (0.5, "Weights: 8577 numbers")]:
    box(ax, 4.2, y, 3.2, 0.7, text, BLUE, 10)
box(ax, 9, 1, 2.6, 2, "Another program,\nsuch as a CMMS\n\nask the model", ORANGE)
for start, end, name in [(2.6, 4, "save"), (7.6, 9, "load")]:
    ax.annotate("", (end - 0.05, 2), (start + 0.05, 2), arrowprops={"arrowstyle": "->", "color": BLACK, "lw": 2})
    ax.text((start + end) / 2, 2.2, name, ha="center", size=11, color=BLACK)
ax.set(xlim=(-0.1, 11.7), ylim=(0, 4))
ax.axis("off")
fig.savefig(FOLDER / "2_mdlus_file.png", dpi=150)
