# Physics-informed training cheat sheet

How a physics equation is used to train a neural network. New to the topic? Read the
[PhysicsNeMo overview](physicsnemo-overview.md) first.

## 1. Where does the equation go: the loss or the architecture?

**Usually only in the loss function.** The network itself can stay a normal neural network.

| Part | Job | Changed by the equation? |
|---|---|---|
| Architecture | The layers that turn inputs into an answer | Usually no |
| Loss function | Says how wrong the answer is | **Yes, the equation is added here** |
| Weights | The numbers adjusted during training | Yes, because the loss guides them |

```text
Normal network:    loss = data error
Physics-informed:  loss = data error + physics error + edge and start error
```

The data error is optional. The edge and start error checks known values, such as "the motor starts at 90 °C".

## 2. How is the physics error calculated?

Example: a cooling motor, with 25 °C air and a cooling rate `k = 0.05` per minute.

```text
Rule:           dT/dt = -k (T - T_air)
Physics error:  dT/dt + k (T - T_air)      (should be 0)
```

Suppose the model says the motor is at 65 °C and cooling by 1 °C per minute:

```text
-1 + 0.05 x (65 - 25) = -1 + 2 = 1
```

The error is not 0, so the answer breaks the rule and the weights are adjusted. The correct cooling
speed at 65 °C is 2 °C per minute.

**Where does `dT/dt` come from?** PyTorch calculates it from the network. This is called **automatic
differentiation**, or autograd. No sensor is needed.

An outline in PyTorch:

```python
T = model(t)                                                       # t needs requires_grad=True
dT_dt = torch.autograd.grad(T.sum(), t, create_graph=True)[0]      # slope of the model's answer

physics_error = dT_dt + k * (T - T_air)                            # should be 0
loss = (physics_error**2).mean() + ((T[0] - T_start)**2).mean()    # t[0] is time 0
```

## 3. Can the architecture change too?

Yes, but it is optional. There are two common reasons.

**To make a rule impossible to break.** For example:

```text
T(t) = 90 + t x network(t)
```

At `t = 0` this always gives 90 °C, whatever the network says. This is a **hard constraint**. A rule
in the loss is a **soft constraint**: the model is pushed to obey it, but small errors can remain.

**To suit the type of data.** This depends on the shape of the data, not on the equation:

| Data | Architecture |
|---|---|
| A few numbers | Fully connected network |
| A map on a regular grid | FNO |
| An irregular 3D shape | MeshGraphNet |

An equation can be added to the loss of any of these, although calculating the slopes may need a
different method.

## Remember

- The architecture decides **what the model is able to learn**.
- The loss decides **what the model is pushed to learn**.
- Physics usually goes into the loss.
