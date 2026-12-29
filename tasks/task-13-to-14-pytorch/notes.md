# Tasks 13 and 14 notes: learning from data with PyTorch

## Gradient descent in one sentence

Measure how wrong the guess is, find which way is downhill, move a little that way, and repeat.

## What k is

`k` is the cooling rate: how fast the motor loses heat. With `k = 0.05`, the motor loses about 5% of the
difference between its temperature and the air each minute.

- It stays the same during one cooling test. The motor cools more slowly later because it is closer to the air
  temperature, not because `k` changed.
- It is different for each motor, and it falls when cooling gets worse, for example with a broken fan or dusty
  fins. That makes it useful as a health number.

## The two slopes

| Slope | Question it answers | Used for |
|---|---|---|
| Loss with respect to the weights | How do I improve the model? | Training |
| Temperature with respect to time | How fast is the motor cooling? | Checking the physics |

## Result

| Part | Result |
|---|---|
| A. Equation with unknown `k` | Learned `k = 0.0519`, true value 0.05 |
| B. Neural network | Loss 1.21 on the measurements, worst error 2.33 °C |
| C. Physics check | Physics loss 0.0404 |

`k` is not exactly 0.05 because the measurements have sensor errors.

The model can only predict at the place of the sensor, because its only input is time.

The results are explained with figures in [results/explained](results/explained/README.md).

## Experiments

| # | Change | Result | Lesson |
|---|---|---|---|
| 1 | `K_STEP = 1e-5` | Learned `k = 0.1346`, which is wrong | Steps that are too big jump over the answer |
| 2 | `STEPS = 30000` | Loss falls from 1.21 to 0.06, but the worst error rises from 2.33 to 6.22 °C and the physics loss from 0.04 to 1.00 | The network learned the sensor errors too. This is **overfitting** |
| 3 | `NOISE = 0.0` | `k = 0.0500`, worst error 0.19 °C | With perfect sensors, learning is easy |

Experiment 2 is the reason for Task 17: a low loss on the measurements does not mean that the physics is right.
