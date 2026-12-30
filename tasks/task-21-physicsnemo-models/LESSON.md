# Task 21: One PhysicsNeMo model for many motors

**Goal:** train one PhysicsNeMo model that works for every motor, save it to a file, and use it for a maintenance question.

Before this: [Task 17](../task-17-first-pinn/LESSON.md) and [Task 18](../task-18-heat-pinn/LESSON.md). Tasks 19 and 20 come
later: see the [course plan](../../COURSE_PLAN.md#shorter-path).

## Part 1: Theory

### 1. The problem with Task 17

In Task 17, the network learned **one** motor, with `K = 0.05`. For another motor you must train again. A factory with
200 motors would need 200 networks.

The solution is to make `k` an **input**:

| | Task 17 | Task 21 |
|---|---|---|
| Inputs | Time | Time **and `k`** |
| Knows | One motor | Every motor from `k = 0.02` to `0.10` |
| New motor | Train again | Just ask |

![A temperature map with time on one side and k on the other, and the three motors as lines on it](figures/1_many_motors.png)

The network learns the **whole map**. Each motor is one horizontal line on it.

A model like this is called a **surrogate**: a fast replacement for a calculation. This one learns from physics only,
with no data.

### 2. How it learns many motors

Each check point now has a random time **and a random motor**:

```text
physics error = slope + k x (T - T_air)      (k is different at each point)
```

Nothing else changes from Task 17.

### 3. A PhysicsNeMo model

Until now you wrote each layer. PhysicsNeMo has ready-made models:

```python
model = FullyConnected(in_features=2, layer_size=64, out_features=1, num_layers=3)
```

| Setting | Meaning |
|---|---|
| `in_features` | Number of inputs |
| `layer_size` | Size of each hidden layer |
| `out_features` | Number of outputs |
| `num_layers` | Number of hidden layers |

It is still a normal PyTorch network, so the training loop is the same.

### 4. Save and load

![The mdlus file keeps the model type, its settings and its weights](figures/2_mdlus_file.png)

A `.mdlus` file keeps the **settings** and the **weights** together. So another program can load the model without knowing
how you built it:

```python
model.save("motor_family.mdlus")
model = Module.from_checkpoint("motor_family.mdlus")
```

This is how a model leaves your notebook and goes into a real system, such as a CMMS.

The file does **not** keep your scaling (`t / 60`, `k / 0.10`) or the range you trained on. Write those down.

## Part 2: Project

Open [`project/motor_family.ipynb`](project/motor_family.ipynb), and select the **physicsnemo** kernel.

| TODO | What to write |
|---|---|
| 1 | The `FullyConnected` model |
| 2 | The physics error, with `k_check` |
| 3 | Save the model |
| 4 | Load it again |

The training takes about 20 to 30 seconds. A `TqdmWarning` in the first cell is harmless.

<details>
<summary>Expected output (open this after you try)</summary>

```text
FullyConnected with 8577 weights
File saved: True
The loaded model is a new object: True
It gives the same answers: True
Mean error 0.07 deg C, worst error 0.63 deg C
motor-01 (strong fan): safe after 12 minutes
motor-02 (normal): safe after 24 minutes
motor-03 (blocked fan): safe after 58 minutes
```

The last digits may differ a little on another computer.

</details>

<details>
<summary>Answers (try first)</summary>

TODO 1:

```python
model = FullyConnected(in_features=2, layer_size=LAYER_SIZE, out_features=1, num_layers=3)
```

TODO 2:

```python
    error = slope + k_check * (T - T_AIR)
```

TODO 3:

```python
model.save(str(CHECKPOINT))
```

TODO 4:

```python
reloaded = Module.from_checkpoint(str(CHECKPOINT))
```

</details>

## Part 3: Experiments

Guess first, change one setting in the first code cell, click **Restart** and **Run All**, then put it back.

| # | Change | Question |
|---|---|---|
| 1 | `K_TRAIN_MAX` to `0.05` | The model never sees a motor with a strong fan. Is its answer for motor-01 still right? |
| 2 | `LAYER_SIZE` to `4` | The network now has 57 weights instead of 8577. How much worse is it? |

## Part 4: Notes and push

Write `notes.md` with:

1. Why `k` is an input now
2. What is inside a `.mdlus` file, and what is not
3. What each experiment showed

## Done when

- [ ] The worst error is below about 1 °C
- [ ] The loaded model gives the same answers
- [ ] `notes.md` has your experiment results
- [ ] Everything is pushed (the `.mdlus` file stays on your computer, because Git ignores it)

## Review questions

1. A new motor has `k = 0.15`. Can you use this model?
2. How would you find `k` for a real motor before you ask the model?
3. Which other input would be useful for a real motor?

## If something goes wrong

| Problem | Fix |
|---|---|
| `Linear with 3 weights` | TODO 1 is not finished |
| All motors are `not safe within 60 minutes` | TODO 2 is not finished |
| `The loaded model is a new object: False` | TODO 4 is not finished |
| `No such file` when loading | Do TODO 3 before TODO 4 |
