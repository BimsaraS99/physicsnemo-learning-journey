# Task 04: NumPy and a day of motor data

**Goal:** analyse 1,440 motor readings without writing a loop, and find a fault that a simple limit misses.

NumPy is Python's main library for working with many numbers at once. PyTorch tensors, which
PhysicsNeMo uses, work in a very similar way.

## Part 1: Theory

### Arrays: calculate on everything at once

An **array** is a block of numbers. One line of code works on all of them:

```python
import numpy as np

celsius = np.array([71.5, 84.2, 93.4])
print(celsius - 25)         # [46.5 59.2 68.4]
print(celsius > 90)         # [False False  True]
```

In Task 03 you needed a loop for this. Doing it without one is called **vectorised** code. It is shorter,
and much faster on large data.

### Counting with True and False

`True` counts as 1, so adding up a comparison counts the matches:

```python
print(np.sum(celsius > 80))     # 2
```

### Shape: how the numbers are arranged

**Shape** tells you the size in each direction. `reshape` rearranges the same numbers:

```python
six = np.array([1, 2, 3, 4, 5, 6])
print(six.shape)                # (6,)

table = six.reshape(2, 3)       # 2 rows, 3 columns
print(table.shape)              # (2, 3)
print(table.mean(axis=1))       # [2. 5.]  one average per row
```

`axis=1` means "work along each row". `axis=0` means "work down each column".

You will use this to turn 1,440 minutes into 24 rows (hours) of 60 columns (minutes).

### Missing values

NumPy stores a missing number as `nan`, meaning "not a number". Normal functions give `nan` if any value
is missing, so use the versions that skip them: `np.nanmean`, `np.nanmax`, `np.nanargmax`.

`max` gives the biggest **value**. `argmax` gives its **position**.

## Part 2: The data

[`project/motor_day.csv`](project/motor_day.csv) has one reading per minute for a full made-up day:

| Column | Meaning |
|---|---|
| `minute` | 0 to 1439, starting at midnight |
| `load` | How hard the motor is working, in % |
| `temperature` | Motor temperature in °C. Some readings are missing |

When this motor is healthy and its temperature has settled, it follows this simple rule:

```text
expected temperature = 25 + 0.6 x load
```

**Something goes wrong with this motor during the day.** Your job is to find out when.
Do not open `make_data.py` yet, because it contains the answer.

## Part 3: Project

Create `project/motor_day.py`. It runs, but four parts are missing:

```python
"""Analyse one day of motor data with NumPy, without loops."""

from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
LIMIT = 90.0  # deg C
ALARM_DIFFERENCE = 8.0  # deg C above the expected temperature

data = np.genfromtxt(HERE / "motor_day.csv", delimiter=",", skip_header=1)
load = data[:, 1]  # all rows, column 1
temperature = data[:, 2]  # all rows, column 2
print("Data shape:", data.shape)
print("Missing readings:", np.sum(np.isnan(temperature)))
print(f"Average: {np.nanmean(temperature):.1f} deg C")

# TODO 1: find the highest temperature, and the minute when it happened
highest = 0.0
hottest_minute = 0
print(f"Highest: {highest:.1f} deg C at {hottest_minute // 60:02d}:{hottest_minute % 60:02d}")

# TODO 2: count the minutes above LIMIT
minutes_above = 0
print("Minutes above the limit:", minutes_above)

# TODO 3: reshape each array to 24 hours x 60 minutes, then average each hour
hourly_temperature = np.zeros(24)
hourly_load = np.zeros(24)

# TODO 4: calculate the expected temperature for each hour from hourly_load,
#         then how far hourly_temperature is above it
difference = np.zeros(24)

suspicious_hours = np.where(difference > ALARM_DIFFERENCE)[0]
print("Suspicious hours:", suspicious_hours)
```

Run it from the main repo folder in Ubuntu:

```bash
source ~/venvs/physicsnemo/bin/activate
```

```bash
python tasks/task-04-numpy/project/motor_day.py
```

<details>
<summary>Expected output (open this after you try)</summary>

```text
Data shape: (1440, 3)
Missing readings: 13
Average: 61.7 deg C
Highest: 85.6 deg C at 17:52
Minutes above the limit: 0
Suspicious hours: [14 15 16 17 18 19 20 21 22 23]
```

</details>

<details>
<summary>Answers (try first)</summary>

TODO 1:

```python
highest = np.nanmax(temperature)
hottest_minute = np.nanargmax(temperature)
```

TODO 2:

```python
minutes_above = np.sum(temperature > LIMIT)
```

TODO 3:

```python
hourly_temperature = np.nanmean(temperature.reshape(24, 60), axis=1)
hourly_load = np.nanmean(load.reshape(24, 60), axis=1)
```

TODO 4:

```python
difference = hourly_temperature - (25 + 0.6 * hourly_load)
```

</details>

## Part 4: Experiments

Guess first, change one thing, run it, then put it back.

| # | Change | Question |
|---|---|---|
| 1 | `np.nanmean` to `np.mean` in the `Average` line | What do you get, and why? |
| 2 | `reshape(24, 60)` to `reshape(60, 24)` in both lines | Is there an error? Can you trust the result? |
| 3 | `ALARM_DIFFERENCE` to 4 | Which new hour appears, and is it a real fault? |

## Part 5: Notes and push

Write `notes.md` with:

1. What "vectorised" means
2. What each experiment showed
3. When the fault started, and why the 90 °C limit did not find it

## Done when

- [ ] The script gives the expected output, with no loops
- [ ] You can explain what `reshape(24, 60)` and `axis=1` do
- [ ] `notes.md` has your experiment results
- [ ] Everything is pushed

## Review questions

1. Why did the 90 °C limit miss the fault, when comparing with the expected temperature found it?
2. What kind of fault could make a motor hotter at the same load?
3. The expected temperature came from a simple formula. When would you need an AI model instead?

## If something goes wrong

| Problem | Fix |
|---|---|
| The result is `nan` | Use the `nan` version of the function |
| `cannot reshape array` | The new shape must hold the same count: 24 x 60 = 1,440 |
| `python` not found | Activate the environment |
