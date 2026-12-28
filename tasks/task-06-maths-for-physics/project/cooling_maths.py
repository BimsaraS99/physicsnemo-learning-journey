"""Check, solve and test Newton's law of cooling."""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")  # save plots to files, no window needed
import matplotlib.pyplot as plt
import numpy as np

K = 0.05  # cooling rate, per minute
T_AIR = 25.0  # deg C
T_START = 90.0  # deg C
STEPS = [20.0, 10.0, 5.0, 1.0]  # step sizes to compare, minutes

RESULTS = Path(__file__).resolve().parent.parent / "results"
RESULTS.mkdir(exist_ok=True)


def exact(t):
    """The exact solution."""
    return T_AIR + (T_START - T_AIR) * np.exp(-K * t)


def rule(T):
    """The slope that the cooling equation asks for at temperature T."""
    return -K * (T - T_AIR)


def simulate(step):
    """Solve the equation from 0 to 60 minutes with Euler's method."""
    t = np.arange(0, 60 + step / 2, step)
    T = np.zeros(len(t))
    T[0] = T_START
    for i in range(len(t) - 1):
        # TODO 2: next temperature = temperature now + slope now x step
        T[i + 1] = T[i] + rule(T[i]) * step
    return t, T


def physics_error(T, t):
    """How much a curve breaks the cooling equation. 0 means it obeys."""
    slope = np.gradient(T, t, edge_order=2)
    # TODO 3: return the slope of the curve minus the slope the rule asks for
    return slope - rule(T)


# Part A: smaller steps give a smaller error
for step in STEPS:
    t, T = simulate(step)
    print(f"Step {step:4.1f} min: worst error {np.abs(T - exact(t)).max():.2f} deg C")

# Part B: does each curve obey the physics?
time = np.linspace(0, 60, 601)
good_curve = exact(time)
# TODO 4: make a straight line from T_START at 0 minutes to exact(60) at 60 minutes
line_curve = T_START + (exact(60) - T_START) * time / 60

for name, curve in [("Exact curve", good_curve), ("Straight line", line_curve)]:
    loss = np.mean(physics_error(curve, time) ** 2)
    print(f"{name}: physics loss {loss:.6f}")

# Plot the curves, and how much each one breaks the rule
fig, (left, right) = plt.subplots(1, 2, figsize=(11, 4), layout="constrained")
t, T = simulate(STEPS[0])
left.plot(time, good_curve, color="#257de0", label="Exact curve")
left.plot(time, line_curve, color="#f47230", label="Straight line")
left.plot(t, T, "o--", color="#666666", label=f"Euler, {STEPS[0]:.0f} min steps")
left.set_ylabel("Temperature (°C)")
left.set_title("Three cooling curves")
right.plot(time, physics_error(good_curve, time), color="#257de0", label="Exact curve")
right.plot(time, physics_error(line_curve, time), color="#f47230", label="Straight line")
right.set_ylabel("Physics error (°C per minute)")
right.set_title("How much each curve breaks the rule")
for ax in (left, right):
    ax.set_xlabel("Time (minutes)")
    ax.legend()
fig.savefig(RESULTS / "cooling_maths.png", dpi=150)
