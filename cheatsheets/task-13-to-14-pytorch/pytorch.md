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

## 7. What is k?

The cooling rate: how fast the motor loses heat. A bigger `k` means faster cooling.

![Cooling curves for three values of k](../../tasks/task-13-to-14-pytorch/results/explained/1_what_k_means.png)

## 8. Is k different for each motor?

Yes, and it also falls when a motor's cooling gets worse. It stays the same during one cooling test. So compare a
motor's `k` with its own normal value, not with other motors.

## 9. What is the equation in the cooling function?

Newton's law of cooling, in its solved form:

```text
T(t) = T_air + (T_start - T_air) x e^(-k t)
```

In words: air temperature + the extra heat that is still left. It assumes that the motor is off, has one temperature
everywhere, and that the air temperature and `k` do not change.

## 10. Can the model predict where there is no sensor?

Not this one. Its only input is time, so it knows only the place of the sensor. To predict other places, the model needs
position as an input, plus information about those places: more sensors, simulation data or a physics equation.

## 11. What is overfitting?

The model learns the errors in the measurements, not only the real pattern. The loss gets lower, but the predictions
get worse.

![After too much training the curve bends to reach every measurement](../../tasks/task-13-to-14-pytorch/results/explained/3_too_much_training.png)
