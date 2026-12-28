"""Plot a motor fault over time, and a temperature map with its error."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # save plots to files, no window needed
import matplotlib.pyplot as plt
import numpy as np

HERE = Path(__file__).resolve().parent
RESULTS = HERE.parent / "results"
RESULTS.mkdir(exist_ok=True)
DATA = HERE.parents[1] / "task-04-numpy" / "project" / "motor_day.csv"

# Plot 1: measured and expected temperature over one day
data = np.genfromtxt(DATA, delimiter=",", skip_header=1)
hours = data[:, 0] / 60
expected = 25 + 0.6 * data[:, 1]
measured = data[:, 2]

fig, ax = plt.subplots(figsize=(8, 4))
ax.plot(hours, measured, color="#257de0", label="Measured")
ax.plot(hours, expected, color="#f47230", label="Expected")

ax.set_xlabel("Time (hours)")
ax.set_ylabel("Temperature (°C)")
ax.set_title("Motor temperature over one day (made-up data)")
ax.legend()

fig.tight_layout()
fig.savefig(RESULTS / "motor_day.png", dpi=150)
plt.close(fig)


# Plot 2: a 30 cm x 20 cm plate with a hot spot
x, y = np.meshgrid(np.linspace(0, 30, 150), np.linspace(0, 20, 100))


def hot_spot(center_x, center_y, peak, width):
    """Temperature that is highest at one point and falls towards 40 deg C."""
    distance_squared = (x - center_x) ** 2 + (y - center_y) ** 2
    return 40 + peak * np.exp(-distance_squared / (2 * width**2))


true = hot_spot(20, 14, 45, 4.0)
predicted = hot_spot(19.5, 14, 41, 4.3)  # pretend this came from a model

# Calculate the error, prediction minus true
error = predicted - true

# Find the lowest and highest temperature of the TRUE field,
#         so that both maps share one colour scale
low, high = true.min(), true.max()

biggest = max(np.abs(error).max(), 0.1)
maps = [
    ("True", true, "Oranges", low, high, "Temperature (°C)"),
    ("Prediction", predicted, "Oranges", low, high, "Temperature (°C)"),
    ("Prediction - true", error, "coolwarm", -biggest, biggest, "Error (°C)"),
]
fig, axes = plt.subplots(1, 3, figsize=(13, 3.4), layout="constrained")
for ax, (title, field, colours, vmin, vmax, label) in zip(axes, maps):
    image = ax.imshow(
        field, origin="lower", extent=[0, 30, 0, 20], cmap=colours, vmin=vmin, vmax=vmax
    )
    fig.colorbar(image, ax=ax, label=label, shrink=0.8)
    ax.set_title(title)
    ax.set_xlabel("x (cm)")
    ax.set_ylabel("y (cm)")
fig.savefig(RESULTS / "plate.png", dpi=150)

print(f"Hottest point: true {true.max():.1f}, predicted {predicted.max():.1f} deg C")
print(f"Mean error: {np.abs(error).mean():.2f} deg C")
print(f"Worst error: {np.abs(error).max():.2f} deg C")
