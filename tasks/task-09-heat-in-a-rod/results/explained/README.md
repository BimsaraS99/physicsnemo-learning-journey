# Task 09 results explained

A 10 cm steel rod starts at 90 °C in the middle. Both ends are held at 25 °C. The output of
[`heat_rod.py`](../../project/heat_rod.py) was:

```text
Time step 0.5 s, limit 1.04 s
Middle of the rod: 90.0 -> 40.7 deg C
Worst error at the end: 0.020 deg C
```

The figures are made by [`explain_results.py`](../../project/explain_results.py).

## 1. What happened to the rod?

![The rod at 0, 30, 60 and 120 seconds](1_rod_over_time.png)

Heat flows from the hot middle to the ends, and leaves the rod there. After 120 seconds the middle has
cooled from 90 °C to 40.7 °C.

## 2. Why does the cooling slow down?

![Temperature of the middle, with the drop in each 30 seconds](2_middle_cooling.png)

The middle loses 19.5 °C in the first 30 seconds, but only 6.7 °C in the last 30. As the rod cools, the
curve along it becomes flatter. A flatter curve has a smaller bend, so the temperature changes more slowly.

## 3. How do I read the map?

![The map with four lines, and the same moments as curves](3_reading_the_map.png)

Position goes across, time goes up, and colour is temperature. Each horizontal line is the whole rod at one
moment. The curve with the same shade of blue shows the same temperatures.

## 4. Is the simulation correct?

![Simulation and exact answer, and the error along the rod](4_error.png)

The dots sit on the exact line. The biggest difference is 0.020 °C, in the middle. At the ends it is 0,
because the program sets those temperatures.

## What does "limit 1.04 s" mean?

It is the largest safe time step, `dx² / (2 x ALPHA)`. The step used here is 0.5 s, so the simulation is
stable. With a step above the limit, small errors can grow at every step until the results are nonsense.

## What happened in the experiments?

![The three experiments](5_experiments.png)

1. **Step too big:** neighbouring points jump above and below the exact curve, and the jumps keep growing.
2. **Smaller `ALPHA`:** heat spreads more slowly, so the middle is still 65.5 °C after 120 seconds.
3. **Left end held at 90 °C:** the rod settles into a nearly straight line. Heat still flows from left to right, but
   each point receives as much as it passes on, so its temperature stays the same.
