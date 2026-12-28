# Tasks 06 to 08 notes: the maths behind physics-informed models

## The cooling equation in one sentence

`dT/dt = -k (T - T_air)` says that the hotter the motor is than the air, the faster it cools.

## Solving it step by step

```text
cooling speed    = k x (temperature now - air)
next temperature = temperature now - cooling speed x step
```

With `k = 0.05` and one 20-minute step from 90 °C: speed = 0.05 x 65 = 3.25, so 90 - 3.25 x 20 = 25 °C. The exact
answer is 48.9 °C. The step was too long, because the real motor slows down as it cools.

## The physics error

It is the difference between how fast a curve changes and how fast the equation says it should change. It needs
only the curve and the equation, so no measured data is needed.

The results are explained with figures in [results/explained](results/explained/README.md).

## Experiments

| # | Change | Result | Lesson |
|---|---|---|---|
| 1 | Steps of 2, 1 and 0.5 minutes | Worst error 1.25, 0.61 and 0.30 °C | Half the step gives about half the error |
| 2 | 30-minute steps with `K = 0.10` | 90 °C, then -105 °C, then 285 °C | A step that is too big gives impossible answers |
| 3 | Exact curve plus 5 °C | Physics loss rises from 0 to 0.0625 | The physics error notices, because a hotter motor should cool faster |
