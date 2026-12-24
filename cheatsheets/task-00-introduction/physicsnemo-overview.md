# PhysicsNeMo overview cheat sheet

Simple answers to the questions I asked when I started learning PhysicsNeMo. No AI or physics
background is needed. The full lesson is [Task 00](../../tasks/task-00-introduction/LESSON.md).

Temperatures and times in the examples are made up to explain the ideas, unless a source is given.

## The whole idea in five lines

1. A sensor shows the temperature at one point, but not inside the machine.
2. A simulation can calculate the inside, but it is often slow.
3. We run many simulations once and use the results to train an AI model.
4. The trained model gives a similar answer very quickly, so it can run on live sensor data.
5. If the estimate looks unhealthy, the maintenance system (CMMS) creates a work order.

## Contents

**Basics**
- [1. What is PhysicsNeMo?](#1-what-is-physicsnemo)
- [2. What is it used for?](#2-what-is-it-used-for)
- [3. How can it help a CMMS?](#3-how-can-it-help-a-cmms)
- [4. If a sensor measures the temperature, why train a model?](#4-if-a-sensor-measures-the-temperature-why-train-a-model)

**How the model learns**
- [5. How can an AI model learn to predict temperature?](#5-how-can-an-ai-model-learn-to-predict-temperature)
- [6. What are the inputs and outputs?](#6-what-are-the-inputs-and-outputs)
- [7. Where does the ground truth come from?](#7-where-does-the-ground-truth-come-from)
- [8. How do I create a simulation?](#8-how-do-i-create-a-simulation)

**Why use AI at all?**
- [9. If we have an equation, why use AI?](#9-if-we-have-an-equation-why-use-ai)
- [10. If we have a simulation, why use AI?](#10-if-we-have-a-simulation-why-use-ai)
- [11. Why not use a simple neural network?](#11-why-not-use-a-simple-neural-network)

**Reference**
- [Which method should I use?](#which-method-should-i-use)
- [Words to know](#words-to-know)

---

## Basics

### 1. What is PhysicsNeMo?

A free, open-source Python library from NVIDIA for building AI models that learn physics, such as
temperature, airflow, stress and vibration. It is built on PyTorch.

**Remember:** it is a toolbox for building models, not a finished application.

### 2. What is it used for?

| Purpose | Example |
|---|---|
| Fast answers | Replace a slow simulation when thousands of cases are needed |
| Hidden values | Estimate the temperature inside a motor |
| Finding causes | Work back from sensor readings to a fault, such as blocked cooling |

**Real example:** a transformer bushing carries a high-voltage cable through the transformer wall. Its
hottest point is inside, where a sensor is hard to keep. Siemens Energy built a physics-informed model
that estimates this temperature in under one second. It reported an error under 4%, and the model was
in field trials in 2024
([source](https://developer.nvidia.com/blog/spotlight-siemens-energy-accelerates-power-grid-asset-simulation-10000x-using-nvidia-physicsnemo/)).

### 3. How can it help a CMMS?

A CMMS is software that manages equipment, maintenance history and work orders.

```text
Sensors --> PhysicsNeMo model --> Health estimate --> Rule --> Work order
```

**Remember:** PhysicsNeMo gives the CMMS better information. It does not replace it.

### 4. If a sensor measures the temperature, why train a model?

The sensor shows one point, at this moment. The model adds what the sensor cannot show:

| The model estimates | Example |
|---|---|
| Hidden places | The casing is 60 °C. How hot is the winding inside? |
| The expected value | At this load the casing should be 60 °C, but it reads 75 °C. Something is wrong |
| Other situations | How hot will it get if the load rises? |

**Remember:** the model uses the sensor reading to find what the sensor cannot see.

---

## How the model learns

### 5. How can an AI model learn to predict temperature?

A model is a formula with adjustable numbers, called **weights**. Training changes the weights until
the answers are right: **guess, measure the error, adjust, repeat**.

A very small example, in a 25 °C room: `temperature = 25 + w x load`. The true value at 50% load is 50 °C.

| Try | `w` | Model says | Error |
|---|---|---|---|
| 1 | 0.2 | 35 °C | 15 °C too low |
| 2 | 0.4 | 45 °C | 5 °C too low |
| 3 | 0.5 | 50 °C | 0 |

Now it can answer for a load it never saw. At 60% load: `25 + 0.5 x 60 = 55 °C`.

A neural network works the same way, but with thousands of weights or more, so it can learn more
complicated patterns.

**Remember:** we do not type the knowledge in. We show the model its error, and it adjusts itself.

### 6. What are the inputs and outputs?

A typical model for the bushing example. The model used by Siemens Energy may differ.

| | What | Example |
|---|---|---|
| Input | Position inside the part | 2 cm from the centre, 80 cm high |
| Input | Operating conditions | Current, air temperature, oil temperature |
| **Output** | **Temperature at that position** | **95 °C** |

To find the hotspot, keep the conditions the same and ask about thousands of positions. The highest
answer is the hotspot.

The heat equation, material values and measurements are used **only during training**. They are not
inputs in daily use, because what the model learned is stored in its weights.

### 7. Where does the ground truth come from?

**Ground truth** is what the model's answer is compared with during training.

| Source | How it works | Limit |
|---|---|---|
| Real measurements | Put sensors inside a test machine | Expensive, few points |
| Simulation | Software calculates the values | Only as good as its settings |
| Physics equation | Check whether the answer obeys the rule | Also needs known values at the edges |

**How can an equation replace the true answer?** To solve `x + 3 = 10`, suppose the guess is `x = 5`.
We know it is wrong without knowing the answer, because 5 + 3 is 8. A physics-informed model (PINN)
learns in the same way. Its target is not "95 °C", but "equation error = 0".
More detail: [physics-informed training](physics-informed-training.md).

**For complex machines, the usual path is:**

1. Build a simulation.
2. Check it against a few real measurements, and fix it if they do not match.
3. Run many cases, for example 500, with different conditions.
4. Train the AI on about 400 cases.
5. Test it on the other 100, which it has never seen.

**Remember:** if the simulation is wrong, the AI learns the same mistake.

### 8. How do I create a simulation?

| Step | What to do | Motor example |
|---|---|---|
| 1. Shape | Draw the part | Shaft, winding, casing |
| 2. Materials | Say how each material behaves | Copper carries heat well |
| 3. Mesh | Cut it into small pieces | 200,000 cells |
| 4. Conditions | Say what heats and cools it | 500 W of heat, 30 °C air |
| 5. Solve | Calculate every piece | Temperature everywhere |
| 6. Check | Compare with measurements | Simulation 61 °C, sensor 60 °C |

Common tools: Python for simple shapes, OpenFOAM and FEniCS (free), Ansys and COMSOL (paid).

A complete small simulation. A metal rod is held at 100 °C on one end and 40 °C on the other. When the
temperature settles, each middle point is the average of its neighbours:

```python
import numpy as np

T = np.array([100.0, 40, 40, 40, 40])  # the ends stay fixed

for _ in range(100):
    T[1:-1] = (T[:-2] + T[2:]) / 2     # average of the two neighbours

print(T)                               # about [100, 85, 70, 55, 40]
```

---

## Why use AI at all?

### 9. If we have an equation, why use AI?

If a simple formula gives the answer, **use the formula**. But most real problems only have a rule:

| Type | Example | Gives the answer directly? |
|---|---|---|
| Formula | `T = 25 + 0.5 x load` | Yes |
| Rule | "Heat in = heat out + heat stored" | No. It must be solved for all points together |

For real shapes with several materials, solving the rule usually needs a simulation.

### 10. If we have a simulation, why use AI?

**Mainly for speed.** A fast AI copy of a simulation is called a **surrogate**.

**Example:** 100 motors have sensors for load, air temperature and casing temperature. We want to know
how blocked the cooling is, but no sensor measures that. One motor shows 80% load, 30 °C air and a
78 °C casing. The trained model tries different blockage values:

| Blockage tried | Model's casing temperature | Matches 78 °C? |
|---|---|---|
| 0% | 65 °C | No |
| 20% | 71 °C | No |
| **40%** | **78 °C** | **Yes** |

The cooling is probably about 40% blocked, so the CMMS creates a cleaning work order. Finding a hidden
cause like this is called an **inverse problem**.

If each motor needs about 100 tries:

| | One motor | 100 motors |
|---|---|---|
| Simulation, 1 hour per try | About 4 days | More than a year |
| AI model | Under a second | Seconds |

AI has other uses too, such as learning from real sensors when the physics is not fully known.

**Remember:** for only a few answers, use the simulation and skip the AI.

### 11. Why not use a simple neural network?

For a few numbers in and a few numbers out, a simple network in plain PyTorch is enough. PhysicsNeMo
includes simple networks too, and it starts to help when the problem is harder:

| Difficulty | What PhysicsNeMo offers |
|---|---|
| The output is a full temperature or airflow map | Models such as FNO |
| The 3D shape changes | Models such as MeshGraphNet and DoMINO |
| There is little data, but known physics | Tools to add equations to the training |
| The data is very large | Data loading and multi-GPU training |

**Remember:** all of this is possible in PyTorch. PhysicsNeMo saves you from writing it yourself.

---

## Which method should I use?

| Situation | Use |
|---|---|
| A simple limit is enough, such as "alarm above 80 °C" | Simple rule |
| A formula gives the answer | Formula |
| A few accurate answers are needed | Simulation |
| Many fast answers, a few numbers in and out | Simple neural network |
| Many fast answers, full maps or complex shapes | PhysicsNeMo |
| A few sensors and known physics | Physics-informed model (PINN) |
| Unknown physics and plenty of data | Data-driven model |
| Unknown physics and no data | AI cannot learn it |

## Words to know

| Word | Meaning |
|---|---|
| Simulation | Calculating how a system behaves. Accurate, but often slow |
| Surrogate | A fast AI copy of a slow calculation |
| Ground truth | The values, or the rule, a model is checked against |
| Weights | The numbers a model adjusts while learning |
| PINN | Physics-informed neural network, trained to obey an equation |
| Virtual sensor | A model that estimates a value where there is no sensor |
| Inverse problem | Working back from the effect to the cause |
| Mesh | A shape cut into small pieces for calculation |

**Next:** [Task 02, train a first PhysicsNeMo model](../../tasks/task-02-first-model/LESSON.md)
