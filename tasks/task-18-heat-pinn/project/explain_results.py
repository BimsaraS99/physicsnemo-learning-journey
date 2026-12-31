"""Make the figures that explain the results of heat_pinn.ipynb."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # save plots to files, no window needed
import matplotlib.pyplot as plt
import torch

LENGTH, DURATION = 10.0, 120.0
T_EDGE, T_MIDDLE = 25.0, 90.0
TRUE_ALPHA = 0.12
BLUE, ORANGE, RED, BLACK = "#257de0", "#f47230", "#dc3c3d", "#191919"

FOLDER = Path(__file__).resolve().parent.parent / "results" / "explained"
FOLDER.mkdir(parents=True, exist_ok=True)


def start_temperature(x):
    return T_EDGE + (T_MIDDLE - T_EDGE) * torch.sin(torch.pi * x / LENGTH)


# The solver from Task 09
x_grid = torch.linspace(0, LENGTH, 21)
t_grid = torch.linspace(0, DURATION, 241)
dx, dt = x_grid[1] - x_grid[0], t_grid[1] - t_grid[0]
solver = torch.zeros(241, 21)
solver[0] = start_temperature(x_grid)
for n in range(240):
    T = solver[n]
    bend = (T[:-2] - 2 * T[1:-1] + T[2:]) / dx**2
    solver[n + 1, 1:-1] = T[1:-1] + TRUE_ALPHA * bend * dt
    solver[n + 1, 0] = solver[n + 1, -1] = T_EDGE

x_start = torch.linspace(0, LENGTH, 51).reshape(-1, 1)
t_edge = torch.linspace(0, DURATION, 51).reshape(-1, 1)


def slope_of(y, v):
    return torch.autograd.grad(y.sum(), v, create_graph=True)[0]


def train(name, alpha=TRUE_ALPHA, start_weight=1.0, edge_weight=1.0):
    """Train one network as in the notebook, and return its answer on the solver's grid."""
    torch.manual_seed(0)
    net = torch.nn.Sequential(
        torch.nn.Linear(2, 32), torch.nn.Tanh(), torch.nn.Linear(32, 32), torch.nn.Tanh(), torch.nn.Linear(32, 1)
    )
    x_check = (LENGTH * torch.rand(1000, 1)).requires_grad_()
    t_check = (DURATION * torch.rand(1000, 1)).requires_grad_()

    def temperature(x, t):
        return T_EDGE + (T_MIDDLE - T_EDGE) * net(torch.cat([x / LENGTH, t / DURATION], dim=1))

    optimiser = torch.optim.Adam(net.parameters(), lr=0.005)
    for _ in range(3001):
        T = temperature(x_check, t_check)
        error = slope_of(T, t_check) - alpha * slope_of(slope_of(T, x_check), x_check)
        start = temperature(x_start, torch.zeros_like(x_start)) - start_temperature(x_start)
        left = temperature(torch.zeros_like(t_edge), t_edge) - T_EDGE
        right = temperature(torch.full_like(t_edge, LENGTH), t_edge) - T_EDGE
        loss = 1000 * torch.mean(error**2) + start_weight * torch.mean(start**2)
        loss = loss + edge_weight * (torch.mean(left**2) + torch.mean(right**2))
        optimiser.zero_grad()
        loss.backward()
        optimiser.step()
    t_all, x_all = torch.meshgrid(t_grid, x_grid, indexing="ij")
    answer = temperature(x_all.reshape(-1, 1), t_all.reshape(-1, 1)).detach().reshape(241, 21)
    worst = (answer - solver).abs().max().item()
    ends = f"{answer[-1, 0].item():.1f} and {answer[-1, -1].item():.1f}"
    print(f"{name}: loss {loss.item():.3f}, middle {answer[-1, 10].item():.1f}, ends {ends}, worst {worst:.2f}")
    return answer, worst


def finish(fig, name):
    fig.savefig(FOLDER / name, dpi=150)
    plt.close(fig)


