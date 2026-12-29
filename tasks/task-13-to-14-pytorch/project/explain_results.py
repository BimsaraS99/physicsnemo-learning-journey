"""Make the figures that explain the results of learn_cooling.ipynb."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # save plots to files, no window needed
import matplotlib.pyplot as plt
import torch

T_AIR, T_START, TRUE_K = 25.0, 90.0, 0.05
BLUE, ORANGE, RED, BLACK = "#257de0", "#f47230", "#dc3c3d", "#191919"

FOLDER = Path(__file__).resolve().parent.parent / "results" / "explained"
FOLDER.mkdir(parents=True, exist_ok=True)


def cooling(t, k):
    return T_AIR + (T_START - T_AIR) * torch.exp(-k * t)


torch.manual_seed(0)
t_data = torch.linspace(0, 60, 13).reshape(-1, 1)
T_data = cooling(t_data, TRUE_K) + 1.5 * torch.randn(13, 1)
t = torch.linspace(0, 60, 241).reshape(-1, 1).requires_grad_()
minutes = t.detach().flatten()

# Figure 1: what k means
fig, ax = plt.subplots(figsize=(9, 4.5), layout="constrained")
for k, colour, name in [(0.02, RED, "poor cooling"), (0.05, ORANGE, "our motor"), (0.10, BLUE, "strong cooling")]:
    curve = cooling(minutes, k)
    ax.plot(minutes, curve, color=colour, linewidth=2.5, label=f"k = {k:.2f}, {name}")
    ax.plot(20, curve[80], "o", color=colour, markersize=8)
    ax.annotate(f"{curve[80]:.1f} °C", (20, curve[80]), (8, 8), textcoords="offset points", color=BLACK)
ax.axhline(T_AIR, color=BLACK, linestyle="--", linewidth=1)
ax.text(1, T_AIR - 3.5, "Air: 25 °C", color=BLACK)
ax.set(xlabel="Time (minutes)", ylabel="Temperature (°C)", ylim=(18, 95), title="A bigger k means faster cooling")
ax.legend()
ax.grid(alpha=0.25)
fig.savefig(FOLDER / "1_what_k_means.png", dpi=150)
plt.close(fig)


def train(steps):
    torch.manual_seed(0)
    net = torch.nn.Sequential(
        torch.nn.Linear(1, 32), torch.nn.Tanh(), torch.nn.Linear(32, 32), torch.nn.Tanh(), torch.nn.Linear(32, 1)
    )
    optimiser = torch.optim.Adam(net.parameters(), lr=0.001)
    for _ in range(steps):
        loss = torch.mean((T_AIR + (T_START - T_AIR) * net(t_data / 60) - T_data) ** 2)
        optimiser.zero_grad()
        loss.backward()
        optimiser.step()
    T = T_AIR + (T_START - T_AIR) * net(t / 60)
    slope = torch.autograd.grad(T.sum(), t)[0]
    rule = -TRUE_K * (T - T_AIR)
    worst = (T - cooling(t, TRUE_K)).abs().max().item()
    physics = torch.mean((slope - rule) ** 2).item()
    print(f"{steps} steps: loss {loss.item():.2f}, worst error {worst:.2f} deg C, physics loss {physics:.3f}")
    return [v.detach().flatten() for v in (T, slope, rule)], loss.item(), worst, physics


# Figures 2 and 3: the network after normal training, and after far too much training
for number, name, steps in [(2, "network_and_physics", 3000), (3, "too_much_training", 30000)]:
    (T, slope, rule), loss, worst, physics = train(steps)
    fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.4), layout="constrained")
    a.plot(minutes, cooling(minutes, TRUE_K), ":", color=BLACK, linewidth=2, label="Truth")
    a.plot(minutes, T, color=ORANGE, linewidth=2.5, label="Network")
    a.plot(t_data, T_data, "o", color=BLACK, label="Measurements")
    a.set(ylabel="Temperature (°C)", title=f"Loss {loss:.2f}, worst error {worst:.1f} °C")
    b.fill_between(minutes, slope, rule, color=RED, alpha=0.2, label="Physics error")
    b.plot(minutes, slope, color=ORANGE, linewidth=2.5, label="Slope of the network")
    b.plot(minutes, rule, "--", color=BLUE, linewidth=2, label="Slope the rule asks for")
    b.set(ylabel="Change (°C per minute)", ylim=(-8.5, 0.5), title=f"Physics loss {physics:.2f}")
    for ax in (a, b):
        ax.set_xlabel("Time (minutes)")
        ax.grid(alpha=0.25)
        ax.legend()
    fig.suptitle(f"After {steps} training steps")
    fig.savefig(FOLDER / f"{number}_{name}.png", dpi=150)
    plt.close(fig)
print("Figures saved to", FOLDER)
