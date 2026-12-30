# Task 22: Let PhysicsNeMo check the physics

**Goal:** write the heat equation as an equation, and let PhysicsNeMo calculate the physics error.

Before this: [Task 18](../task-18-heat-pinn/LESSON.md), because we solve the same rod again, and
[Task 21](../task-21-physicsnemo-models/LESSON.md).

## Part 1: Theory

### 1. Why change something that works?

In Task 18 you wrote the slopes yourself. That is fine for one equation. Air flow in 3D with heat has five equations and
many slopes, and one small mistake gives a wrong model with no warning.

![By hand you write every slope, and with PhysicsNeMo you write only the equation](figures/1_who_does_what.png)

### 2. Write the equation with symbols

**SymPy** is a Python library for algebra. A symbol is a name, as on paper, not a number:

```python
x, t = Symbol("x"), Symbol("t")
T = Function("T")(x, t)       # T depends on x and t
```

| On paper | In SymPy | Name in PhysicsNeMo |
|---|---|---|
| Slope in time | `T.diff(t)` | `T__t` |
| Slope in space | `T.diff(x)` | `T__x` |
| Bend | `T.diff(x, 2)` | `T__x__x` |

Put everything on one side, as before, so that the result should be 0:

```python
class HeatEquation(PDE):
    def __init__(self, alpha):
        self.dim = 1  # one space direction
        ...
        self.equations = {"heat": T.diff(t) - alpha * T.diff(x, 2)}
```

`"heat"` is only a name that you choose. A bigger problem has more lines here, one for each equation.

### 3. PhysicsInformer

`PhysicsInformer` reads the equation and calculates the physics error:

```python
informer = PhysicsInformer(required_outputs=["heat"], equations=equation, grad_method="autodiff")
result = informer.forward({"T": T, "T__t": T_t, "coordinates": x_check})
error = result["heat"]
```

| You give | Why |
|---|---|
| `T` | The network's temperature |
| `coordinates` | The positions, so that it can calculate the slopes in space |
| `T__t` | The slope in **time**. It only calculates slopes in x, y and z, so you give this one |

`grad_method="autodiff"` means autograd, the same method that you used. There are other methods for grids and meshes.

### 4. What does not change

| Still your job | |
|---|---|
| The start and edge losses | PhysicsInformer checks only the equation |
| The weights of the losses | You choose them |
| The training loop | Normal PyTorch |

**PhysicsNeMo does not know which physics is right.** If you write a wrong equation, it checks the wrong equation
perfectly.

## Part 2: Project

Open [`project/heat_informer.ipynb`](project/heat_informer.ipynb), and select the **physicsnemo** kernel.

| TODO | What to write |
|---|---|
| 1 | The heat equation, with symbols |
| 2 | The slope in time |
| 3 | The physics error by hand, to compare |
| 4 | The physics loss in the training |

The training takes about 30 seconds. The message `Derivative w.r.t t detected` is normal: it reminds you to give `T__t`.
A `TqdmWarning` is harmless too.

<details>
<summary>Expected output (open this after you try)</summary>

```text
Equation that should be 0: T__t - 0.12*T__x__x
PhysicsInformer needs: ['T', 'T__t', 'coordinates']
Biggest gap between PhysicsNeMo and your own code: 0.000000
Middle of the rod after 120 s: 40.7 deg C, worst error 0.28 deg C
```

The last digits may differ a little on another computer.

</details>

<details>
<summary>Answers (try first)</summary>

TODO 1:

```python
        self.equations = {"heat": T.diff(t) - alpha * T.diff(x, 2)}
```

TODO 2:

```python
    T_t = slope_of(T, t_check)
```

TODO 3:

```python
    return slope_of(T, t_check) - ALPHA * slope_of(slope_of(T, x_check), x_check)
```

TODO 4:

```python
    loss = start_and_edge_loss() + 1000 * torch.mean(physics_error() ** 2)
```

</details>

## Part 3: Experiments

Guess first, make one change, click **Restart** and **Run All**, then put it back.

| # | Change | Question |
|---|---|---|
| 1 | `ACTIVATION` to `"relu"` | The loss is almost 0. Is the answer right? |
| 2 | `ALPHA` to `1.11` | This is about the value for copper. How hot is the middle after 120 seconds? |
| 3 | In TODO 1, add `+ 0.01 * (T - 25)` before the `}` | The rod now also loses heat to the air along its side. What happens to the middle? |

In experiment 3, ignore the gap and the worst error. Your handwritten code and the exact formula do not have the new part.
Look at how much you had to change for new physics.

<details>
<summary>Why does experiment 1 fail? (open this after you try)</summary>

![The silu curve has a bend, and the relu curve is made of straight parts with no bend](figures/2_relu_has_no_bend.png)

A `relu` network is made of straight lines, and **a straight line has no bend**. So `T_xx` is always 0, and the network
thinks that heat never moves. Use a smooth activation, such as `silu` or `tanh`, when the equation has a bend.

</details>

## Part 4: Notes and push

Write `notes.md` with:

1. What PhysicsInformer does, and what is still your job
2. What each experiment showed
3. When you would write the slopes by hand, and when you would use PhysicsInformer

## Done when

- [ ] The gap between PhysicsNeMo and your own code is 0
- [ ] The worst error is below about 0.5 °C
- [ ] `notes.md` has your experiment results
- [ ] Everything is pushed

## Review questions

1. Why must you give `T__t`, but not `T__x__x`?
2. What would you add to the equation for a plate, which has x and y?
3. The loss was almost 0 with `relu`. How can you find such a mistake without an exact formula?

## If something goes wrong

| Problem | Fix |
|---|---|
| The gap is not 0 | Check TODOs 1, 2 and 3. All three must describe the same equation |
| `T__t` is missing from `PhysicsInformer needs` | TODO 1 is not finished |
| The middle is about 70 °C | TODO 4 is not finished |
| `KeyError: 'heat'` | The name in `required_outputs` and in `self.equations` must be the same |
