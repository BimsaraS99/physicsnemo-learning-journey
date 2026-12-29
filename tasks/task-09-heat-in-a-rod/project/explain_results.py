"""Make the figures that explain the results of heat_rod.py."""

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np

from heat_rod import DT, DURATION, LENGTH, dx, exact, history, x  # this also runs the simulation

BLUE, ORANGE, INK = "#257de0", "#f47230", "#191919"
SHADES = ["#84b9f3", "#338ced", "#1b64be", "#0e3d7e"]
TIMES = [0, 30, 60, 120]

FOLDER = Path(__file__).resolve().parent.parent / "results" / "explained"
FOLDER.mkdir(parents=True, exist_ok=True)

time = np.arange(len(history)) * DT
centre = len(x) // 2
middle = history[:, centre]


def row(t):
    return history[round(t / DT)]


# Figure 1: the rod itself at four times
fig, axes = plt.subplots(4, 1, figsize=(9, 5), sharex=True, layout="constrained")
fine = np.linspace(0, LENGTH, 401)
for ax, t in zip(axes, TIMES):
    colours = np.interp(fine, x, row(t))[None, :]
    image = ax.imshow(colours, extent=[0, LENGTH, 0, 1], aspect="auto", cmap="Oranges", vmin=25, vmax=90)
    ax.text(LENGTH / 2, 0.5, f"{row(t)[centre]:.1f} °C", ha="center", va="center", size=13, color=INK,
            bbox={"boxstyle": "round", "facecolor": "white", "edgecolor": "none"})
    ax.set_yticks([])
    ax.set_ylabel(f"{t} s", rotation=0, ha="right", va="center", size=13)
axes[0].set_title("The same rod at four times, with the temperature in the middle")
axes[-1].set_xlabel("Position along the rod (cm)")
fig.colorbar(image, ax=axes, label="Temperature (°C)")
fig.savefig(FOLDER / "1_rod_over_time.png", dpi=150)
plt.close(fig)

# Figure 2: the middle of the rod cools quickly, then slowly
fig, ax = plt.subplots(figsize=(9, 4.5), layout="constrained")
ax.plot(time, middle, color=ORANGE, linewidth=2.5)
for start in range(0, round(DURATION), 30):
    before, after = row(start)[centre], row(start + 30)[centre]
    ax.plot([start, start + 30], [before, before], ":", color=INK, linewidth=1)
    ax.annotate("", (start + 30, after), (start + 30, before), arrowprops={"arrowstyle": "-|>", "color": BLUE, "linewidth": 2})
    ax.text(start + 31.5, (before + after) / 2 + 1, f"-{before - after:.1f} °C", va="center", color=INK, size=12)
ax.axhline(25, color=INK, linestyle="--", linewidth=1)
ax.text(1, 26.5, "Temperature of the ends: 25 °C", color=INK)
ax.set(xlim=(0, 135), ylim=(20, 95), xticks=range(0, 121, 30), xlabel="Time (seconds)", ylabel="Temperature (°C)")
ax.set_title("Middle of the rod: how much it cools in each 30 seconds")
ax.grid(alpha=0.25)
fig.savefig(FOLDER / "2_middle_cooling.png", dpi=150)
plt.close(fig)

# Figure 3: a horizontal line across the map is one curve
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.5), layout="constrained")
image = a.imshow(history, origin="lower", aspect="auto", extent=[0, LENGTH, 0, DURATION], cmap="Oranges", vmin=25, vmax=90)
for t, shade in zip(TIMES, SHADES):
    a.axhline(t, color=shade, linewidth=4, clip_on=False)
    b.plot(x, row(t), color=shade, linewidth=2.5)
    b.text(LENGTH / 2, row(t)[centre] + 1.5, f"{t} s", ha="center", color=INK)
fig.colorbar(image, ax=a, label="Temperature (°C)")
a.set(xlabel="Position (cm)", ylabel="Time (seconds)", yticks=range(0, 121, 30), title="The map: each line is one moment")
b.set(xlabel="Position (cm)", ylabel="Temperature (°C)", ylim=(20, 97), title="The same four moments as curves")
b.grid(alpha=0.25)
fig.savefig(FOLDER / "3_reading_the_map.png", dpi=150)
plt.close(fig)

# Figure 4: the simulation against the exact answer
error = np.abs(history[-1] - exact(DURATION))
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.2), layout="constrained")
a.plot(x, exact(DURATION), color=BLUE, linewidth=2.5, label="Exact")
a.plot(x, history[-1], "o", color=ORANGE, markersize=6, label="Your simulation")
a.set(xlabel="Position (cm)", ylabel="Temperature (°C)", title=f"After {DURATION:.0f} s, the dots sit on the line")
a.legend()
b.plot(x, error, "o-", color=ORANGE, linewidth=2)
b.annotate(f"Worst error: {error.max():.3f} °C", (x[error.argmax()], error.max()), (0, 10),
           textcoords="offset points", ha="center", color=INK)
b.set(xlabel="Position (cm)", ylabel="Error (°C)", ylim=(0, error.max() * 1.25), title="The tiny difference, zoomed in")
for ax in (a, b):
    ax.grid(alpha=0.25)
fig.savefig(FOLDER / "4_error.png", dpi=150)
plt.close(fig)


# Figure 5: the three experiments
def simulate(alpha=0.12, dt=0.5, left=25.0, duration=120.0):
    T = exact(0)
    for _ in range(round(duration / dt)):
        bend = (T[:-2] - 2 * T[1:-1] + T[2:]) / dx**2
        T = np.concatenate([[left], T[1:-1] + alpha * bend * dt, [25.0]])
    return T


fig, axes = plt.subplots(1, 3, figsize=(13, 4.2), layout="constrained")
axes[0].plot(x, simulate(dt=1.5, duration=90), "o-", color=ORANGE, linewidth=2, label="DT = 1.5 s (above the limit)")
axes[0].plot(x, exact(90), color=BLUE, linewidth=2, label="Exact")
axes[0].set_title("1. Step too big, after 90 s")
axes[1].plot(x, exact(0), ":", color=INK, label="Start")
axes[1].plot(x, simulate(alpha=0.04), color=ORANGE, linewidth=2, label="ALPHA = 0.04, after 120 s")
axes[1].plot(x, simulate(), color=BLUE, linewidth=2, label="ALPHA = 0.12, after 120 s")
axes[1].set_title("2. A metal that spreads heat slowly")
axes[2].plot(x, exact(0), ":", color=INK, label="Start")
axes[2].plot(x, simulate(left=90.0, duration=600), color=ORANGE, linewidth=2, label="After 600 s")
axes[2].set_title("3. Left end held at 90 °C")
for ax in axes:
    ax.set(xlabel="Position (cm)", ylabel="Temperature (°C)")
    ax.margins(y=0.3)
    ax.legend(loc="upper right", fontsize=9)
    ax.grid(alpha=0.25)
fig.savefig(FOLDER / "5_experiments.png", dpi=150)

print("Figures saved to", FOLDER)
print("Middle at 0, 30, 60, 90, 120 s:", [round(float(row(t)[centre]), 1) for t in range(0, 121, 30)])
