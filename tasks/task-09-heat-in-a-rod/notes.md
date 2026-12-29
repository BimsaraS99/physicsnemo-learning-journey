# Task 09 notes: heat in a metal rod

## The heat equation in one sentence

Each point moves towards the average temperature of its two neighbours, and a bigger difference means a faster
change.

## How the simulation works

1. Set the temperature of all 21 points at 0 s: 90 °C in the middle, 25 °C at the ends.
2. For each inside point, calculate the bend from its neighbours, then its temperature 0.5 s later.
3. Set both ends to 25 °C, save the row, and repeat 240 times to reach 120 s.

The table of saved rows is the heatmap. Each row is the whole rod at one moment, and each column is one point
over time.

No heat is added during the 120 seconds. The rod is already hot at 0 s, and the heat leaves through the ends.

## Initial and boundary conditions

- **Initial condition:** the temperature of every point at the start.
- **Boundary condition:** what happens at the ends during the whole simulation. Here they stay at 25 °C.

## Result

The middle cooled from 90.0 to 40.7 °C. The worst error against the exact formula was 0.020 °C.

The exact formula, `25 + 65 x shape x fading`, only works for this easy case. It sets the starting temperatures
and checks the answer. The simulation also works when there is no such formula.

The results are explained with figures in [results/explained](results/explained/README.md).

## Experiments

| # | Change | Result | Lesson |
|---|---|---|---|
| 1 | `DT = 1.5`, above the limit of 1.04 s | The middle reaches about 7 million °C | A step above the limit makes the simulation explode |
| 2 | `ALPHA = 0.04` | The middle is 65.5 °C after 120 s, not 40.7 °C | A metal that spreads heat slowly stays hot for longer |
| 3 | `LEFT = 90` for 600 s | A nearly straight line from 90 to 25 °C | When each point is the average of its neighbours, nothing changes any more |

![The three experiments](results/explained/5_experiments.png)
