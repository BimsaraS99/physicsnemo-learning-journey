# Task 04 notes: NumPy

## What vectorised means

One line of code works on the whole array, with no loop. For example, `np.sum(temperature > 90)` checks
all 1,440 readings at once.

## Result

- The fault starts in the hour from **14:00**.
- Before the fault, a settled motor matches the expected temperature. At 15:00 to 17:00 it is 17 to 18 °C
  too hot for its load.
- The highest temperature was 85.6 °C at 17:52, so the 90 °C limit never raised an alarm.

**A limit asks "is it hot?" Comparing with the expected temperature asks "is it hotter than it should be?"**

A blocked fan or dirty cooling fins could cause this, because the motor loses heat more slowly.

## Experiments

| # | Change | Result | Lesson |
|---|---|---|---|
| 1 | `np.nanmean` to `np.mean` | `nan` | One missing reading spoils a normal average |
| 2 | `reshape(24, 60)` to `reshape(60, 24)` | No error, but "hours" 30 to 59 appear | Correct code can still give a wrong answer |
| 3 | Alarm difference of 8 to 4 | 12:00 is flagged too | It is a false alarm: the load dropped at lunch and the motor was still cooling |

Experiment 3 shows a weakness of the simple formula. It ignores the time a motor needs to heat up or
cool down. A model that knows the cooling equation can include it.
