# Tasks 13 and 14: Learning from data with PyTorch

**Goal:** make PyTorch learn motor cooling from measurements, then check whether the result obeys the cooling rule.

In Task 09 you wrote the rule, and the computer calculated the temperatures. Now it is the other way round: you
have the temperatures, and the computer must **learn**. This is the last step before a physics-informed model.

This folder covers Tasks 13 and 14 of the [course plan](../../COURSE_PLAN.md#shorter-path). The cooling rule comes
from [Tasks 06 to 08](../task-06-to-08-maths-for-physics/LESSON.md).

## Part 1: Theory

### The problem

A motor is switched off at 90 °C, in a room at 25 °C. A sensor gives 13 temperatures, one every 5 minutes, and
each has a small error. You will learn from them in two ways:

| | Part A | Part B |
|---|---|---|
| **We know** | The equation, but not `k` | Only the measurements |
| **The computer learns** | 1 number: `k` | 1,153 numbers: the weights of a neural network |

### 1. A tensor is an array that can remember

A PyTorch **tensor** works like a NumPy array, with two extras: it can run on a GPU, and it can remember how it was
calculated. That memory is what lets PyTorch find slopes.

```python
x = torch.tensor(3.0, requires_grad=True)  # remember what happens to x
y = x**2
y.backward()  # find the slope of y
print(x.grad)  # tensor(6.)
```

At `x = 3`, `y` goes up about 6 times as fast as `x`. PyTorch finds this slope for you. This is called
**autograd**, and a slope is also called a **gradient**.

### 2. Gradient descent: walk downhill

The **loss** is one number that says how wrong the prediction is. To learn `k`, start with a guess, then repeat:

1. Calculate the loss.
2. Find the slope: does the loss go up or down when `k` grows?
3. Move `k` a little in the downhill direction.

```text
new k = k - learning rate x slope
```

![Gradient descent moves k towards the lowest loss, and the curve towards the measurements](figures/1_gradient_descent.png)

Each orange dot is one step. The steps get smaller near the bottom, because the slope gets flatter. The
**learning rate** sets the size of the steps.

### 3. A neural network learns the same way

A network has many weights instead of one `k`, but the training is the same: find the slope for every weight, then
move them all downhill.

| Part | What it does |
|---|---|
| `Linear(1, 32)` | Multiplies by weights and adds. Takes 1 number in, gives 32 out |
| `Tanh()` | Bends the result. Without it, the network could only draw a straight line |
| `Adam` | An optimiser: it moves the weights, and adapts the step size for each one |

![The network before training, after 300 steps and after 3000 steps](figures/2_network_learning.png)

The network never sees the equation. It only changes its weights until its curve fits the dots.

### 4. The slope of the network's own curve

Autograd can also answer another question: **how fast does the temperature change with time?**

![The slope of a cooling curve at three moments](figures/3_slope.png)

```python
slope = torch.autograd.grad(T.sum(), t)[0]
```

This gives `dT/dt` at every time in `t`. Now you can compare it with the cooling rule:

```text
physics error = slope of the network - (-k x (T - T_air))
```

| Slope | Tells you | Used for |
|---|---|---|
| Loss with respect to the weights | How to improve the network | Training |
| Temperature with respect to time | How fast the motor cools | Checking the physics |

A physics-informed model uses **both**. In this task you only measure the physics error. In the next one, the
network will be trained to make it small.

## Part 2: Project

Create `project/learn_cooling.py`. It runs, but four parts are missing:

```python
"""Learn motor cooling from measurements: first one number, then a neural network."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # save plots to files, no window needed
import matplotlib.pyplot as plt
import torch

T_AIR, T_START, TRUE_K = 25.0, 90.0, 0.05
K_STEP = 1e-6  # learning rate for k
NOISE = 1.5  # sensor error, deg C
STEPS = 3000  # training steps for the network

RESULTS = Path(__file__).resolve().parent.parent / "results"
RESULTS.mkdir(exist_ok=True)
torch.manual_seed(0)  # same random numbers every run


def cooling(t, k):
    return T_AIR + (T_START - T_AIR) * torch.exp(-k * t)


# 13 measurements, one every 5 minutes, with some sensor error
t_data = torch.linspace(0, 60, 13).reshape(-1, 1)
T_data = cooling(t_data, TRUE_K) + NOISE * torch.randn(13, 1)

# Part A: we know the equation, but not k
k = torch.tensor(0.02, requires_grad=True)  # a first guess
for step in range(30):
    prediction = cooling(t_data, k)
    # TODO 1: mean of (prediction - T_data) squared
    loss = 0.0 * prediction.mean()
    loss.backward()  # PyTorch calculates the slope and puts it in k.grad
    with torch.no_grad():
        # TODO 2: move k downhill: subtract K_STEP x k.grad from k
        k -= 0.0
        k.grad.zero_()  # clear the slope before the next step
print(f"Part A: learned k = {k.item():.4f}, true k = {TRUE_K}")

# Part B: a neural network that does not know the equation
net = torch.nn.Sequential(
    torch.nn.Linear(1, 32),
    torch.nn.Tanh(),
    torch.nn.Linear(32, 32),
    torch.nn.Tanh(),
    torch.nn.Linear(32, 1),
)


def model(t):
    return T_AIR + (T_START - T_AIR) * net(t / 60)  # keep the network's numbers small


optimiser = torch.optim.Adam(net.parameters(), lr=0.001)
for step in range(STEPS):
    loss = torch.mean((model(t_data) - T_data) ** 2)
    # TODO 3: three lines: clear the old slopes, calculate the new ones, update the weights

print(f"Part B: loss on the measurements = {loss.item():.2f}")

# Part C: how fast does the network say the motor is cooling?
t = torch.linspace(0, 60, 241).reshape(-1, 1).requires_grad_()
T = model(t)
# TODO 4: slope of T with respect to t, using torch.autograd.grad
slope = torch.zeros_like(T)
rule = -TRUE_K * (T - T_AIR)
physics_loss = torch.mean((slope - rule) ** 2)
worst = (T - cooling(t, TRUE_K)).abs().max()
print(f"Part C: worst error = {worst.item():.2f} deg C, physics loss = {physics_loss.item():.4f}")

# Plot the predictions, and the cooling speeds
t, T, slope, rule = (v.detach().numpy() for v in (t, T, slope, rule))
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.2), layout="constrained")
a.plot(t, cooling(torch.tensor(t), TRUE_K), color="#191919", linestyle=":", linewidth=2, label="Truth")
a.plot(t, cooling(torch.tensor(t), k.detach()), color="#257de0", linewidth=2, label="Part A: equation with learned k")
a.plot(t, T, color="#f47230", linewidth=2, label="Part B: neural network")
a.plot(t_data, T_data, "o", color="#191919", label="Measurements")
a.set(xlabel="Time (minutes)", ylabel="Temperature (°C)", title="Learned from 13 measurements")
a.legend()
b.plot(t, slope, color="#f47230", linewidth=2, label="Slope of the network")
b.plot(t, rule, "--", color="#257de0", linewidth=2, label="Slope the cooling rule asks for")
b.set(xlabel="Time (minutes)", ylabel="Change (°C per minute)", title="Does the network follow the physics?")
b.legend()
for ax in (a, b):
    ax.grid(alpha=0.25)
fig.savefig(RESULTS / "learn_cooling.png", dpi=150)
```

Run it from the main repo folder in Ubuntu:

```bash
source ~/venvs/physicsnemo/bin/activate
```

```bash
python tasks/task-13-to-14-pytorch/project/learn_cooling.py
```

It takes about 10 seconds and does not need the GPU. The plot is saved in `results/learn_cooling.png`.

<details>
<summary>Expected output (open this after you try)</summary>

```text
Part A: learned k = 0.0519, true k = 0.05
Part B: loss on the measurements = 1.20
Part C: worst error = 2.36 deg C, physics loss = 0.0405
```

The last digits may differ a little on another computer.

</details>

<details>
<summary>Answers (try first)</summary>

TODO 1:

```python
    loss = torch.mean((prediction - T_data) ** 2)
```

TODO 2:

```python
        k -= K_STEP * k.grad
```

TODO 3:

```python
    optimiser.zero_grad()
    loss.backward()
    optimiser.step()
```

TODO 4:

```python
slope = torch.autograd.grad(T.sum(), t)[0]
```

</details>

## Part 3: Experiments

Guess first, change one thing, run it, then put it back.

| # | Change | Question |
|---|---|---|
| 1 | `K_STEP` to `1e-5` | Does a bigger step find `k` faster? |
| 2 | `STEPS` to `30000` | The loss on the measurements falls. Do the worst error and the physics loss fall too? |
| 3 | `NOISE` to `0.0` | What changes when the sensor is perfect? |

**Experiment 2 is the important one.** Look at both plots carefully.

## Part 4: Notes and push

Write `notes.md` with:

1. What gradient descent does, in one sentence
2. The difference between the two slopes in the theory
3. What each experiment showed

## Done when

- [ ] The learned `k` is close to 0.05
- [ ] The network's curve follows the measurements
- [ ] `notes.md` has your experiment results
- [ ] Everything is pushed

## Review questions

1. Part A learned 1 number and Part B learned 1,153. Which one needs less data, and why?
2. In experiment 2, why can a lower loss give a worse model?
3. What could you add to the loss to stop the network from breaking the cooling rule?

## If something goes wrong

| Problem | Fix |
|---|---|
| `k` stays at 0.0200 | TODO 1 or TODO 2 is not finished |
| Part B loss is above 1000 | TODO 3 is not finished |
| The orange line in the right plot is flat at 0 | TODO 4 is not finished |
| `IndentationError` | The TODO 3 lines need 4 spaces, inside the `for` loop |
| `python` not found | Activate the environment |
