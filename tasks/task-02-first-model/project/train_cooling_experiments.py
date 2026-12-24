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
PLOT_MINUTES = 180.0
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