# Tasks 06 to 08 results explained

A motor cools from 90 °C in 25 °C air, with a cooling rate `k` of 0.05 per minute. The output of
[`cooling_maths.py`](../../project/cooling_maths.py) was:

```text
Step 20.0 min: worst error 23.91 deg C
Step 10.0 min: worst error 7.66 deg C
Step  5.0 min: worst error 3.35 deg C
Step  1.0 min: worst error 0.61 deg C
Exact curve: physics loss 0.000000
Straight line: physics loss 1.255055
```

The figures are made by [`explain_results.py`](../../project/explain_results.py).

## 1. Why do smaller steps give a smaller error?

![Simulated and exact cooling for four step sizes](1_step_size.png)

The simulation keeps the same cooling speed during each step. The real motor slows down all the time, so
the simulation cools too much. The red line shows the worst error.

With 20-minute steps, the first step uses the starting speed of 3.25 °C per minute for all 20 minutes:

```text
90 - 3.25 x 20 = 25 °C      (the exact answer is 48.9 °C)
```

With 1-minute steps, the speed is corrected 60 times, so the curve stays close to the exact one.

## 2. What is the physics error?

![Cooling speed of each curve compared with the rule](2_physics_error.png)

- **Orange:** how fast the curve is cooling.
- **Blue:** how fast the rule says it should cool at that temperature.
- **Red area:** the difference, which is the physics error.

The exact curve matches the rule everywhere. The straight line always cools at 1.03 °C per minute, so it is
too slow at first and too fast at the end. It obeys the rule only for a moment, at about 43 minutes.

## 3. Where does the number 1.255 come from?

![Physics error, then its square and average](3_physics_loss.png)

1. Take the physics error at every moment (left).
2. Square it, so that negative errors count too (right).
3. Take the average. This is the **physics loss**: 1.255.

The exact curve has an error of 0 everywhere, so its loss is 0.

## Why this matters

No measured temperatures were needed to find that the straight line is wrong, only the curve and the
equation. A physics-informed neural network is trained by making this loss as small as possible.
