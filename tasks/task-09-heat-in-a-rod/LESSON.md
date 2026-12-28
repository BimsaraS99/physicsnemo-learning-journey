# Task 09: Simulate heat in a metal rod

**Goal:** simulate how heat moves along a steel rod, and check the result against an exact solution.

In Tasks 06 to 08 the whole motor had **one** temperature. In a real machine, one end of a shaft can be hot while the
other end is cool. Now the temperature depends on **time and position**.

The maths comes from [Tasks 06 to 08](../task-06-to-08-maths-for-physics/LESSON.md). See the [course plan](../../COURSE_PLAN.md#shorter-path).

## Part 1: Theory

### The problem

![A steel rod that is hot in the middle, and its temperature along the length](figures/1_the_problem.png)

A 10 cm steel rod is 90 °C in the middle, and both ends are held at 25 °C. Heat flows from the hot middle to
the cool ends. **The question is: what is the temperature at every point, 30, 60 or 120 seconds later?**

The white dots are the points where the computer calculates the temperature. The picture shows 11 dots, and the
project uses 21.

### 1. Heat moves from hot to cold

Split the rod into points. Each point exchanges heat only with its neighbours:

| Left | Middle | Right | What happens to the middle |
|---|---|---|---|
| 60 | 50 | 60 | It heats up, because it is colder than its neighbours |
| 60 | 70 | 60 | It cools down, because it is hotter than its neighbours |
| 60 | 65 | 70 | No change, because it is exactly at their average |

**A point moves towards the average of its neighbours.** That is the whole idea of heat conduction.

![A middle point heats up, cools down or stays the same, depending on its neighbours](figures/2_neighbours.png)

The dashed line is the average of the two neighbours. The arrow shows which way the middle point moves.

### 2. The same idea as an equation

```text
∂T/∂t = α ∂²T/∂x²
```

| Symbol | Meaning |
|---|---|
| `∂T/∂t` | How fast this point heats up or cools down |
| `∂²T/∂x²` | How different this point is from its neighbours. Call it the **bend** |
| `α` (alpha) | How fast heat spreads in the material. About 0.12 cm²/s for carbon steel |

The curly `∂` means there is more than one variable, here time and position. This is the **1D heat equation**,
and it is a **PDE**.

### 3. Calculating the bend

```text
bend = (left - 2 x middle + right) / dx²
```

`dx` is the distance between points. With `dx = 1 cm`:

```text
60, 50, 60:  (60 - 2 x 50 + 60) / 1 = +20    heats up
60, 70, 60:  (60 - 2 x 70 + 60) / 1 = -20    cools down
60, 65, 70:  (60 - 2 x 65 + 70) / 1 =   0    no change
```

### 4. One step in time

This is the same step as in Tasks 06 to 08, done for every point:

```text
next T = T + α x bend x dt
```

Replacing slopes with differences between points is called the **finite difference method**.

![One time step uses the left, middle and right points to find the new middle](figures/3_one_step.png)

Only three temperatures are needed to find the next one. The program does this for every point, then repeats it
for every time step.

### 5. What we must know before starting

| Name | Question it answers | Here |
|---|---|---|
| Initial condition | What is the temperature at the start? | 90 °C in the middle, falling smoothly to 25 °C at the ends |
| Boundary condition | What happens at the ends? | Both ends are held at 25 °C |

### 6. The step must not be too big

In Tasks 06 to 08, a step that was too big gave impossible answers. Here there is an exact limit:

```text
dt must not be more than dx² / (2 α)
```

With `dx = 0.5` and `α = 0.12`, the limit is 1.04 seconds. A simulation that breaks the limit is **unstable**.

## Part 2: Project

Create `project/heat_rod.py`. It runs, but three parts are missing:

```python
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
    # TODO 1: calculate the bend from left, middle, right and dx
    bend = 0.0 * middle
    new = T.copy()
    # TODO 2: next middle = middle + ALPHA x bend x DT
    new[1:-1] = middle
    new[0], new[-1] = LEFT, RIGHT  # boundary conditions
    history[n + 1] = new

# TODO 3: find the biggest difference between the last row of history and exact(DURATION)
worst = float("nan")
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
```

Run it from the main repo folder in Ubuntu:

```bash
source ~/venvs/physicsnemo/bin/activate
```

```bash
python tasks/task-09-heat-in-a-rod/project/heat_rod.py
```

<details>
<summary>Expected output (open this after you try)</summary>

```text
Time step 0.5 s, limit 1.04 s
Middle of the rod: 90.0 -> 40.7 deg C
Worst error at the end: 0.020 deg C
```

</details>

<details>
<summary>Answers (try first)</summary>

TODO 1:

```python
    bend = (left - 2 * middle + right) / dx**2
```

TODO 2:

```python
    new[1:-1] = middle + ALPHA * bend * DT
```

TODO 3:

```python
worst = np.abs(history[-1] - exact(DURATION)).max()
```

</details>

## Part 3: Experiments

Guess first, change one thing, run it, then put it back.

| # | Change | Question |
|---|---|---|
| 1 | `DT` to `1.5` | The limit is 1.04 s. What does the plot look like now? |
| 2 | `ALPHA` to `0.04`, similar to stainless steel | Does the middle cool faster or slower? |
| 3 | `LEFT` to `90.0` and `DURATION` to `600.0` | What shape does the rod settle into? Ignore the error line, because the exact solution is for 25 °C ends |

## Part 4: Notes and push

Write `notes.md` with:

1. What the heat equation says, in one sentence without symbols
2. The difference between an initial condition and a boundary condition
3. What each experiment showed

## Done when

- [ ] The worst error is well below 1 °C
- [ ] You can explain the bend with three numbers
- [ ] `notes.md` has your experiment results
- [ ] Everything is pushed

## Review questions

1. Three points are at 40, 40 and 70 °C. Does the middle one heat up or cool down?
2. In experiment 3, why does the temperature stop changing?
3. How would you write the physics error for this equation, as you did for the motor?

## If something goes wrong

| Problem | Fix |
|---|---|
| The middle stays at 90 °C | TODO 1 or TODO 2 is not finished |
| Huge numbers or a zigzag plot | Check that `DT` is below the limit, and check the signs in TODO 1 |
| `python` not found | Activate the environment |
