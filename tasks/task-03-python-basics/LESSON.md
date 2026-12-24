# Task 03: Python basics with an equipment log

**Goal:** write a small Python program that reads machine temperatures and reports which ones are too hot.

This is the simplest version of what a CMMS does with sensor data: read, check, raise an alarm.
There is no AI in this task. AI models need clean data, and this is how you start preparing it.

## Part 1: Theory

You already used most of these ideas in `train_cooling.py`:

| Idea | What it does | Where you saw it in Task 02 |
|---|---|---|
| Variable | Gives a value a name | `T_AIR = 25.0` |
| Function | Reusable steps with a name | `def true_temperature(minutes, k):` |
| Loop | Repeats steps | `for step in range(3001):` |
| `if` | Runs steps only when something is true | `if step % 500 == 0:` |
| f-string | Puts values inside text | `print(f"step {step}")` |
| Import | Brings in code from a library | `import torch` |

**Indentation matters.** The spaces at the start of a line show what belongs inside a function, loop or `if`.

### Two new ideas: lists and dictionaries

A **list** keeps values in order. A **dictionary** finds a value by its name:

```python
temperatures = [71.5, 84.2, 90.0]
temperatures.append(93.4)          # add to the end
print(temperatures[0])             # 71.5, because counting starts at 0

limits = {"motor-01": 90.0, "pump-01": 80.0}
print(limits["motor-01"])          # 90.0
```

### CSV files

A CSV file is a table saved as text. The first line has the column names:

```text
time,machine,temperature
08:00,motor-01,71.5
```

Everything read from a CSV is **text**. `"71.5"` is text, and `float("71.5")` is a number you can compare.

## Part 2: The data

[`project/readings.csv`](project/readings.csv) is provided. It has 15 made-up readings from three machines.
**One reading is missing**, because real sensors fail sometimes.

| Machine | Limit |
|---|---|
| `motor-01` | 90 °C |
| `pump-01` | 80 °C |
| `fan-01` | 70 °C |

These limits are examples. For a real machine, use the manufacturer's limits.

**Before you code:** open the file and find the alarms by eye. Write down how many you expect.

## Part 3: Project

Create `project/equipment_log.py` with this code. It runs, but three parts are missing. **Fill in each `TODO`.**

```python
"""Read machine temperatures and report the ones above their limit."""

import csv
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIMITS = {"motor-01": 90.0, "pump-01": 80.0, "fan-01": 70.0}  # deg C


def is_too_hot(machine, temperature):
    """Return True if the temperature is above the machine's limit."""
    # TODO 1: compare temperature with LIMITS[machine] and return the result
    return False


def load_readings(path):
    """Return the good readings, and how many were missing."""
    readings = []
    missing = 0
    with open(path, newline="") as file:
        for row in csv.DictReader(file):
            # TODO 2: if row["temperature"] is "", add 1 to missing.
            #         Otherwise change it to a number and append the row to readings.
            pass
    return readings, missing


def highest_by_machine(readings):
    """Return a dictionary with the highest temperature of each machine."""
    highest = {}
    for row in readings:
        machine = row["machine"]
        temperature = row["temperature"]
        # TODO 3: save temperature in highest[machine] if the machine is not there yet,
        #         or if this temperature is bigger than the saved one.
    return highest


readings, missing = load_readings(HERE / "readings.csv")
print(f"Good readings: {len(readings)}, missing: {missing}")

alarms = 0
for row in readings:
    if is_too_hot(row["machine"], row["temperature"]):
        alarms += 1
        print(f"ALARM {row['time']} {row['machine']} {row['temperature']} deg C")
print(f"Alarms: {alarms}")

for machine, temperature in highest_by_machine(readings).items():
    print(f"Highest {machine}: {temperature} deg C")
```

Run it from the main repo folder in Ubuntu:

```bash
source ~/venvs/physicsnemo/bin/activate
```

```bash
python tasks/task-03-python-basics/project/equipment_log.py
```

Do TODO 2 first, because the other two need the readings. Run the script after each TODO.

<details>
<summary>Expected output (open this after you try)</summary>

```text
Good readings: 14, missing: 1
ALARM 10:00 pump-01 81.6 deg C
ALARM 11:00 motor-01 93.4 deg C
ALARM 11:00 fan-01 71.2 deg C
ALARM 12:00 motor-01 95.1 deg C
Alarms: 4
Highest motor-01: 95.1 deg C
Highest pump-01: 81.6 deg C
Highest fan-01: 71.2 deg C
```

</details>

<details>
<summary>Answers (try for at least 15 minutes first)</summary>

TODO 1, in place of `return False`:

```python
    return temperature > LIMITS[machine]
```

TODO 2, in place of `pass`:

```python
            if row["temperature"] == "":
                missing += 1
            else:
                row["temperature"] = float(row["temperature"])
                readings.append(row)
```

TODO 3:

```python
        if machine not in highest or temperature > highest[machine]:
            highest[machine] = temperature
```

</details>

## Part 4: Experiments

Guess first, change one thing, run it, then put it back.

| # | Change | Question |
|---|---|---|
| 1 | `>` to `>=` in `is_too_hot` | How many alarms are there now, and which one is new? |
| 2 | Remove `float(...)` in TODO 2, so the temperature stays as text | What error do you get, and why? |
| 3 | In `readings.csv`, change one temperature to `error` | What happens, and is that good for a system that runs all day? |

## Part 5: Notes and push

Write `notes.md` with:

1. The difference between a list and a dictionary
2. What each experiment showed
3. One thing that confused you, and how you solved it

## Done when

- [ ] The script reports the same alarms you found by eye
- [ ] You can explain each function in one sentence
- [ ] `notes.md` has your three experiment results
- [ ] Everything is pushed

## Review questions

1. Why do we skip the missing reading instead of counting it as 0 °C?
2. `motor-01` reads 71.5, 84.2, 90.0, 93.4, then 95.1 °C. The first alarm is at 11:00. What could have warned us earlier?
3. Why does each machine need its own limit?

## If something goes wrong

| Problem | Fix |
|---|---|
| `IndentationError` | Line up the spaces with the lines around it |
| `KeyError` | The name is not in the dictionary. Check the spelling |
| `FileNotFoundError` | `readings.csv` must be in the same folder as the script |
| `can't open file` | Run the command from the main repo folder |
