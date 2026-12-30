"""Draw the figures used in the Task 22 lesson."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # save plots to files, no window needed
import matplotlib.pyplot as plt
import torch

FOLDER = Path(__file__).resolve().parent
BLUE, ORANGE, BLACK = "#257de0", "#f47230", "#191919"

# Figure 1: who does each step
fig, ax = plt.subplots(figsize=(11.5, 4.4), layout="constrained")
steps = ["Choose the\nequation", "Slope in time\nT__t", "Slope and bend\nin space", "Put them in\nthe equation", "Physics\nerror"]
rows = [(2.4, "Task 18:\nby hand", [1, 1, 1, 1, 1]), (0.6, "Task 22:\nPhysicsNeMo", [1, 1, 0, 0, 0])]
for y, name, yours in rows:
    ax.text(-0.2, y + 0.55, name, ha="right", va="center", size=12, weight="bold", color=BLACK)
    for i, (text, mine) in enumerate(zip(steps, yours)):
        colour = ORANGE if mine else BLUE
        x = i * 2.1
        ax.add_patch(plt.Rectangle((x, y), 1.7, 1.1, facecolor=colour, alpha=0.18, edgecolor="none"))
        ax.add_patch(plt.Rectangle((x, y), 1.7, 1.1, fill=False, edgecolor=colour, linewidth=2))
        ax.text(x + 0.85, y + 0.55, text, ha="center", va="center", size=10.5, color=BLACK)
        if i < 4:
            ax.annotate("", (x + 2.08, y + 0.55), (x + 1.72, y + 0.55), arrowprops={"arrowstyle": "->", "color": BLACK, "lw": 1.5})
for x, colour, text in [(2.1, ORANGE, "You write it"), (5.8, BLUE, "PhysicsInformer does it")]:
    ax.add_patch(plt.Rectangle((x, -0.25), 0.35, 0.35, facecolor=colour, alpha=0.5))
    ax.text(x + 0.5, -0.07, text, va="center", size=11, color=BLACK)
ax.set(xlim=(-1.7, 10.2), ylim=(-0.4, 3.7))
ax.axis("off")
fig.savefig(FOLDER / "1_who_does_what.png", dpi=150)
plt.close(fig)

# Figure 2: small networks with silu and relu, and their bend
x = torch.linspace(0, 10, 1001).reshape(-1, 1).requires_grad_()
target = 25 + 65 * torch.sin(torch.pi * x.detach() / 10)
fig, axes = plt.subplots(1, 2, figsize=(11, 4.2), layout="constrained")
for name, layer, colour in [("silu", torch.nn.SiLU, BLUE), ("relu", torch.nn.ReLU, ORANGE)]:
    torch.manual_seed(1)
    net = torch.nn.Sequential(torch.nn.Linear(1, 8), layer(), torch.nn.Linear(8, 1))
    optimiser = torch.optim.Adam(net.parameters(), lr=0.02)
    for _ in range(4000):
        loss = torch.mean((net(x.detach() / 5 - 1) - (target - 25) / 65) ** 2)
        optimiser.zero_grad()
        loss.backward()
        optimiser.step()
    T = 25 + 65 * net(x / 5 - 1)
    slope = torch.autograd.grad(T.sum(), x, create_graph=True)[0]
    bend = torch.autograd.grad(slope.sum(), x, allow_unused=True)[0] if slope.requires_grad else None
    bend = torch.zeros_like(x) if bend is None else bend
    axes[0].plot(x.detach(), T.detach(), color=colour, linewidth=2.5, label=name)
    axes[1].plot(x.detach(), bend.detach(), color=colour, linewidth=2.5, label=name)
axes[0].set(xlabel="Position (cm)", ylabel="Temperature (°C)", title="relu is made of straight parts")
axes[1].set(xlabel="Position (cm)", ylabel="Bend (°C per cm²)", title="The bend of relu is always 0")
for ax in axes:
    ax.grid(alpha=0.25)
    ax.legend()
fig.savefig(FOLDER / "2_relu_has_no_bend.png", dpi=150)
