# Heat PINN cheat sheet

How a network solves the heat equation without a dataset. Used in the
[Task 18 lesson](../../tasks/task-18-heat-pinn/LESSON.md). For the basic idea, see the
[PINN cheat sheet](../task-17-first-pinn/pinn.md).

**Ground truth (GT)** means the correct answer that a prediction is compared with.

## 1. How can a network learn without data?

A network does not need data to learn. It needs **a number that says how wrong it is**. An equation can give that number.

It is like solving `x + 3 = 10` by guessing. If you try `x = 5`, you get 8, not 10. Nobody told you the answer, but the
equation showed you the error.

At one check point in the rod:

1. The network guesses the temperature.
2. Autograd gives the slopes of that guess, for example `T_t = -0.2` and `T_xx = -5`.
3. The heat equation says that `T_t` should be `0.12 x -5 = -0.6`.
4. The error is `-0.2 - (-0.6) = 0.4`, so this guess cools too slowly.
5. Training changes the weights a little to make the error smaller.

## 2. What do we give the network?

| Given | Is it measured data? |
|---|---|
| The heat equation | No, it is a physics rule |
| `ALPHA` | No, it is a property of the material |
| The start temperature and the edge temperature | No, they describe the problem. For a real rod you would measure them |
| Check points | No, they are only places and times where the equation is checked |

The solver from Task 09 is used only after the training, to check the answer.

## 3. Does the equation give the GT temperature?

No. The equation never says "it is 70 °C here". It only says that two slopes must agree:

```text
T_t   must be equal to   ALPHA x T_xx
```

Both sides come from the network's own guess, so the target is **error = 0**, not a temperature.

| Part of the loss | Compared with | Has GT? |
|---|---|---|
| Physics, inside the rod | 0 | No |
| Start, at 0 seconds | The known start temperature | Yes |
| Edges, at both ends | 25 °C | Yes |

**The true values are known only on the borders, and the equation fills in everything inside.**

## 4. What does the full loss look like?

$$
L = 1000 \cdot L_{\text{physics}} + L_{\text{start}} + L_{\text{edge}}
$$

$$
L_{\text{physics}} = \frac{1}{1000} \sum_{i=1}^{1000} \left( \frac{\partial T}{\partial t} - \alpha \frac{\partial^2 T}{\partial x^2} \right)^2
$$

$$
L_{\text{start}} = \frac{1}{51} \sum_{i=1}^{51} \left( T(x_i, 0) - T_{\text{start}}(x_i) \right)^2
$$

$$
L_{\text{edge}} = \frac{1}{51} \sum_{i=1}^{51} \left( T(0, t_i) - 25 \right)^2 + \frac{1}{51} \sum_{i=1}^{51} \left( T(10, t_i) - 25 \right)^2
$$

Each one is the average of (something that should be 0) squared. In code, that is `torch.mean(error**2)`.

| Symbol | Meaning | In the code |
|---|---|---|
| $T(x, t)$ | The network's temperature at place $x$ and time $t$ | `temperature(x, t)` |
| $\frac{\partial T}{\partial t}$ | How fast it changes in time | `T_t` |
| $\frac{\partial^2 T}{\partial x^2}$ | The bend along the rod | `T_xx` |
| $\alpha$ | How fast heat spreads | `ALPHA` |

## 5. Does the code switch between the losses?

No. All three are calculated in **every** training step and added into one number. Each loss has its own list of points,
so no rule is needed to choose:

| Loss | Points |
|---|---|
| Physics | 1000 random places and times inside the rod |
| Start | 51 places, all at 0 seconds |
| Edges | 51 times at each end |

It is like an exam with three sections and one total mark. The weights (1000, 1 and 1) say how important each section is.

## 6. Why are the start and edges needed?

Many answers obey the heat equation. A rod that is 25 °C everywhere obeys it perfectly, because nothing changes and
nothing bends. The start and edges say **which** rod we mean, so only one answer is left.

**A loss near 0 does not prove that the answer is right.** It only means that the network obeys everything you told it.

## 7. How is a loss calculated?

A loss is one number that says how wrong the network is. For example, the left end should be 25 °C, but the network says
28 °C:

1. Mistake: `28 - 25 = 3`
2. Squared: `3² = 9`
3. Take the mean over all the points

Squaring makes +3 and -3 equally bad, and makes big mistakes count much more than small ones.

The physics loss works the same way, but it compares two **speeds**, not two temperatures. For example, with
`T_t = -0.5` and `T_xx = -6`:

```text
error = -0.5 - (0.12 x -6) = -0.5 + 0.72 = 0.22
```

The equation says this point should cool by 0.72 °C each second, but the network cools it by only 0.5.

Now add three example losses, 0.048 (physics), 100 (start) and 4 (edge):

```text
loss = 1000 x 0.048 + 100 + 4 = 152
```

Without the 1000, the physics would be only 0.048 of 104, and the network would almost ignore it.

![The loss of four possible answers](../../tasks/task-18-heat-pinn/results/explained/2_loss_of_four_answers.png)

## 8. What does T(0, t) mean?

The brackets hold the two inputs, always in the same order: **T(place, time)**.

| Written | Read it as |
|---|---|
| `T(0, 30)` | Left end, after 30 seconds |
| `T(5, 0)` | Middle, at the start |
| `T(0, t)` | Left end, at **any time** |
| `T(10, t)` | Right end, at **any time** |
| `T(x, 0)` | **Any place**, at the start |

`T(0, t)` is like a sensor fixed to the left end: the place never changes, but the time does.

## 9. Is the edge loss only there to keep both ends at 25 °C?

Yes, that is its only job. But it helps the whole rod, because heat leaves through the ends and every point is connected
to its neighbours.

The heat equation does not say what is touching the ends. These rods all follow the same equation:

| At the ends | What happens |
|---|---|
| Held at 25 °C (our rod) | Heat escapes, and the rod cools towards 25 °C |
| Held at 60 °C | The rod settles at 60 °C |
| Insulated | No heat escapes, and the rod stays warm |

This rule is called a **boundary condition**. The start rule is called an **initial condition**.

## 10. How do I read the heat equation with numbers?

$$
\frac{\partial T}{\partial t} = \alpha \frac{\partial^2 T}{\partial x^2}
$$

**Speed of heating or cooling = material number x bend.** For points 1 cm apart, the bend is about
`left - 2 x point + right`:

| Left | Point | Right | Bend | The point |
|---|---|---|---|---|
| 80 | 90 | 84 | -16 | Hotter than its neighbours, so it **cools** |
| 60 | 50 | 60 | +20 | Colder than its neighbours, so it **warms** |
| 40 | 50 | 60 | 0 | Exactly the average, so it **does not change** |

For the first row, `0.12 x -16 = -1.92`, so the point cools by about 1.9 °C each second at that moment.

The solver uses this equation to **calculate** the next temperature. The PINN uses it to **check** its own answer. For
more, see the [heat equation cheat sheet](../task-09-heat-in-a-rod/heat-equation.md).
