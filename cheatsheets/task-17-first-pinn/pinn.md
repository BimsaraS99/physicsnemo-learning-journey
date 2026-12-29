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
