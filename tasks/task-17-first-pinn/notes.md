# Task 17 notes: first physics-informed neural network

## A PINN in one sentence

A normal network learns only from measurements. A PINN is the same network, but its loss also gets bigger when the
curve breaks a physics equation.

## Why the physics loss works where there is no sensor

It needs only the equation, not a measurement. So I can check the rule at any time I choose, also after the sensor
stopped.

## Result

The sensor stopped after 20 minutes. The true temperature at 60 minutes is 28.2 °C.

| Network | Learns from | At 60 minutes | Worst error |
|---|---|---|---|
| A | 5 measurements | 4.1 °C, colder than the air | 24.11 °C |
| B | 5 measurements and the physics | 28.1 °C | 0.92 °C |
| C | The physics and the start temperature | 28.2 °C | 0.07 °C |

The results are explained with figures in [results/explained](results/explained/README.md).

## If physics alone is best, why do we need data?

Network C won only because it was given the exact rule, the exact `K` and the exact start temperature. For a real motor
we do not know these exactly. Experiment 2 shows what happens then.

## Experiments

| # | Change | B: data and physics | C: physics only | Lesson |
|---|---|---|---|---|
| 1 | `LAST_CHECK = 20` | Worst error 17.20 °C | 14.43 °C | The physics helps only where it is checked |
| 2 | `K = 0.03` (wrong) | Worst error 5.33 °C | 12.00 °C | Data pulls the network back towards the real motor |
| 3 | `PHYSICS_WEIGHT = 1` | Worst error 5.84 °C | 3.35 °C | If the physics counts too little, the network does not follow it well |

## Complex simulations

A bigger simulation does not always need more equations in the loss. See
[the cheat sheet](../../cheatsheets/task-17-first-pinn/pinn.md#6-does-a-complex-simulation-need-many-equations-in-the-loss).
