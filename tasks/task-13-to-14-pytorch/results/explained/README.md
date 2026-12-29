# Tasks 13 and 14 results explained

A motor cools from 90 °C in 25 °C air, and a sensor gives 13 temperatures with small errors. The output of
[`learn_cooling.ipynb`](../../project/learn_cooling.ipynb) was:

```text
Learned k = 0.0519, true k = 0.05
Loss on the measurements = 1.21
Worst error = 2.33 deg C, physics loss = 0.0404
```

The figures are made by [`explain_results.py`](../../project/explain_results.py).

## 1. What does k mean?

![Cooling curves for three values of k](1_what_k_means.png)

`k` is how fast the motor loses heat. After 20 minutes, a motor with poor cooling is still at 68.6 °C, and our motor
is at 48.9 °C. Part A found `k` from the measurements alone.

## 2. Does the network follow the physics?

![The network's curve, and its slope compared with the cooling rule](2_network_and_physics.png)

- **Left:** the network never saw the equation, but its curve is close to the truth.
- **Right:** how fast the network says the motor cools, compared with the cooling rule. The red area is the
  physics error. It is biggest at the start.

## 3. Why is more training worse?

![After 30000 steps the curve bends to reach every measurement](3_too_much_training.png)

After 10 times more training, the network goes through almost every dot. Its loss is much lower, but the curve is
worse, because **the dots contain sensor errors, and the network learned those too**. This is **overfitting**.

The right plot shows it clearly: at 30 minutes the network says that the motor has almost stopped cooling, which makes
no sense.

| | 3000 steps | 30000 steps |
|---|---|---|
| Loss on the measurements | 1.21 | **0.06** |
| Worst error against the truth | **2.33 °C** | 6.22 °C |
| Physics loss | **0.04** | 1.00 |

## Why this matters

With a real motor, you cannot see the truth. But you **can** calculate the physics loss, and here it gave the
warning. In [Task 17](../../../task-17-first-pinn/LESSON.md), it becomes part of the training.
