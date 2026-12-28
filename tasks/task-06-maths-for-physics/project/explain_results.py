"""Make the figures that explain the results of cooling_maths.py."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # save plots to files, no window needed
import matplotlib.pyplot as plt
import numpy as np

K, T_AIR, T_START = 0.05, 25.0, 90.0
BLUE, ORANGE, GREY, RED = "#257de0", "#f47230", "#666666", "#dc3c3d"

FOLDER = Path(__file__).resolve().parent.parent / "results" / "explained"
FOLDER.mkdir(parents=True, exist_ok=True)


def exact(t):
    return T_AIR + (T_START - T_AIR) * np.exp(-K * t)


def rule(T):
    return -K * (T - T_AIR)


def simulate(step):
    t = np.arange(0, 60 + step / 2, step)
    T = np.zeros(len(t))
    T[0] = T_START
    for i in range(len(t) - 1):
        T[i + 1] = T[i] + rule(T[i]) * step
    return t, T


time = np.linspace(0, 60, 601)
line = T_START + (exact(60) - T_START) * time / 60

# Figure 1: the worst error for each step size
fig, axes = plt.subplots(2, 2, figsize=(10, 7), sharex=True, sharey=True, layout="constrained")
for ax, step in zip(axes.flat, [20.0, 10.0, 5.0, 1.0]):
    t, T = simulate(step)
    worst = np.abs(T - exact(t)).argmax()
    error = abs(T[worst] - exact(t[worst]))
    ax.plot(time, exact(time), color=BLUE, linewidth=2, label="Exact")
    ax.plot(t, T, "o-", color=ORANGE, markersize=6 if step > 1 else 3, label="Step by step")
    ax.plot([t[worst]] * 2, [T[worst], exact(t[worst])], color=RED, linewidth=3, label="Worst error")
    ax.set_title(f"{step:.0f} min steps: worst error {error:.2f} °C")
    ax.grid(alpha=0.25)
axes[0, 0].legend()
fig.supxlabel("Time (minutes)")
fig.supylabel("Temperature (°C)")
fig.savefig(FOLDER / "1_step_size.png", dpi=150)
plt.close(fig)

# Figure 2: the real cooling speed of each curve, and the speed the rule asks for
fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), sharey=True, layout="constrained")
for ax, name, curve in zip(axes, ["Exact curve", "Straight line"], [exact(time), line]):
    actual = -np.gradient(curve, time, edge_order=2)
    needed = -rule(curve)
    ax.fill_between(time, actual, needed, color=RED, alpha=0.2, label="Physics error")
    ax.plot(time, actual, color=ORANGE, linewidth=4, label="Speed of this curve")
    ax.plot(time, needed, "--", color=BLUE, linewidth=2, label="Speed the rule asks for")
    ax.set_title(name)
    ax.set_xlabel("Time (minutes)")
    ax.grid(alpha=0.25)
axes[0].set_ylabel("Cooling speed (°C per minute)")
axes[1].legend()
fig.savefig(FOLDER / "2_physics_error.png", dpi=150)
plt.close(fig)

# Figure 3: from the physics error to one number, the physics loss
error = np.gradient(line, time, edge_order=2) - rule(line)
loss = np.mean(error**2)
fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), layout="constrained")
axes[0].plot(time, error, color=ORANGE, linewidth=2)
axes[0].axhline(0, color=GREY, linewidth=1)
axes[0].set_title("Physics error of the straight line")
axes[0].set_ylabel("Error (°C per minute)")
axes[1].fill_between(time, error**2, color=ORANGE, alpha=0.2)
axes[1].plot(time, error**2, color=ORANGE, linewidth=2, label="Error squared")
axes[1].axhline(loss, color=BLUE, linestyle="--", linewidth=2, label=f"Average = loss = {loss:.3f}")
axes[1].set_title("Squared, then averaged")
axes[1].set_ylabel("Error squared")
axes[1].legend()
for ax in axes:
    ax.set_xlabel("Time (minutes)")
    ax.grid(alpha=0.25)
fig.savefig(FOLDER / "3_physics_loss.png", dpi=150)
print("Figures saved to", FOLDER)
print("Error at start, 30 and 60 minutes:", error[[0, 300, 600]].round(2), "loss:", round(loss, 6))
