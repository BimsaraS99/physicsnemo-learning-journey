# PyTorch cheat sheet

How PyTorch learns from data, and how it finds slopes. Used in the
[Tasks 13 and 14 lesson](../../tasks/task-13-to-14-pytorch/LESSON.md).

## 1. What is a tensor?

A NumPy-style array that can also run on a GPU and remember how it was calculated.

| I want to | Command |
|---|---|
| Make a tensor | `torch.tensor([1.0, 2.0])` |
| Track slopes for it | `requires_grad=True` |
| Turn it into a NumPy array | `x.detach().cpu().numpy()` |
| Make a column of values | `x.reshape(-1, 1)` |

## 2. What is autograd?

PyTorch remembers each calculation, then works backwards to find the slope (gradient) of the result.

```python
x = torch.tensor(3.0, requires_grad=True)
y = x**2
y.backward()
print(x.grad)  # tensor(6.)
```

## 3. What is gradient descent?

Walking downhill to the lowest loss, one small step at a time:

```text
new value = value - learning rate x slope
```

![Gradient descent moves k towards the lowest loss](../../tasks/task-13-to-14-pytorch/figures/1_gradient_descent.png)

## 4. What are the three training lines?

```python
optimiser.zero_grad()  # clear the old slopes
loss.backward()  # find the new slopes
optimiser.step()  # move the weights
```

Without `zero_grad()`, PyTorch adds the new slopes to the old ones.

## 5. Why does a network need an activation function?

Without one, such as `Tanh`, any number of layers still gives only a straight line.

## 6. How do I get dT/dt from a network?

```python
t = t.requires_grad_()
T = model(t)
slope = torch.autograd.grad(T.sum(), t)[0]
```

To use this slope inside a training loss, add `create_graph=True`.
