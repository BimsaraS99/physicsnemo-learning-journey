# Plotting cheat sheet

Plots for physics and AI results. Used in the [Task 05 lesson](../../tasks/task-05-matplotlib/LESSON.md).

## Common commands

| I want to | Code |
|---|---|
| Start a plot | `fig, ax = plt.subplots(figsize=(8, 4))` |
| Draw a line | `ax.plot(x, y, label="Measured")` |
| Add labels | `ax.set_xlabel("Time (hours)")`, `ax.set_title("...")` |
| Show the legend | `ax.legend()` |
| Draw a map | `image = ax.imshow(field, origin="lower", extent=[0, 30, 0, 20])` |
| Add a colour bar | `fig.colorbar(image, ax=ax, label="Temperature (°C)")` |
| Put plots side by side | `fig, axes = plt.subplots(1, 3)` |
| Save | `fig.savefig("plot.png", dpi=150)` |

## How do I show whether a physics model is good?

Use three maps: **true**, **prediction** and **error**.

- True and prediction share one colour scale (`vmin`, `vmax`).
- The error map has zero in the middle of its scale.
- Report the mean **and** the worst error. The mean can look small when the model is wrong in one important place.

## Which colours should I use?

- **Low to high:** one colour, light to dark, such as `Oranges`.
- **Below and above zero:** two colours with a neutral middle, such as `coolwarm`.
- **Avoid** rainbow colours such as `jet`. They can show edges that are not in the data.

## Why is my map upside down?

`imshow` puts row 0 at the top, like a photo. Add `origin="lower"` to put it at the bottom, like a graph.
