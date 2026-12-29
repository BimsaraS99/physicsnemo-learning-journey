"""Simulate heat moving along a steel rod."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # save plots to files, no window needed
import matplotlib.pyplot as plt
import numpy as np

LENGTH = 10.0  # cm
ALPHA = 0.12  # how fast heat spreads, cm^2 per second
DURATION = 120.0  # seconds
DT = 0.5  # time step, seconds
POINTS = 21
LEFT, RIGHT = 25.0, 25.0  # temperature held at each end, deg C

RESULTS = Path(__file__).resolve().parent.parent / "results"
RESULTS.mkdir(exist_ok=True)

x = np.linspace(0, LENGTH, POINTS)
dx = x[1] - x[0]
steps = round(DURATION / DT)
print(f"Time step {DT} s, limit {dx**2 / (2 * ALPHA):.2f} s")


def exact(t):
    """Exact solution, when both ends are held at 25 deg C."""
    shape = np.sin(np.pi * x / LENGTH)
    fading = np.exp(-ALPHA * (np.pi / LENGTH) ** 2 * t)
    return 25 + 65 * shape * fading


# One row per time, one column per point
history = np.zeros((steps + 1, POINTS))
history[0] = exact(0)  # initial condition

for n in range(steps):
    T = history[n]
    left, middle, right = T[:-2], T[1:-1], T[2:]
    # 1. calculate the bend from left, middle, right and dx
    bend = (left - 2 * middle + right) / dx**2
    new = T.copy()
    # 2. next middle = middle + ALPHA x bend x DT
    new[1:-1] = middle + ALPHA * bend * DT
    new[0], new[-1] = LEFT, RIGHT  # boundary conditions
    history[n + 1] = new

# 3. find the biggest difference between the last row of history and exact
worst = np.abs(history[-1] - exact(DURATION)).max()
print(f"Middle of the rod: {history[0, POINTS // 2]:.1f} -> {history[-1, POINTS // 2]:.1f} deg C")
print(f"Worst error at the end: {worst:.3f} deg C")

# Plot the rod at four times, and the whole history as a map
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4), layout="constrained")
for part, colour in zip([0, 0.25, 0.5, 1], ["#84b9f3", "#338ced", "#1b64be", "#0e3d7e"]):
    n = round(part * steps)
    a.plot(x, history[n], color=colour, linewidth=2, label=f"{n * DT:.0f} s")
a.set_xlabel("Position (cm)")
a.set_ylabel("Temperature (°C)")
a.set_title("Temperature along the rod")
a.legend(title="Time")
image = b.imshow(
    history, origin="lower", aspect="auto", extent=[0, LENGTH, 0, DURATION], cmap="Oranges"
)
fig.colorbar(image, ax=b, label="Temperature (°C)")
b.set_xlabel("Position (cm)")
b.set_ylabel("Time (s)")
b.set_title("The whole simulation")
fig.savefig(RESULTS / "heat_rod.png", dpi=150)
