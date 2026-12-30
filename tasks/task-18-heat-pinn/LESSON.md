# Task 18: A PINN for heat in a rod

**Goal:** solve the heat equation with a neural network, and compare it with your own simulation from Task 09.

In [Task 17](../task-17-first-pinn/LESSON.md) the temperature changed only in **time**. In a real machine it also changes
from **place to place**. This task adds place, with the same rod as in
[Task 09](../task-09-heat-in-a-rod/LESSON.md).

## Part 1: Theory

### What is new

| | Task 17: motor | Task 18: rod |
|---|---|---|
| Network input | Time | **Position and time** |
| Network output | Temperature | Temperature |
| Physics | Cooling rule | Heat equation |
| Must also be given | Start temperature | Start temperature **and the edges** |

An equation with slopes in both place and time is called a **PDE** (partial differential equation).

### 1. Three losses

The rod starts at 90 °C in the middle, and both ends are held at 25 °C. The network must obey three things, so there are
three losses:

![Check points fill the inside, start points are on the bottom line, and edge points are on both sides](figures/1_three_losses.png)

| Loss | Question | Points |
|---|---|---|
| Physics | Does heat spread at the right speed? | Orange: random places and times |
| Start | Is the rod right at 0 seconds? | Blue: the bottom line |
| Edges | Are both ends 25 °C all the time? | Black: the two sides |

```text
loss = 1000 x physics loss + start loss + edge loss
```

The physics loss gets a big weight because its numbers are small: the rod changes by less than 1 °C per second.

### 2. The heat equation

```text
change in time = ALPHA x bend
```

Move everything to one side, as before:

```text
physics error = T_t - ALPHA x T_xx      (should be 0)
```

| Name | Meaning |
|---|---|
| `T_t` | How fast the temperature changes in **time** |
| `T_xx` | The **bend** of the temperature along the rod |

### 3. The bend is a slope of a slope

In Task 09 you calculated the bend from three neighbouring points. A network has no neighbouring points, so we ask
autograd for the slope **twice**:

![The temperature along the rod, its slope, and the slope of that slope](figures/2_slope_of_slope.png)

1. **Temperature:** highest in the middle.
2. **Slope:** goes from positive to negative.
3. **Bend:** the slope of the slope. It is negative between the ends, so the rod cools, and it is strongest in the
   middle.

In the notebook, `slope_of(y, v)` gives the slope of `y` with respect to `v`:

```python
slope_of(T, x)               # slope
slope_of(slope_of(T, x), x)  # bend
```

### 4. How it learns

![The network starts wrong and moves onto the true curves during training](figures/3_learning.png)

The dots are the true answer. The network is told the start (0 s) and the edges, but **nobody tells it the blue curve at
120 s**. It finds that one from the heat equation.

### 5. Solver or PINN?

For this rod, **your solver is better**: it is much faster, and more accurate. A PINN becomes interesting when you:

- have some sensor data to add to the physics
- do not know a value, such as `ALPHA`, and want to find it
- want an answer at any place and time, without a grid

We use the rod because we know the answer, so we can check that the method works.

## Part 2: Project

Open [`project/heat_pinn.ipynb`](project/heat_pinn.ipynb), and select the **physicsnemo** kernel.

| TODO | What to write |
|---|---|
| 1 | `T_t`: how fast the temperature changes in time |
| 2 | `T_xx`: the bend, with `slope_of` used twice |
| 3 | The physics error |
| 4 | The edge loss |

Everything else is ready, also the solver from Task 09. The training takes about 15 to 30 seconds.

<details>
<summary>Expected output (open this after you try)</summary>

```text
Solver: middle of the rod after 120 s = 40.7 deg C
Network: middle of the rod after 120 s = 40.7 deg C
Biggest difference from the solver: 0.22 deg C
At 3.3 cm and 47.2 s: 57.0 deg C
```

The last digits may differ a little on another computer.

</details>

<details>
<summary>Answers (try first)</summary>

TODO 1:

```python
    T_t = slope_of(T, t_check)
```

TODO 2:

```python
    T_xx = slope_of(slope_of(T, x_check), x_check)
```

TODO 3:

```python
    error = T_t - ALPHA * T_xx
```

TODO 4 (this replaces the `return` line):

```python
    return torch.mean((left - T_EDGE) ** 2) + torch.mean((right - T_EDGE) ** 2)
```

</details>

## Part 3: Experiments

Guess first, change one setting in the first code cell, click **Restart** and **Run All**, then put it back.

| # | Change | Question |
|---|---|---|
| 1 | `START_WEIGHT` to `0.0` | The loss becomes almost 0. Is the answer right? |
| 2 | `EDGE_WEIGHT` to `0.0` | Where does the network go wrong? |
| 3 | `ALPHA` to `0.04` | The solver keeps 0.12. What does the network think the rod is made of? |

The three weights are on one line, in this order: physics, start, edge.

## Part 4: Notes and push

Write `notes.md` with:

1. The three losses, and what each one checks
2. How the network calculates the bend
3. What each experiment showed

## Done when

- [ ] The network is within about 0.5 °C of the solver
- [ ] You can explain why three losses are needed
- [ ] `notes.md` has your experiment results
- [ ] Everything is pushed

## Review questions

1. Why does the network need the edges, when the motor in Task 17 did not?
2. Can the loss be almost 0 while the answer is wrong?
3. How would you add three temperature sensors on the rod?

## If something goes wrong

| Problem | Fix |
|---|---|
| The middle stays near 90 °C | TODOs 1, 2 and 3 are not finished |
| The ends are not 25 °C | TODO 4 is not finished |
| `One of the differentiated Tensors appears to not have been used` | Use `x_check` and `t_check` inside `physics_loss` |
| The numbers change when you run one cell again | Click **Restart**, then **Run All** |
