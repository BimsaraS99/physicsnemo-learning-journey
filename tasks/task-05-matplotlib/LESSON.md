# Task 05: Plotting results with Matplotlib

**Goal:** make the two plots you will use for the rest of this course: a line over time, and a
temperature map that shows where a model is wrong.

## Part 1: Theory

### Why plots matter for AI models

One number, such as "mean error 0.4 °C", hides **where** the model is wrong. In Task 02, the printed errors
looked good, but the plot showed the motor heating itself up after 90 minutes.

### Line plot: one value over time

```python
fig, ax = plt.subplots()                # fig is the page, ax is one plot on it
ax.plot(x, y, label="Measured")
ax.set_xlabel("Time (hours)")           # always give the unit
ax.legend()
fig.savefig("plot.png", dpi=150)
```

### Heatmap: one value over a surface

A 2D array can be shown as an image, where colour means temperature:

```python
image = ax.imshow(field, origin="lower", extent=[0, 30, 0, 20])
fig.colorbar(image, ax=ax, label="Temperature (°C)")
```

| Setting | What it does |
|---|---|
| `origin="lower"` | Puts row 0 at the bottom, like a normal graph. Images normally start at the top |
| `extent` | Shows real distances (cm) instead of array positions |
| `vmin`, `vmax` | The values at the two ends of the colour scale |
| `cmap` | The colours |

### The standard way to check a physics model

Many physics AI results are shown as three maps side by side:

```text
True field   |   Model prediction   |   Error (prediction - true)
```

Three rules make them honest:

1. **True and prediction use the same colour scale.** Otherwise the same colour means different temperatures.
2. **The error map has its own scale, with zero in the middle.** One colour means too hot, the other too cold.
3. **Always show units and a colour bar.**

### Which colours?

| Showing | Use | Example |
|---|---|---|
| Low to high | One colour, light to dark | `Oranges` |
| Below and above zero | Two colours with a neutral middle | `coolwarm` |

Avoid rainbow colours such as `jet`. They can show edges that are not in the data.

## Part 2: Project

You will make two plots:

1. **The Task 04 fault:** the measured temperature against the expected temperature.
2. **A metal plate with a hot spot:** the true field, a model prediction, and the error. Both fields are made
   up with a formula. In Task 10 you will simulate a real one.

Create `project/plots.py`. It runs, but four parts are missing:

```python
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
# TODO 1: plot expected against hours, with color="#f47230" and label="Expected"

# TODO 2: label both axes with units, and add a title and a legend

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

# TODO 3: calculate the error, prediction minus true
error = np.zeros_like(true)

# TODO 4: find the lowest and highest temperature of the TRUE field,
#         so that both maps share one colour scale
low, high = None, None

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
```

Run it from the main repo folder in Ubuntu:

```bash
source ~/venvs/physicsnemo/bin/activate
```

```bash
python tasks/task-05-matplotlib/project/plots.py
```

Then open the two images in `tasks/task-05-matplotlib/results/`.

<details>
<summary>Expected output (open this after you try)</summary>

```text
Hottest point: true 85.0, predicted 81.0 deg C
Mean error: 0.86 deg C
Worst error: 5.15 deg C
```

</details>

<details>
<summary>Answers (try first)</summary>

TODO 1:

```python
ax.plot(hours, expected, color="#f47230", label="Expected")
```

TODO 2:

```python
ax.set_xlabel("Time (hours)")
ax.set_ylabel("Temperature (°C)")
ax.set_title("Motor temperature over one day (made-up data)")
ax.legend()
```

TODO 3:

```python
error = predicted - true
```

TODO 4:

```python
low, high = true.min(), true.max()
```

</details>

## Part 3: Experiments

Guess first, change one thing, run it, then put it back.

| # | Change | Question |
|---|---|---|
| 1 | Remove `origin="lower",` | Where is the hot spot now? Is that where it really is? |
| 2 | `low, high = None, None` | Is it easier or harder to see that the prediction is too cool? |
| 3 | `"Oranges"` to `"jet"` in both places | Do you see rings that look like real edges? |

## Part 4: Notes and push

Write `notes.md` with:

1. What the motor plot shows that the 90 °C limit did not
2. Where the prediction is worst on the plate, and why the mean error hides it
3. What each experiment showed

## Done when

- [ ] Both plots have titles, units, and a legend or colour bar
- [ ] You can point to the start of the fault on the motor plot
- [ ] `notes.md` has your experiment results
- [ ] Everything is pushed

## Review questions

1. The mean error is small. Why could this model still be dangerous for finding overheating?
2. Why must the true and predicted maps share one colour scale?
3. Before the fault, why do the two lines on the motor plot separate for a while at 06:00 and 12:00?

## If something goes wrong

| Problem | Fix |
|---|---|
| `python` not found | Activate the environment |
| `motor_day.csv not found` | Keep the Task 04 folder in its place |
| The legend is empty | Add `label=` to each `ax.plot` |
