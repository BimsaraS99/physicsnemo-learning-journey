# Task 02 notes: first PhysicsNeMo model

## What the cooling equation says

The hotter the motor is compared with the room, the faster it cools. A smaller cooling rate `k` means
slower cooling, for example because of a blocked fan.

## What a surrogate model is

A fast AI copy of a slower calculation. This one takes time and `k`, and returns the temperature.

## Results

| Run | Final loss | Mean error | Worst error |
|---|---|---|---|
| Normal: 2,000 samples, 3,001 steps | 0.00006 | 0.39 °C | 2.25 °C |
| 1: only 20 samples | 0.00017 | 1.00 °C | 9.29 °C |
| 2: only 201 steps | 0.00532 | 3.74 °C | 16.91 °C |
| 3: plot up to 180 minutes | Same as normal | Same as normal | Same as normal |

The random seed is fixed, so another run should give very similar numbers.

**Normal run:** the model follows the exact curve closely.

![Normal run: the model follows the exact curve](results/cooling.png)

**Experiment 3:** after about 90 minutes, the model says the motor heats up again. That is impossible,
because nothing is heating it.

![Outside the training range the model is wrong](results/outside_range.png)

What each experiment teaches is in the
[cheat sheet](../../cheatsheets/task-02-first-model/first-model.md#4-what-did-the-experiments-show).
