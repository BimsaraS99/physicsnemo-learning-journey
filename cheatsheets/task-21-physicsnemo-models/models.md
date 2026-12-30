# PhysicsNeMo models cheat sheet

Make, save and load a model. Used in the [Task 21 lesson](../../tasks/task-21-physicsnemo-models/LESSON.md).

## 1. How do I make a PhysicsNeMo model?

```python
from physicsnemo.models.mlp.fully_connected import FullyConnected

model = FullyConnected(in_features=2, layer_size=64, out_features=1, num_layers=3)
```

Train it like any PyTorch network. See also
[PyTorch compared with PhysicsNeMo](../task-02-first-model/first-model.md#3-what-is-the-difference-between-a-pytorch-network-and-a-physicsnemo-model).

## 2. How do I save and load it?

```python
from physicsnemo.core import Module

model.save("motor_family.mdlus")
model = Module.from_checkpoint("motor_family.mdlus")
```

| In the file | Not in the file |
|---|---|
| The model type and its settings | How you scaled the inputs and outputs |
| The weights | The range you trained on |

Write down the two things on the right, or the loaded model will be used wrongly.

## 3. How can one model work for many motors?

Make the thing that is different, such as `k`, an **input**. Then train at random times and random values of `k`. The
model learns the whole family, and a new motor needs no new training.

## 4. Can it answer for any motor?

Only inside the range it was trained on. A model trained from `k = 0.02` to `0.10` should not be used for `k = 0.15`.
