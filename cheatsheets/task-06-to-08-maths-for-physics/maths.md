# Maths for physics cheat sheet

The maths behind physics-informed models. Used in the
[Tasks 06 to 08 lesson](../../tasks/task-06-to-08-maths-for-physics/LESSON.md).

## 1. What is a derivative?

A slope: how fast something changes. `dT/dt = -1.9` means cooling by 1.9 °C per minute.

```text
slope = change in temperature / change in time
```

In NumPy: `np.gradient(T, t)`.

## 2. How do I read a differential equation?

```text
dT/dt = -k (T - T_air)
```

"The motor cools at a speed that depends on how much hotter it is than the air." The equation gives the
**slope**, not the temperature. You also need a starting value.

## 3. How does a computer solve it?

With small steps, called **Euler's method**:

```text
next T = T + slope x step
```

Smaller steps are more accurate. Steps that are too big can give impossible answers.

## 4. What is the physics error?

Move the whole equation to one side:

```text
physics error = dT/dt + k (T - T_air)
```

It is 0 when a curve obeys the equation. It needs no measured data. A physics-informed model is trained
to make it small. It is also called the **residual**.

**The physics error alone is not enough.** A motor that stays at air temperature also has an error of 0. The
starting value is needed to choose the right curve.

See it in figures: [Tasks 06 to 08 results explained](../../tasks/task-06-to-08-maths-for-physics/results/explained/README.md).

See also [Physics-informed training](../task-00-introduction/physics-informed-training.md).

## 5. What do the other words mean?

| Word | Meaning |
|---|---|
| ODE | An equation with slopes in one variable, such as time |
| PDE | An equation with slopes in several variables, such as time and position |
| Partial derivative `∂T/∂x` | The slope in one direction, with the others held still |
| Initial condition | The known value at the start |
| Boundary condition | What is known at the edges |
