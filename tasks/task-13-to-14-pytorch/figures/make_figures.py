"""Draw the figures used in the PyTorch lesson."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # save plots to files, no window needed
import matplotlib.pyplot as plt
import torch

FOLDER = Path(__file__).resolve().parent
BLUE, ORANGE, INK = "#257de0", "#f47230", "#191919"
torch.manual_seed(0)


def cooling(t, k):
    return 25 + 65 * torch.exp(-k * t)


t_data = torch.linspace(0, 60, 13).reshape(-1, 1)
T_data = cooling(t_data, 0.05) + 1.5 * torch.randn(13, 1)
t = torch.linspace(0, 60, 241).reshape(-1, 1)


def loss_for(k):
    return torch.mean((cooling(t_data, k) - T_data) ** 2)


# Figure 1: gradient descent walks down the loss curve
k = torch.tensor(0.02, requires_grad=True)
path = []
for _ in range(41):
    loss = loss_for(k)
    path.append((k.item(), loss.item()))
    (gradient,) = torch.autograd.grad(loss, k)
    k = (k - 2e-7 * gradient).detach().requires_grad_()
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.2), layout="constrained")
values = torch.linspace(0.015, 0.1, 200)
a.plot(values, [loss_for(v) for v in values], color=BLUE, linewidth=2)
a.plot(*zip(*path), "o-", color=ORANGE, markersize=7, label="Each step of gradient descent")
a.annotate("First guess: k = 0.02", path[0], (12, 0), textcoords="offset points", va="center", color=INK)
best = min(values, key=loss_for)
a.annotate("Lowest loss", (best, loss_for(best)), (0, 45), textcoords="offset points", ha="center", color=INK,
           arrowprops={"arrowstyle": "-|>", "color": INK})
a.set(xlabel="Cooling rate k", ylabel="Loss", title="Walk downhill to the lowest loss")
a.legend()
b.plot(t_data, T_data, "o", color=INK, label="Measurements")
b.plot(t, cooling(t, path[0][0]), "--", color=ORANGE, linewidth=2, label="First guess")
b.plot(t, cooling(t, path[2][0]), color=ORANGE, alpha=0.5, linewidth=2, label="After 2 steps")
b.plot(t, cooling(t, path[-1][0]), color=BLUE, linewidth=2, label="After 40 steps")
b.set(xlabel="Time (minutes)", ylabel="Temperature (°C)", title="The curve moves to the measurements")
b.legend()
for ax in (a, b):
    ax.grid(alpha=0.25)
fig.savefig(FOLDER / "1_gradient_descent.png", dpi=150)
plt.close(fig)

# Figure 2: a network before, during and after training
torch.manual_seed(0)
net = torch.nn.Sequential(
    torch.nn.Linear(1, 32), torch.nn.Tanh(), torch.nn.Linear(32, 32), torch.nn.Tanh(), torch.nn.Linear(32, 1)
)
optimiser = torch.optim.Adam(net.parameters(), lr=0.001)
fig, axes = plt.subplots(1, 3, figsize=(12, 4), sharey=True, layout="constrained")
for step in range(3001):
    loss = torch.mean((25 + 65 * net(t_data / 60) - T_data) ** 2)
    if step in (0, 300, 3000):
        ax = axes[(0, 300, 3000).index(step)]
        ax.plot(t_data, T_data, "o", color=INK, label="Measurements")
        ax.plot(t, (25 + 65 * net(t / 60)).detach(), color=ORANGE, linewidth=2.5, label="Network")
        ax.set(xlabel="Time (minutes)", title=f"{step} training steps, loss {loss.item():.1f}")
        ax.grid(alpha=0.25)
    optimiser.zero_grad()
    loss.backward()
    optimiser.step()
axes[0].set_ylabel("Temperature (°C)")
axes[0].legend()
fig.savefig(FOLDER / "2_network_learning.png", dpi=150)
plt.close(fig)

# Figure 3: autograd gives the slope of a curve at any point
fig, ax = plt.subplots(figsize=(9, 4.5), layout="constrained")
ax.plot(t, cooling(t, 0.05), color=BLUE, linewidth=2)
for minute in (5.0, 20.0, 45.0):
    point = torch.tensor(minute, requires_grad=True)
    T = cooling(point, 0.05)
    slope = torch.autograd.grad(T, point)[0].item()
    near = torch.tensor([minute - 6, minute + 6])
    ax.plot(near, T.item() + slope * (near - minute), color=ORANGE, linewidth=3)
    ax.plot(minute, T.item(), "o", color=ORANGE, markersize=9)
    ax.annotate(f"{slope:.2f} °C per minute", (minute, T.item()), (14, 12), textcoords="offset points", color=INK)
ax.set(xlabel="Time (minutes)", ylabel="Temperature (°C)", title="The slope is how fast the temperature changes")
ax.grid(alpha=0.25)
fig.savefig(FOLDER / "3_slope.png", dpi=150)
print("Steps for k:", [round(p[0], 4) for p in path])
