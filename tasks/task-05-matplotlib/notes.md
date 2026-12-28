# Task 05 notes: plotting results

## What the motor plot shows

The measured temperature leaves the expected line at 14:00 and does not come back. It stays below 90 °C,
so a limit alone would miss it.

At 06:00 and 12:00 the lines also separate, but they meet again. The load changed, and the motor needs
time to heat up or cool down.

![Measured and expected motor temperature](results/motor_day.png)

## Where the plate prediction is wrong

| | Value |
|---|---|
| Mean error | 0.86 °C |
| Worst error | 5.15 °C |

The prediction is too cool at the hot spot, which is the most important place. The mean looks small because
most of the plate is far from the hot spot and easy to predict.

![True field, prediction and error](results/plate.png)

## Experiments

| # | Change | Result | Lesson |
|---|---|---|---|
| 1 | Removed `origin="lower"` | The hot spot moved from the top to the bottom | A wrong setting can point to the wrong place on a machine |
| 2 | Separate colour scales | The two maps look almost the same | It hides that the prediction is 4 °C too cool at its hottest point |
| 3 | `Oranges` to `jet` | Bright rings appear | They look like edges, but the temperature changes smoothly |
