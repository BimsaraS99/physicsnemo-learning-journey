# Task 02: Your first PhysicsNeMo model

**Goal:** install PhysicsNeMo, then train a small AI model that predicts how a motor cools down.

## Part 1: Theory

### The physics: how a hot motor cools

A motor stops at 90 °C in a room at 25 °C. It cools quickly at first, then more slowly as it gets
close to room temperature. This is **Newton's law of cooling**:

```text
dT/dt = -k (T - T_air)
```

| Symbol | Meaning |
|---|---|
| `T` | Motor temperature (°C) |
| `t` | Time (minutes) |
| `dT/dt` | How fast the temperature changes (°C per minute) |
| `T_air` | Room temperature (°C) |
| `k` | Cooling rate (per minute). Bigger means faster cooling |

In words: **the hotter the motor is compared with the room, the faster it cools.**

This equation has an exact solution:

```text
T(t) = T_air + (T_start - T_air) * exp(-k t)
```

**Maintenance link:** a blocked fan or dirty cooling fins make `k` smaller. If you can track `k`, you
can detect a cooling problem.

### The AI: a surrogate model

A **surrogate** is a fast AI copy of a slower calculation. Ours takes two numbers and returns one:

```text
time t, cooling rate k  -->  neural network  -->  temperature T
```

Our formula is already fast, so no surrogate is needed here. We use it because we can check the AI
against the exact answer. Later, the same method replaces simulations that are slow.

### How the network learns

1. **Predict:** the network guesses temperatures.
2. **Loss:** measure how wrong it is, as one number.
3. **Backward:** work out how each weight affected the error.
4. **Step:** change the weights a little to reduce the error.
5. Repeat thousands of times.

### Three rules used in the code

- **Scale the numbers.** Networks learn better when inputs and outputs are around 0 to 1.
- **Test on unseen data.** A model can look good on its training data and still be poor.
- **Stay in range.** Do not trust a model outside the range it was trained on.

### Which part is PhysicsNeMo?

| Part | From |
|---|---|
| `FullyConnected`, the network | PhysicsNeMo |
| `.mdlus` files, which store the settings and the weights together | PhysicsNeMo |
| Loss, optimiser, GPU | PyTorch |

This first model learns **only from data**. It does not know the cooling equation. Teaching it the
equation is what "physics-informed" means, and that comes later.

## Part 2: Install

Open **Ubuntu 24.04** from the Start menu. Run these commands there, not in PowerShell.

**1. Install `uv`**, a fast Python package installer:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Close Ubuntu and open it again so that it finds `uv`.

**2. Create a virtual environment.** This is a private folder of Python packages for this course:

```bash
uv venv ~/venvs/physicsnemo --python 3.12
```

**3. Activate it.** Do this every time you open Ubuntu:

```bash
source ~/venvs/physicsnemo/bin/activate
```

**4. Install PhysicsNeMo.** This downloads about 3.4 GB:

```bash
uv pip install "nvidia-physicsnemo[sym]" matplotlib
```

**5. Check it:**

```bash
python -c "import torch, physicsnemo; print(physicsnemo.__version__, torch.cuda.is_available())"
```

You should see a version number and `True`. `True` means PyTorch can use your GPU.

Tested on 2026-12-24 with PhysicsNeMo 2.3.0, PyTorch 2.16.0 and Python 3.12 on an RTX 5050 Laptop GPU.
The project script below runs in about 30 seconds.

## Part 3: Project

Create `tasks/task-02-first-model/project/train_cooling.py`. Type it instead of pasting if you can,
because you will notice more:

