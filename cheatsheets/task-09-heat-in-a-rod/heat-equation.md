# Heat equation cheat sheet

How heat moves through a solid, and how to simulate it. Used in the
[Task 09 lesson](../../tasks/task-09-heat-in-a-rod/LESSON.md).

## 1. What does the heat equation say?

```text
∂T/∂t = α ∂²T/∂x²
```

**Each point moves towards the average temperature of its neighbours.** The bigger the difference, the faster it
changes. `α` is how fast heat spreads in the material.

![A middle point heats up, cools down or stays the same, depending on its neighbours](../../tasks/task-09-heat-in-a-rod/figures/2_neighbours.png)

## 2. How is it different from the motor cooling equation?

| | Motor cooling (Tasks 06 to 08) | Heat equation (Task 09) |
|---|---|---|
| Temperature | One value for the whole motor | A value at every position |
| Depends on | Time | Time and position |
| Type | ODE | PDE |
| Needs | Starting value | Starting values and what happens at the edges |

## 3. How do I simulate it?

```text
bend   = (left - 2 x middle + right) / dx²
next T = T + α x bend x dt
```

This is the **finite difference method**.

## 4. Why did my simulation explode?

The time step is too big. For this method in 1D:

```text
dt must not be more than dx² / (2 α)
```

If you halve the distance between points, the time step must be four times smaller. This is one reason why
detailed simulations are slow.

## 5. Initial and boundary conditions

- **Initial condition:** the temperature everywhere at the start.
- **Boundary condition:** what happens at the edges, such as an end held at 25 °C.