normal, normal_worst = train("Normal")
no_start, no_start_worst = train("No start loss", start_weight=0.0)
no_edge, no_edge_worst = train("No edge loss", edge_weight=0.0)
slow, slow_worst = train("ALPHA 0.04", alpha=0.04)

# Figure 1: the network against the solver
fig, (a, b) = plt.subplots(1, 2, figsize=(11, 4.4), layout="constrained")
for n, colour in zip([0, 60, 120, 240], ["#84b9f3", "#338ced", "#1b64be", "#0e3d7e"]):
    a.plot(x_grid, normal[n], color=colour, linewidth=2.5, label=f"Network, {t_grid[n]:.0f} s")
    a.plot(x_grid, solver[n], "o", color=BLACK, markersize=3.5, label="Solver" if n == 240 else None)
a.set(xlabel="Position (cm)", ylabel="Temperature (°C)", title="The network matches the solver", ylim=(0, 95))
a.legend(loc="lower center", ncols=3, fontsize=9)
a.grid(alpha=0.25)
image = b.imshow(
    (normal - solver).abs(), origin="lower", aspect="auto", extent=[0, LENGTH, 0, DURATION], cmap="Oranges", vmin=0
)
fig.colorbar(image, ax=b, label="Difference (°C)")
b.set(xlabel="Position (cm)", ylabel="Time (s)", title=f"Difference, at most {normal_worst:.2f} °C")
finish(fig, "1_network_and_solver.png")

# Figure 2: the loss of four possible answers
x = x_start.flatten()
hot = T_MIDDLE - T_EDGE
bend = -hot * (torch.pi / LENGTH) ** 2 * torch.sin(torch.pi * x / LENGTH)
start_90 = torch.mean((T_MIDDLE - start_temperature(x)) ** 2).item()
start_25 = torch.mean((T_EDGE - start_temperature(x)) ** 2).item()
frozen = 1000 * torch.mean((0 - TRUE_ALPHA * bend) ** 2).item()
guesses = ["90 °C everywhere", "25 °C everywhere", "Hot curve that\nnever cools", "The correct answer"]
parts = {
    "1000 x physics": (ORANGE, [0, 0, frozen, 0]),
    "Start": (BLUE, [start_90, start_25, 0, 0]),
    "Edge": (BLACK, [2 * hot**2, 0, 0, 0]),
}
print("Guesses:", {name: [round(v) for v in values] for name, (_, values) in parts.items()})
fig, ax = plt.subplots(figsize=(9.5, 4), layout="constrained")
total = [0.0] * 4
for name, (colour, values) in parts.items():
    ax.barh(guesses, values, left=total, color=colour, label=name)
    total = [t + v for t, v in zip(total, values)]
for row, value in enumerate(total):
    ax.text(value + 100, row, f"{value:,.0f}", va="center", color=BLACK, size=12)
ax.invert_yaxis()
ax.set(xlabel="Loss", title="Only the correct answer passes all three checks", xlim=(0, max(total) * 1.1))
ax.legend(loc="lower right")
finish(fig, "2_loss_of_four_answers.png")

# Figure 3: the three experiments, at 120 seconds
fig, axes = plt.subplots(1, 3, figsize=(13, 4.4), sharey=True, layout="constrained")
for ax, answer, worst, name in [
    (axes[0], no_start, no_start_worst, "No start loss"),
    (axes[1], no_edge, no_edge_worst, "No edge loss"),
    (axes[2], slow, slow_worst, "ALPHA 0.04 instead of 0.12"),
]:
    ax.plot(x_grid, solver[-1], "o", color=BLACK, markersize=4.5, label="Solver")
    ax.plot(x_grid, answer[-1], color=RED, linewidth=2.5, label="Network")
    ax.set(xlabel="Position (cm)", title=f"{name}\nbiggest difference {worst:.1f} °C")
    ax.grid(alpha=0.25)
    ax.legend(loc="upper right")
axes[0].set(ylabel="Temperature after 120 s (°C)", ylim=(15, 75))
finish(fig, "3_experiments.png")
print("Figures saved to", FOLDER)
