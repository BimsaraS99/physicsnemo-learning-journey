# PINN cheat sheet

How to train a network with a physics equation. Used in the
[Task 17 lesson](../../tasks/task-17-first-pinn/LESSON.md). For the general idea, see
[physics-informed training](../task-00-introduction/physics-informed-training.md).

## 1. What is a PINN?

A **physics-informed neural network**: a normal network, trained with a loss that also checks a physics equation.

```text
loss = data loss + weight x physics loss
```

![The data loss measures distance from the dots, and the physics loss compares slopes](../../tasks/task-17-first-pinn/figures/2_two_losses.png)

## 2. How do I write the physics loss?

Move everything in the equation to one side, then make it close to 0 at many check points:

```python
t_check = torch.linspace(0, 60, 61).reshape(-1, 1).requires_grad_()
T = model(t_check)
slope = torch.autograd.grad(T.sum(), t_check, create_graph=True)[0]
error = slope + K * (T - T_AIR)  # should be 0
physics_loss = torch.mean(error**2)
```

`create_graph=True` lets the network learn from the slope.

## 3. What are check points?

Times or places where the equation is checked. They are also called **collocation points**. They need no measurements,
so you can put them where there is no sensor. Cover the whole range you want to predict.

## 4. Can a PINN learn without measurements?

Yes, if it gets the complete physics: the equation, its numbers such as `K`, and the start and edge conditions.

## 5. If physics alone works, why do we need data?

Because for a real machine we do not know the physics exactly:

| What the physics needs | Do we know it for a real motor? |
|---|---|
| The rule | Only roughly. Fans, sunlight and changing load also matter |
| `K` | Usually not. It is different for each motor, and dust or a broken fan changes it |
| The air temperature | Roughly. It changes during the day |
| The start temperature | Only if we measure it, and that is already data |

In Task 17, a wrong `K` gave a worst error of 12.0 °C with physics only, and 5.3 °C with data and physics.
See [the figure](../../tasks/task-17-first-pinn/results/explained/README.md#2-if-physics-alone-is-best-why-do-we-need-data).

**Data** shows what this machine is really doing. **Physics** fills the gaps and the future.

## 6. Does a complex simulation need many equations in the loss?

**Usually not.** A simulation looks like millions of equations because the **same few equations** are solved again in every small
cell. In the loss you write each equation once, and check it at many points.

| Problem | Main equations | Physics terms in the loss |
|---|---|---|
| Motor cooling (Task 17) | Cooling rule | 1 |
| Heat in a rod or a solid housing | Heat equation | 1 |
| Air flow in 2D | Mass, and momentum in x and y | 3 |
| Air flow in 3D with heat | Mass, momentum in x, y and z, and energy | 5 |

You also add terms for the start and the edges, such as "the air speed is 0 at the wall". Turbulence models can add a
few more equations.

## 7. Must the equations be in the loss at all?

No. There are three ways to teach physics to a network:

| Way | How it learns the physics | When it fits |
|---|---|---|
| **PINN** | The equations are in the loss | Simple physics, little data |
| **Surrogate** | From many finished simulations, with no equations in the loss | Complex physics, when you can run a simulator |
| **Mix of both** | Simulations, plus one or two key equations | Few simulations, or a rule that must be obeyed |

A surrogate still learns physics, because the simulator already solved the equations and the results **contain** them.

For large simulations, a surrogate is the usual choice. Many loss terms are hard to train together: each one needs a
weight, and the network may obey one and ignore another.

**Example:** a motor housing with cooling fins.

1. Run about 100 simulations with different fins, loads and air speeds.
2. Train a model on the results.
3. Predict the temperature of a new design, much faster than a full simulation.
4. If there are few simulations, add the heat equation to the loss.

**Limit:** a surrogate is only reliable for cases similar to its training examples.