```python
"""Train a PhysicsNeMo network to predict how a motor cools."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # save plots to files, no window needed
import matplotlib.pyplot as plt
import torch
from physicsnemo.core import Module
from physicsnemo.models.mlp.fully_connected import FullyConnected

T_AIR = 25.0  # room temperature, deg C
T_START = 90.0  # motor temperature when it stops, deg C
MAX_MINUTES = 60.0
K_MIN, K_MAX = 0.02, 0.10  # cooling rate, per minute

HERE = Path(__file__).resolve().parent
RESULTS = HERE.parent / "results"
CHECKPOINTS = HERE / "checkpoints"
RESULTS.mkdir(exist_ok=True)
CHECKPOINTS.mkdir(exist_ok=True)

torch.manual_seed(0)
device = "cuda" if torch.cuda.is_available() else "cpu"
print("Device:", device)


def true_temperature(minutes, k):
    """Exact solution of Newton's law of cooling."""
    return T_AIR + (T_START - T_AIR) * torch.exp(-k * minutes)


def scale_inputs(minutes, k):
    """Put time and cooling rate in the range 0 to 1."""
    return torch.cat([minutes / MAX_MINUTES, (k - K_MIN) / (K_MAX - K_MIN)], dim=1)


def scale_temperature(temperature):
    return (temperature - T_AIR) / (T_START - T_AIR)


def unscale_temperature(scaled):
    return T_AIR + scaled * (T_START - T_AIR)


def random_samples(n):
    minutes = torch.rand(n, 1, device=device) * MAX_MINUTES
    k = K_MIN + torch.rand(n, 1, device=device) * (K_MAX - K_MIN)
    return minutes, k, true_temperature(minutes, k)


# 1. Data: separate samples for training and testing
train_minutes, train_k, train_temp = random_samples(2000)
test_minutes, test_k, test_temp = random_samples(500)

# 2. Model: 2 inputs (time, k) and 1 output (temperature)
model = FullyConnected(
    in_features=2, layer_size=64, out_features=1, num_layers=3
).to(device)

# 3. Training
optimizer = torch.optim.Adam(model.parameters(), lr=1e-3)
x = scale_inputs(train_minutes, train_k)
y = scale_temperature(train_temp)

for step in range(3001):
    optimizer.zero_grad()
    loss = torch.mean((model(x) - y) ** 2)
    loss.backward()
    optimizer.step()
    if step % 500 == 0:
        print(f"step {step:5d}  loss {loss.item():.6f}")

# 4. Test on data the model has never seen
model.eval()
with torch.no_grad():
    predicted = unscale_temperature(model(scale_inputs(test_minutes, test_k)))
error = (predicted - test_temp).abs()
print(f"Mean error: {error.mean().item():.3f} deg C")
print(f"Worst error: {error.max().item():.3f} deg C")

# 5. Save, reload, and check that both models agree
checkpoint = CHECKPOINTS / "cooling.mdlus"
model.save(str(checkpoint))
reloaded = Module.from_checkpoint(str(checkpoint)).to(device).eval()
with torch.no_grad():
    same = torch.allclose(model(x), reloaded(x), atol=1e-6)
print("Reloaded model gives the same output:", same)

# 6. Plot one cooling curve
PLOT_MINUTES = 60.0
PLOT_K = 0.05
minutes = torch.linspace(0, PLOT_MINUTES, 200, device=device).unsqueeze(1)
k = torch.full_like(minutes, PLOT_K)
with torch.no_grad():
    curve = unscale_temperature(reloaded(scale_inputs(minutes, k)))

plt.figure(figsize=(7, 4))
plt.plot(minutes.cpu(), true_temperature(minutes, k).cpu(), label="Exact")
plt.plot(minutes.cpu(), curve.cpu(), "--", label="PhysicsNeMo model")
plt.xlabel("Time (minutes)")
plt.ylabel("Motor temperature (°C)")
plt.title(f"Motor cooling, k = {PLOT_K} per minute")
plt.legend()
plt.tight_layout()
plt.savefig(RESULTS / "cooling.png", dpi=150)
print("Plot saved to", RESULTS / "cooling.png")
```

Run it in Ubuntu, with the environment active:

```bash
cd /mnt/c/Omniverse/PhysicsNeMo
```

```bash
python tasks/task-02-first-model/project/train_cooling.py
```

## Part 4: Experiments

Change one thing at a time, and put it back afterwards. **Write your guess before you run it.**

| # | Change | Question |
|---|---|---|
| 1 | Training samples: 2000 to 20 | What happens to the worst error? |
| 2 | `range(3001)` to `range(201)` | Has the model finished learning? |
| 3 | `PLOT_MINUTES` to 180 | What does the model do after 60 minutes, where it has no training data? |

Experiment 3 is the most important. Save that plot under another name, such as
`results/outside_range.png`, because it shows why physics-informed models are useful.

## Part 5: Notes and push

Write `notes.md` in your own words:

1. What does the cooling equation say?
2. What is a surrogate model?
3. What did each experiment show? Include your guess and the real result.

Then commit and push. The `.gitignore` keeps the `.mdlus` file out of GitHub.

## Done when

- [ ] The install check prints a version and `True`
- [ ] The script prints the test errors, and the reloaded model gives the same output
- [ ] `results/` has the normal plot and the outside-range plot
- [ ] `notes.md` has your three experiment results
- [ ] Everything is pushed

## Review questions

1. A motor's `k` drops from 0.05 to 0.03. Does it cool faster or slower, and what could be wrong?
2. Why do we test on samples that were not used for training?
3. Why did the model go wrong after 60 minutes, when the exact formula did not?

## If something goes wrong

| Problem | Fix |
|---|---|
| `uv: command not found` | Close Ubuntu and open it again |
| `No module named physicsnemo` | Activate the environment (Part 2, step 3) |
| The GPU check prints `False` | Run `nvidia-smi` in Ubuntu and share the output |
| Any other error | Share the full message |
