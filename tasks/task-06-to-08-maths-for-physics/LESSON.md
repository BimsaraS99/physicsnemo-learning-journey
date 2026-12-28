# Tasks 06 to 08: The maths behind physics-informed models

**Goal:** understand what `dT/dt = -k (T - T_air)` means, solve it step by step, and calculate the
**physics error** that a physics-informed model uses for training.

One lesson that covers Tasks 06, 07 and 08 of the [course plan](../../COURSE_PLAN.md).

## Part 1: Theory

### 1. A derivative is a slope

`dT/dt` means **how fast T changes as time passes**. Between two readings:

```text
slope = change in temperature / change in time

At 10 min: 64.4 °C      At 11 min: 62.5 °C
slope = (62.5 - 64.4) / (11 - 10) = -1.9 °C per minute
```

Negative means cooling, positive means heating, and zero means no change.

With an array of readings, NumPy does this for every point: `np.gradient(T, t)`.

### 2. A differential equation is a rule about the slope

```text
dT/dt = -k (T - T_air)
```

It does not give the temperature. It says **how fast the temperature must change**. With `k = 0.05` and
air at 25 °C:

| Motor | Calculation | Slope |
|---|---|---|
| 90 °C | -0.05 x (90 - 25) | -3.25 °C per minute |
| 45 °C | -0.05 x (45 - 25) | -1.00 °C per minute |
| 25 °C | -0.05 x (25 - 25) | 0, so it stops cooling |

You also need a starting point, such as "90 °C at time 0". This is the **initial condition**.

### 3. Solving it with small steps

If you know the temperature and the slope now, you can estimate the temperature a little later:

```text
next T = T + slope x step
```

Repeat this and you have a simulation. It is called **Euler's method**. It assumes the slope stays the
same during each step, so **smaller steps are more accurate** but need more calculations.

![Simulated and exact cooling for four step sizes](results/explained/1_step_size.png)

### 4. The physics error

Move everything in the equation to one side:

```text
physics error = dT/dt + k (T - T_air)
```

- If a curve **obeys** the physics, this is 0 everywhere.
- If it **breaks** the physics, it is not 0.

You do not need the correct answer to calculate it. You only need the curve and the equation.
**This is the main idea of a physics-informed neural network:** training pushes this error towards 0.
Its other name is the **residual**.

![Cooling speed of each curve compared with the rule](results/explained/2_physics_error.png)

The red area is the physics error. The exact curve has none. A straight line cools too slowly at first and too
fast at the end.

### 5. When something changes in two directions

The temperature in a metal rod depends on **time and position**. Each has its own slope, written with `∂`:

| Symbol | Meaning |
|---|---|
| `∂T/∂t` | How fast one point heats or cools |
| `∂T/∂x` | How much the temperature changes along the rod, at one moment |

These are **partial derivatives**. An equation with one variable, like the motor, is an **ODE**. An equation
with several is a **PDE**. A PDE also needs **boundary conditions**, which say what happens at the edges.
You will use one in the next task.

## Part 2: Project

Create `project/cooling_maths.py`. It runs, but four parts are missing:

