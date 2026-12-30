# PhysicsInformer cheat sheet

Let PhysicsNeMo calculate the physics error. Used in the
[Task 22 lesson](../../tasks/task-22-physics-informer/LESSON.md), tested with PhysicsNeMo 2.3.0.

## 1. How do I write an equation?

```python
from physicsnemo.sym.eq.pde import PDE
from sympy import Function, Symbol


class HeatEquation(PDE):
    def __init__(self, alpha):
        self.dim = 1  # number of space directions
        x, t = Symbol("x"), Symbol("t")
        T = Function("T")(x, t)
        self.equations = {"heat": T.diff(t) - alpha * T.diff(x, 2)}  # should be 0
```

For more equations, add more lines to `self.equations`.

## 2. How do I get the physics error?

```python
from physicsnemo.sym.eq.phy_informer import PhysicsInformer

informer = PhysicsInformer(required_outputs=["heat"], equations=HeatEquation(0.12), grad_method="autodiff")
print(informer.required_inputs)  # what it needs from you

error = informer.forward({"T": T, "T__t": T_t, "coordinates": x})["heat"]
physics_loss = torch.mean(error**2)
```

`T` must be calculated from the same `x`, and `x` needs `requires_grad_()`.

## 3. What do the names mean?

| Name | Meaning | Who calculates it |
|---|---|---|
| `T__x` | Slope in space | PhysicsInformer |
| `T__x__x` | Bend in space | PhysicsInformer |
| `T__t` | Slope in time | **You**, with `torch.autograd.grad` |

It calculates slopes only in x, y and z, and at most two in a row.

## 4. What does it not do?

It does not make the start or edge losses, choose the weights, train the network, or know whether your equation is right.
