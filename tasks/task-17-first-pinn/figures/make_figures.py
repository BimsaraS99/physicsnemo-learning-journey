"""Draw the figures used in the Task 17 lesson."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # save plots to files, no window needed
import matplotlib.pyplot as plt
import torch

FOLDER = Path(__file__).resolve().parent
BLUE, ORANGE, RED, BLACK = "#257de0", "#f47230", "#dc3c3d", "#191919"


def cooling(t):
    return 25 + 65 * torch.exp(-0.05 * t)


def new_network():
    torch.manual_seed(0)
    return torch.nn.Sequential(
        torch.nn.Linear(1, 32), torch.nn.Tanh(), torch.nn.Linear(32, 32), torch.nn.Tanh(), torch.nn.Linear(32, 1)
    )


def temperature(net, t):
    return 25 + 65 * net(t / 60)


torch.manual_seed(0)
t_data = torch.linspace(0, 20, 5).reshape(-1, 1)
T_data = cooling(t_data) + 1.5 * torch.randn(5, 1)
t = torch.linspace(0, 60, 241).reshape(-1, 1)

# Figure 1: a network that learned only from the measurements
net = new_network()
optimiser = torch.optim.Adam(net.parameters(), lr=0.001)
for _ in range(3000):
    loss = torch.mean((temperature(net, t_data) - T_data) ** 2)
    optimiser.zero_grad()
    loss.backward()
    optimiser.step()
fig, ax = plt.subplots(figsize=(9, 4.5), layout="constrained")
ax.axvspan(20, 60, color=RED, alpha=0.07)
ax.plot(t, cooling(t), ":", color=BLACK, linewidth=2, label="Truth")
ax.plot(t, temperature(net, t).detach(), color=ORANGE, linewidth=2.5, label="Network")
ax.plot(t_data, T_data, "o", color=BLACK, markersize=8, label="Measurements")
ax.axhline(25, color=BLUE, linestyle="--", linewidth=1)
ax.text(1, 26.5, "Air: 25 °C", color=BLACK)
ax.text(40, 86, "No measurements here", ha="center", color=BLACK, size=12)
ax.set(xlabel="Time (minutes)", ylabel="Temperature (°C)", ylim=(0, 95), title="Trained on 5 measurements: it cools below the air temperature")
ax.legend(loc="lower left")
ax.grid(alpha=0.25)
fig.savefig(FOLDER / "1_the_problem.png", dpi=150)
plt.close(fig)

# Figure 2: what each loss checks, for the same wrong curve
wrong = 80 - 0.8 * t
fig, (a, b) = plt.subplots(1, 2, figsize=(11.5, 4.5), sharey=True, layout="constrained")
for ax in (a, b):
    ax.plot(t, wrong, color=ORANGE, linewidth=2.5, label="Curve of the network")
    ax.set(xlabel="Time (minutes)", ylim=(15, 102))
    ax.grid(alpha=0.25)
gaps = 80 - 0.8 * t_data
a.vlines(t_data, torch.minimum(gaps, T_data), torch.maximum(gaps, T_data), color=RED, linewidth=3, label="Data error")
a.plot(t_data, T_data, "o", color=BLACK, markersize=8, label="Measurements")
a.set(ylabel="Temperature (°C)", title="Data loss: is the curve close to the dots?")
for minute in range(3, 60, 9):
    height = 80 - 0.8 * minute
    slope = -0.05 * (height - 25)
    near = torch.tensor([minute - 3.0, minute + 3.0])
    b.plot(near, height + slope * (near - minute), color=BLUE, linewidth=3, label="Slope the rule asks for" if minute == 3 else None)
    b.plot(minute, height, "o", color="white", markeredgecolor=BLACK, markersize=8, label="Check points" if minute == 3 else None)
b.set_title("Physics loss: does the curve have the right slope?")
a.legend()
b.legend()
fig.savefig(FOLDER / "2_two_losses.png", dpi=150)
plt.close(fig)

# Figure 3: learning from the physics only
net = new_network()
optimiser = torch.optim.Adam(net.parameters(), lr=0.001)
t_check = torch.linspace(0, 60, 61).reshape(-1, 1).requires_grad_()
moments = [0, 200, 1000, 3000]
fig, axes = plt.subplots(1, 4, figsize=(14, 3.8), sharey=True, layout="constrained")
for step in range(3001):
    if step in moments:
        ax = axes[moments.index(step)]
        ax.plot(t, cooling(t), ":", color=BLACK, linewidth=2, label="Truth")
        ax.plot(t, temperature(net, t).detach(), color=ORANGE, linewidth=2.5, label="Network")
        ax.plot(0, 90, "s", color=BLUE, markersize=9, label="Known start: 90 °C", clip_on=False)
        ax.set(xlabel="Time (minutes)", title=f"{step} steps")
        ax.grid(alpha=0.25)
    T = temperature(net, t_check)
    slope = torch.autograd.grad(T.sum(), t_check, create_graph=True)[0]
    loss = 100 * torch.mean((slope + 0.05 * (T - 25)) ** 2) + torch.mean((temperature(net, torch.zeros(1, 1)) - 90) ** 2)
    optimiser.zero_grad()
    loss.backward()
    optimiser.step()
axes[0].set_ylabel("Temperature (°C)")
axes[0].legend(loc="center right", fontsize=9)
fig.savefig(FOLDER / "3_physics_only.png", dpi=150)
