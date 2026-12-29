# Task 17: Your first physics-informed neural network

**Goal:** train a network with a physics equation, and see that it can predict where there are no measurements.

This is the main idea of the whole course. You already have every piece:

| Piece | Where you learned it |
|---|---|
| The cooling rule and the physics error | [Tasks 06 to 08](../task-06-to-08-maths-for-physics/LESSON.md) |
| Training a network, and the slope of its curve | [Tasks 13 and 14](../task-13-to-14-pytorch/LESSON.md) |

Now you put them together. A **physics-informed neural network** is called a **PINN**. Tasks 15 and 16 come later: see the
[course plan](../../COURSE_PLAN.md#shorter-path).

## Part 1: Theory

### The problem

A motor cools down, but the sensor stops after 20 minutes. You have only 5 measurements, and you need the temperature for
the whole hour.

![A network trained on five measurements goes below the air temperature](figures/1_the_problem.png)

A normal network follows the dots, then goes wrong. It says that the motor becomes **colder than the air**, which is
impossible. Nobody told the network about physics, so it cannot know that.

### 1. Add the physics to the loss

Training makes the loss small. So if breaking the physics makes the loss **bigger**, the network learns to obey the
physics.

```text
Normal network:   loss = data loss
PINN:             loss = data loss + weight x physics loss
```

The network itself does not change. Only the loss changes.

### 2. What each loss checks

![The data loss measures distance from the dots, and the physics loss compares slopes](figures/2_two_losses.png)

| | Data loss | Physics loss |
|---|---|---|
| Question | Is the curve close to the measurements? | Does the curve cool at the right speed? |
| Needs | Measurements | Only the equation |
| Works | Only where the sensor measured | **Anywhere you choose** |

The last row is the reason why PINNs are useful. The white dots are **check points**, also called **collocation points**.
They are only times that you choose, so you can also put them where there is no sensor.

### 3. The physics error

The cooling rule is `slope = -K x (T - T_air)`. Move everything to one side:

```text
physics error = slope + K x (T - T_air)      (should be 0)
```

**Example:** the network says 65 °C, cooling at 1 °C per minute.

```text
-1 + 0.05 x (65 - 25) = -1 + 2 = 1
```

The error is not 0. At 65 °C, the motor should cool at 2 °C per minute.

### 4. One new word: create_graph

In the last task you calculated the slope once, only to look at it. Now the slope is **part of the training**, so PyTorch
must also remember how it was calculated:

```python
slope = torch.autograd.grad(T.sum(), t, create_graph=True)[0]
```

Without `create_graph=True`, the network cannot learn from the physics error.

### 5. Can it learn with no measurements?

Yes, if the physics is complete. The rule says how fast the motor cools, but not where it starts, so you must also give
the **initial condition**: 90 °C at 0 minutes.

```text
loss = start loss + weight x physics loss
```

![The network learns the cooling curve from the start value and the equation](figures/3_physics_only.png)

There are no measurements in this picture. The curve starts at the blue square and the equation does the rest.

This is another way to solve the equation, next to the small steps from Tasks 06 to 08.

## Part 2: Project

Open [`project/first_pinn.ipynb`](project/first_pinn.ipynb), and select the **physicsnemo** kernel. See the
[notebook cheat sheet](../../cheatsheets/task-13-to-14-pytorch/notebooks.md) if you need help.

The notebook trains the same network in three ways:

| Part | Learns from | Your work |
|---|---|---|
| A | 5 measurements | Nothing, just run it |
| B | 5 measurements and the physics | TODOs 1, 2 and 3 |
| C | Only the physics and the start temperature | TODO 4 |

| TODO | What to write |
|---|---|
| 1 | The slope, with `create_graph=True` |
| 2 | The physics error |
| 3 | The data loss plus the weighted physics loss |
| 4 | The start loss |

TODOs 1 and 2 are in one function that both B and C use. With everything complete, the notebook takes about
15 seconds.

<details>
<summary>Expected output (open this after you try)</summary>

```text
True temperature at 60 minutes: 28.2 deg C
Data only: 4.1 deg C at 60 minutes, worst error 24.11 deg C
Physics loss of the data-only network: 1.06
Data and physics: 28.1 deg C at 60 minutes, worst error 0.92 deg C
Physics only: 28.2 deg C at 60 minutes, worst error 0.07 deg C
```

The last digits may differ a little on another computer.

</details>

<details>
<summary>Answers (try first)</summary>

TODO 1:

```python
    slope = torch.autograd.grad(T.sum(), t_check, create_graph=True)[0]
```

TODO 2:

```python
    error = slope + K * (T - T_AIR)
```

TODO 3:

```python
    loss = data_loss + PHYSICS_WEIGHT * physics_loss(both_net)
```

TODO 4:

```python
    start_loss = torch.mean((temperature(physics_net, t_zero) - T_START) ** 2)
```

</details>

## Part 3: Experiments

Guess first, change one setting in the first code cell, click **Restart** and **Run All**, then put it back.

| # | Change | Question |
|---|---|---|
| 1 | `LAST_CHECK` to `20.0` | The physics is now checked only where there are measurements. What happens after 20 minutes? |
| 2 | `K` to `0.03` | The equation is now wrong for this motor. Does the network notice? |
| 3 | `PHYSICS_WEIGHT` to `1.0` | What happens when the physics counts less? |

## Part 4: Notes and push

Write `notes.md` with:

1. The difference between a normal network and a PINN, in one sentence
2. Why the physics loss works where there is no sensor
3. What each experiment showed

## Done when

- [ ] Part B predicts about 28 °C at 60 minutes
- [ ] Part C works without any measurements
- [ ] `notes.md` has your experiment results
- [ ] Everything is pushed

## Review questions

1. In Part C, why must you give the start temperature?
2. If you already know the exact formula, why is a PINN still interesting?
3. A real motor has an unknown `k`. How could a PINN help you find it?

## If something goes wrong

| Problem | Fix |
|---|---|
| Part B gives the same result as Part A | TODO 3 is not finished, or TODOs 1 and 2 are still empty |
| Part C is about 65 °C wrong | TODO 4 or TODO 2 is not finished |
| `does not require grad` | Add `create_graph=True` in TODO 1, and use `t_check`, not `t_line` |
| The numbers change when you run one cell again | Click **Restart**, then **Run All** |
