"""Make the figures that explain the results of first_pinn.ipynb."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # save plots to files, no window needed
import matplotlib.pyplot as plt
import torch

T_AIR, T_START, TRUE_K = 25.0, 90.0, 0.05
BLUE, ORANGE, RED, BLACK = "#257de0", "#f47230", "#dc3c3d", "#191919"

FOLDER = Path(__file__).resolve().parent.parent / "results" / "explained"
FOLDER.mkdir(parents=True, exist_ok=True)


def cooling(t, k=TRUE_K):
    return T_AIR + (T_START - T_AIR) * torch.exp(-k * t)


torch.manual_seed(0)
t_data = torch.linspace(0, 20, 5).reshape(-1, 1)
T_data = cooling(t_data) + 1.5 * torch.randn(5, 1)
t_line = torch.linspace(0, 60, 241).reshape(-1, 1)
truth = cooling(t_line)


def temperature(net, t):
    return T_AIR + (T_START - T_AIR) * net(t / 60)


def train(name, use_data=True, use_physics=True, k=TRUE_K, last_check=60.0, weight=100.0):
    """Train one network as in the notebook, and return its curve and worst error."""
    torch.manual_seed(0)
    net = torch.nn.Sequential(
        torch.nn.Linear(1, 32), torch.nn.Tanh(), torch.nn.Linear(32, 32), torch.nn.Tanh(), torch.nn.Linear(32, 1)
    )
    optimiser = torch.optim.Adam(net.parameters(), lr=0.001)
    t_check = torch.linspace(0, last_check, 61).reshape(-1, 1).requires_grad_()
    for _ in range(3000):
        if use_data:
            loss = torch.mean((temperature(net, t_data) - T_data) ** 2)
        else:
            loss = torch.mean((temperature(net, torch.zeros(1, 1)) - T_START) ** 2)
        if use_physics:
            T = temperature(net, t_check)
            slope = torch.autograd.grad(T.sum(), t_check, create_graph=True)[0]
            loss = loss + weight * torch.mean((slope + k * (T - T_AIR)) ** 2)
        optimiser.zero_grad()
        loss.backward()
        optimiser.step()
    curve = temperature(net, t_line).detach()
    worst = (curve - truth).abs().max().item()
    print(f"{name}: {curve[-1].item():.1f} deg C at 60 minutes, worst error {worst:.2f} deg C")
    return curve, worst


def finish(fig, name):
    fig.savefig(FOLDER / name, dpi=150)
    plt.close(fig)


a_curve, _ = train("A", use_physics=False)
b_curve, _ = train("B")
c_curve, _ = train("C", use_data=False)

# Figure 1: the error of each network over time
fig, ax = plt.subplots(figsize=(9, 4.5), layout="constrained")
ax.axvspan(20, 60, color=RED, alpha=0.07)
for curve, colour, name in [
    (a_curve, RED, "A: data only"),
    (b_curve, ORANGE, "B: data and physics"),
    (c_curve, BLUE, "C: physics only"),
]:
    ax.plot(t_line, (curve - truth).abs(), color=colour, linewidth=2.5, label=name)
ax.text(40, 22.5, "No measurements here", ha="center", color=BLACK, size=12)
ax.set(xlabel="Time (minutes)", ylabel="Error (°C)", title="How wrong is each network?")
ax.legend(loc="upper left")
ax.grid(alpha=0.25)
finish(fig, "1_error_over_time.png")

# Figure 2: the physics rule has the wrong K
b_wrong, b_worst = train("B, K = 0.03", k=0.03)
c_wrong, c_worst = train("C, K = 0.03", use_data=False, k=0.03)
fig, axes = plt.subplots(1, 2, figsize=(11, 4.4), sharey=True, layout="constrained")
for ax, curve, worst, name in [
    (axes[0], b_wrong, b_worst, "B: data and physics"),
    (axes[1], c_wrong, c_worst, "C: physics only"),
]:
    ax.fill_between(t_line.flatten(), curve.flatten(), truth.flatten(), color=RED, alpha=0.15, label="Error")
    ax.plot(t_line, truth, ":", color=BLACK, linewidth=2, label="Truth (K = 0.05)")
    ax.plot(t_line, curve, color=ORANGE, linewidth=2.5, label="Network (told K = 0.03)")
    ax.set(xlabel="Time (minutes)", title=f"{name}, worst error {worst:.1f} °C")
    ax.grid(alpha=0.25)
axes[0].plot(t_data, T_data, "o", color=BLACK, label="Measurements")
axes[0].set_ylabel("Temperature (°C)")
for ax in axes:
    ax.legend()
finish(fig, "2_wrong_k.png")

# Figure 3: where the physics is checked, and how much it counts
short, short_worst = train("B, checks to 20 minutes", last_check=20.0)
weak, weak_worst = train("B, weight 1", weight=1.0)
fig, axes = plt.subplots(1, 2, figsize=(11, 4.4), sharey=True, layout="constrained")
for ax, curve, worst, name in [
    (axes[0], short, short_worst, "Physics checked only to 20 minutes"),
    (axes[1], weak, weak_worst, "Physics weight 1 instead of 100"),
]:
    ax.plot(t_line, truth, ":", color=BLACK, linewidth=2, label="Truth")
    ax.plot(t_line, b_curve, color=BLUE, linewidth=2, label="B with the normal settings")
    ax.plot(t_line, curve, color=ORANGE, linewidth=2.5, label="B with this change")
    ax.plot(t_data, T_data, "o", color=BLACK, label="Measurements")
    ax.set(xlabel="Time (minutes)", title=f"{name}\nworst error {worst:.1f} °C")
    ax.grid(alpha=0.25)
    ax.legend()
axes[0].set_ylabel("Temperature (°C)")
finish(fig, "3_physics_settings.png")
print("Figures saved to", FOLDER)
