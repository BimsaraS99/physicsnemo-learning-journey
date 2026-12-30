# Task 17 results explained

A motor cools from 90 °C in 25 °C air, and the sensor stops after 20 minutes. The output of
[`first_pinn.ipynb`](../../project/first_pinn.ipynb) was:

```text
True temperature at 60 minutes: 28.2 deg C
Data only: 4.1 deg C at 60 minutes, worst error 24.11 deg C
Physics loss of the data-only network: 1.06
Data and physics: 28.1 deg C at 60 minutes, worst error 0.92 deg C
Physics only: 28.2 deg C at 60 minutes, worst error 0.07 deg C
```

The figures are made by [`explain_results.py`](../../project/explain_results.py).

## 1. What did the physics change?

![The error of the data-only network grows after 20 minutes, and the other two stay low](1_error_over_time.png)

All three networks are close while there are measurements. After 20 minutes, network A is only guessing, and its error
grows to 24 °C. Networks B and C still have the cooling rule, so they stay close to the truth.

## 2. If physics alone is best, why do we need data?

![With the wrong K, the physics-only network is much further from the truth](2_wrong_k.png)

Network C won because we gave it the perfect rule. Here, both networks are told `K = 0.03`, but the real motor has
0.05. This is normal in real life, because dust or a broken fan changes `K`.

- **B** has measurements, and they pull it back towards the real motor.
- **C** has nothing to correct it. It obeys the wrong rule perfectly, and nothing warns us.

## 3. Why do the check points and the weight matter?

![Checking the physics only to 20 minutes, or using a low weight, makes the prediction worse](3_physics_settings.png)

- **Left:** the rule is checked only while the sensor works. After that the network is free again, and it goes wrong.
- **Right:** with a low weight, breaking the rule costs little, so the network does not follow it well.

## Why this matters

| Part | What it gives |
|---|---|
| Data | What this motor is really doing, but only at some times, and with sensor errors |
| Physics | The gaps and the future, where there are no measurements |

For maintenance you need both. The physics describes a **healthy** motor, and only sensor data can show that your motor
is different.
