# Task 18 notes: a PINN for heat in a rod

## The task in one sentence

A rod is hot in the middle and cold at both ends, and the network finds the temperature at any place and time from
three rules, without a dataset.

## The three losses

| Loss | What it checks | Name in engineering |
|---|---|---|
| Physics | Heat spreads at the right speed inside the rod | Heat equation |
| Start | At 0 seconds the rod matches the known hot curve | Initial condition |
| Edge | Both ends stay at 25 °C all the time | Boundary condition |

```text
loss = 1000 x physics + start + edge
```

All three are added in every training step.

## How the network calculates the bend

The bend is the slope of the slope, so `slope_of` is used twice:

```python
T_t = slope_of(T, t_check)
T_xx = slope_of(slope_of(T, x_check), x_check)
error = T_t - ALPHA * T_xx
```

## Result

| | Solver from Task 09 | Network |
|---|---|---|
| Middle of the rod after 120 s | 40.7 °C | 40.7 °C |

The biggest difference anywhere is 0.22 °C. The network never saw the solver's answers.

The results are explained with figures in [results/explained](results/explained/README.md).

## Experiments

The numbers come from [`explain_results.py`](project/explain_results.py), which repeats the notebook's training with one
setting changed.

| # | Change | Middle after 120 s | Biggest difference | Lesson |
|---|---|---|---|---|
| 1 | `START_WEIGHT = 0.0` | 25.0 °C | 64.96 °C | The loss is almost 0, but the answer is wrong |
| 2 | `EDGE_WEIGHT = 0.0` | 41.2 °C | 5.92 °C | The ends drift to 28.5 °C and 19.1 °C |
| 3 | `ALPHA = 0.04` | 65.2 °C | 24.57 °C | The network trusts the value I give it, so the rod cools too slowly |

## Questions I asked

The answers are in the [heat PINN cheat sheet](../../cheatsheets/task-18-heat-pinn/heat-pinn.md).
