"""Draw the figures used in the Task 18 lesson."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # save plots to files, no window needed
import matplotlib.pyplot as plt
import torch

FOLDER = Path(__file__).resolve().parent
BLUE, ORANGE, RED, BLACK = "#257de0", "#f47230", "#dc3c3d", "#191919"
LENGTH, DURATION, ALPHA = 10.0, 120.0, 0.12


def exact(x, t):
    fading = torch.exp(torch.as_tensor(-ALPHA * (torch.pi / LENGTH) ** 2 * t))
    return 25 + 65 * torch.sin(torch.pi * x / LENGTH) * fading


# Figure 1: where each loss is checked
torch.manual_seed(0)
fig, ax = plt.subplots(figsize=(9, 5), layout="constrained")
ax.plot(LENGTH * torch.rand(250), DURATION * torch.rand(250), "o", color=ORANGE, markersize=4, label="Physics loss: the heat equation")
ax.plot(torch.linspace(0, LENGTH, 21), torch.zeros(21), "s", color=BLUE, markersize=7, clip_on=False, zorder=3, label="Start loss: 90 °C in the middle at 0 s")
for i, side in enumerate([0, LENGTH]):
    ax.plot(torch.full((13,), side), torch.linspace(0, DURATION, 13), "^", color=BLACK, markersize=8, clip_on=False, zorder=4, label="Edge loss: always 25 °C" if i == 0 else None)
ax.set(xlabel="Position along the rod (cm)", ylabel="Time (s)", xlim=(0, LENGTH), ylim=(0, DURATION), title="Each loss is checked in a different place")
fig.legend(loc="outside lower center", ncols=3, fontsize=9)
fig.savefig(FOLDER / "1_three_losses.png", dpi=150)
plt.close(fig)

# Figure 2: temperature, slope and bend at the start
x = torch.linspace(0, LENGTH, 201).reshape(-1, 1).requires_grad_()
T = exact(x, 0.0)
slope = torch.autograd.grad(T.sum(), x, create_graph=True)[0]
bend = torch.autograd.grad(slope.sum(), x)[0]
fig, axes = plt.subplots(1, 3, figsize=(13, 3.9), layout="constrained")
for ax, y, colour, title, unit in [
    (axes[0], T, ORANGE, "1. Temperature", "°C"),
    (axes[1], slope, BLUE, "2. Slope of the temperature", "°C per cm"),
    (axes[2], bend, RED, "3. Slope of the slope = bend", "°C per cm²"),
]:
    ax.plot(x.detach(), y.detach(), color=colour, linewidth=2.5)
    ax.axvline(5, color=BLACK, linestyle=":", linewidth=1)
    ax.set(xlabel="Position (cm)", ylabel=unit, title=title)
    ax.grid(alpha=0.25)
for ax in axes[1:]:
    ax.axhline(0, color=BLACK, linewidth=1)
fig.savefig(FOLDER / "2_slope_of_slope.png", dpi=150)
plt.close(fig)

# Figure 3: the network during training
torch.manual_seed(0)
net = torch.nn.Sequential(
    torch.nn.Linear(2, 32), torch.nn.Tanh(), torch.nn.Linear(32, 32), torch.nn.Tanh(), torch.nn.Linear(32, 1)
)


def temperature(x, t):
    return 25 + 65 * net(torch.cat([x / LENGTH, t / DURATION], dim=1))


def slope_of(y, v):
    return torch.autograd.grad(y.sum(), v, create_graph=True)[0]


x_check = (LENGTH * torch.rand(1000, 1)).requires_grad_()
t_check = (DURATION * torch.rand(1000, 1)).requires_grad_()
x_line = torch.linspace(0, LENGTH, 51).reshape(-1, 1)
t_edge = torch.linspace(0, DURATION, 51).reshape(-1, 1)
optimiser = torch.optim.Adam(net.parameters(), lr=0.005)
moments = [0, 100, 300, 3000]
fig, axes = plt.subplots(1, 4, figsize=(14, 3.9), sharey=True, layout="constrained")
for step in range(3001):
    if step in moments:
        ax = axes[moments.index(step)]
        for t, colour in [(0.0, ORANGE), (120.0, BLUE)]:
            ax.plot(x_line, temperature(x_line, torch.full_like(x_line, t)).detach(), color=colour, linewidth=2.5, label=f"Network, {t:.0f} s")
            ax.plot(x_line[::3], exact(x_line, t)[::3], "o", color=BLACK, markersize=3.5, label="True answer" if t else None)
        ax.set(xlabel="Position (cm)", title=f"{step} steps")
        ax.grid(alpha=0.25)
    T = temperature(x_check, t_check)
    physics = torch.mean((slope_of(T, t_check) - ALPHA * slope_of(slope_of(T, x_check), x_check)) ** 2)
    start = torch.mean((temperature(x_line, torch.zeros_like(x_line)) - exact(x_line, 0.0)) ** 2)
    left = temperature(torch.zeros_like(t_edge), t_edge)
    right = temperature(torch.full_like(t_edge, LENGTH), t_edge)
    loss = 1000 * physics + start + torch.mean((left - 25) ** 2) + torch.mean((right - 25) ** 2)
    optimiser.zero_grad()
    loss.backward()
    optimiser.step()
axes[0].set_ylabel("Temperature (°C)")
handles, labels = axes[0].get_legend_handles_labels()
fig.legend(handles, labels, loc="outside lower center", ncols=3)
fig.savefig(FOLDER / "3_learning.png", dpi=150)