```python
"""Check, solve and test Newton's law of cooling."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # save plots to files, no window needed
import matplotlib.pyplot as plt
import numpy as np

K = 0.05  # cooling rate, per minute
T_AIR = 25.0  # deg C
T_START = 90.0  # deg C
STEPS = [20.0, 10.0, 5.0, 1.0]  # step sizes to compare, minutes

RESULTS = Path(__file__).resolve().parent.parent / "results"
RESULTS.mkdir(exist_ok=True)


def exact(t):
    """The exact solution."""
    return T_AIR + (T_START - T_AIR) * np.exp(-K * t)


def rule(T):
    """The slope that the cooling equation asks for at temperature T."""
    # TODO 1: return -K (T - T_AIR)
    return 0.0 * T


def simulate(step):
    """Solve the equation from 0 to 60 minutes with Euler's method."""
    t = np.arange(0, 60 + step / 2, step)
    T = np.zeros(len(t))
    T[0] = T_START
    for i in range(len(t) - 1):
        # TODO 2: next temperature = temperature now + slope now x step
        T[i + 1] = T[i]
    return t, T


def physics_error(T, t):
    """How much a curve breaks the cooling equation. 0 means it obeys."""
    slope = np.gradient(T, t, edge_order=2)
    # TODO 3: return the slope of the curve minus the slope the rule asks for
    return 0.0 * T


# Part A: smaller steps give a smaller error
for step in STEPS:
    t, T = simulate(step)
    print(f"Step {step:4.1f} min: worst error {np.abs(T - exact(t)).max():.2f} deg C")

# Part B: does each curve obey the physics?
time = np.linspace(0, 60, 601)
good_curve = exact(time)
# TODO 4: make a straight line from T_START at 0 minutes to exact(60) at 60 minutes
line_curve = np.full_like(time, T_START)

for name, curve in [("Exact curve", good_curve), ("Straight line", line_curve)]:
    loss = np.mean(physics_error(curve, time) ** 2)
    print(f"{name}: physics loss {loss:.6f}")

# Plot the curves, and how much each one breaks the rule
fig, (left, right) = plt.subplots(1, 2, figsize=(11, 4), layout="constrained")
t, T = simulate(STEPS[0])
left.plot(time, good_curve, color="#257de0", label="Exact curve")
left.plot(time, line_curve, color="#f47230", label="Straight line")
left.plot(t, T, "o--", color="#666666", label=f"Euler, {STEPS[0]:.0f} min steps")
left.set_ylabel("Temperature (°C)")
left.set_title("Three cooling curves")
right.plot(time, physics_error(good_curve, time), color="#257de0", label="Exact curve")
right.plot(time, physics_error(line_curve, time), color="#f47230", label="Straight line")
right.set_ylabel("Physics error (°C per minute)")
right.set_title("How much each curve breaks the rule")
for ax in (left, right):
    ax.set_xlabel("Time (minutes)")
    ax.legend()
fig.savefig(RESULTS / "cooling_maths.png", dpi=150)
```

Run it from the main repo folder in Ubuntu:

```bash
source ~/venvs/physicsnemo/bin/activate
```

```bash
python tasks/task-06-to-08-maths-for-physics/project/cooling_maths.py
```

<details>
<summary>Expected output (open this after you try)</summary>

```text
Step 20.0 min: worst error 23.91 deg C
Step 10.0 min: worst error 7.66 deg C
Step  5.0 min: worst error 3.35 deg C
Step  1.0 min: worst error 0.61 deg C
Exact curve: physics loss 0.000000
Straight line: physics loss 1.255055
```

</details>

<details>
<summary>Answers (try first)</summary>

TODO 1:

```python
    return -K * (T - T_AIR)
```

TODO 2:

```python
        T[i + 1] = T[i] + rule(T[i]) * step
```

TODO 3:

```python
    return slope - rule(T)
```

TODO 4:

```python
line_curve = T_START + (exact(60) - T_START) * time / 60
```

</details>

## Part 3: Experiments

Guess first, change one thing, run it, then put it back.

| # | Change | Question |
|---|---|---|
| 1 | `STEPS` to `[2.0, 1.0, 0.5]` | When the step is halved, what happens to the error? |
| 2 | `STEPS` to `[30.0]` and `K` to `0.10` | Is the Euler curve physically possible? What went wrong? |
| 3 | `good_curve` to `exact(time) + 5` | It has the right shape but is 5 °C too hot. Does the physics error notice? |

## Part 4: Notes and push

Write `notes.md` with:

1. What `dT/dt = -k (T - T_air)` means, in one sentence
2. What the physics error is, and why it needs no measured data
3. What each experiment showed

## Done when

- [ ] Smaller steps give smaller errors
- [ ] The exact curve has a physics loss close to 0, and the straight line does not
- [ ] You can explain the physics error to someone else
- [ ] `notes.md` is written and everything is pushed

## Review questions

1. The straight line is correct at the start and at the end. Why is it still wrong?
2. A curve that stays at 25 °C the whole time has a physics error of 0. Why is it still not our motor?
3. What two things would you put in the loss to train a network on this motor, with no temperature data
   except the starting value?

## If something goes wrong

| Problem | Fix |
|---|---|
| All errors are the same for every step | TODO 2 is not using `rule(T[i])` |
| The physics loss of the exact curve is large | Check the sign in TODO 1 and TODO 3 |
| `python` not found | Activate the environment |
