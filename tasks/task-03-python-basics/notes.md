# Task 03 notes: Python basics

## List and dictionary

- A **list** keeps values in order, like entries in a logbook. I used one for the readings.
- A **dictionary** finds a value by its name. I used one for the limit of each machine.

## Result

The program found 4 alarms in 14 good readings, and skipped 1 missing reading.

## Experiments

| # | Change | Result | Why |
|---|---|---|---|
| 1 | `>` to `>=` | 5 alarms | `motor-01` at exactly 90.0 °C now counts as an alarm |
| 2 | Removed `float(...)` | `TypeError` | Python cannot compare text with a number |
| 3 | Changed a temperature to `error` | `ValueError` | The word "error" cannot become a number |

In experiment 3, one bad reading stopped the whole program. A system that runs all day should skip the
bad reading, record it and continue.

## A problem I had

`python` was not found, because the environment was off. Every new terminal needs this first:

```bash
source ~/venvs/physicsnemo/bin/activate
```
