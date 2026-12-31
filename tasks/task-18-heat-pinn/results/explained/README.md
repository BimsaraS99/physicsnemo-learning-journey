# Task 18 results explained

A rod starts at 90 °C in the middle, and both ends are held at 25 °C. The output of
[`heat_pinn.ipynb`](../../project/heat_pinn.ipynb) was:

```text
Solver: middle of the rod after 120 s = 40.7 deg C
Network: middle of the rod after 120 s = 40.7 deg C
Biggest difference from the solver: 0.22 deg C
At 3.3 cm and 47.2 s: 57.0 deg C
```

The figures are made by [`explain_results.py`](../../project/explain_results.py).

## 1. Is the network right?

![The network curves pass through the solver dots, and the difference is at most 0.22 degrees](1_network_and_solver.png)

- **Left:** the lines are the network and the dots are the solver. They match at every time.
- **Right:** the difference at every place and time. The darkest spots are at the ends, and even there it is small.

The network was told only the start and the edges. It found the later curves from the heat equation.

## 2. Why are three losses needed?

![Three wrong answers each fail at least one check, and only the correct answer has a loss of 0](2_loss_of_four_answers.png)

This is the loss of four answers that a network could give:

| Answer | What is wrong with it |
|---|---|
| 90 °C everywhere | The start and the ends are wrong, but the physics loss is 0 |
| 25 °C everywhere | The start is wrong, but the physics and the ends are perfect |
| Hot curve that never cools | The start and the ends are perfect, but the physics is wrong |
| The correct answer | Nothing |

Each wrong answer passes some checks. Only the correct answer passes all of them.

## 3. What did the experiments show?

![Without the start loss the rod is flat, without the edge loss the ends drift, and with a low ALPHA the rod stays too hot](3_experiments.png)

The curves show the rod after 120 seconds. The biggest difference is over all places and times.

- **No start loss:** nobody told the network that the rod was ever hot. It answers 25 °C everywhere, and its loss is
  almost 0. **A low loss does not prove that the answer is right.**
- **No edge loss:** nothing holds the ends at 25 °C, so they drift to 28.5 °C and 19.1 °C.
- **`ALPHA` too low:** the network obeys the wrong material value, so the rod cools too slowly.

## Why this matters

For real equipment, the equation is only one part. You also need the right start, the right edges and the right material
values. If one is wrong, the network can still have a low loss, and nothing warns you. Sensor data can show the mistake.
