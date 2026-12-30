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
