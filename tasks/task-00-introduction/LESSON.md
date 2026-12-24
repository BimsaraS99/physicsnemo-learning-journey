# Task 00: Introduction to PhysicsNeMo

**Goal:** understand what PhysicsNeMo is, why it exists, how it is used and where it is applied.
There is no code to run in this task.

## 1. PhysicsNeMo in one minute

**PhysicsNeMo is NVIDIA's open-source Python library for building AI models that learn physics.**

You give it examples of a physical system, the physics equations, or both. It trains a neural network.
The network can then predict things like temperature, pressure, stress or airflow very quickly.

| Fact | Detail |
|---|---|
| Made by | NVIDIA |
| Language | Python, built on PyTorch |
| Price and licence | Free, Apache 2.0 |
| Older names | SimNet, then Modulus, now PhysicsNeMo |
| Runs on | Mainly NVIDIA GPUs, from a laptop to many servers |

Old tutorials that say "SimNet" or "Modulus" are about the same project, but their code may no longer work.

**Do not confuse it with NVIDIA NeMo.** NeMo is for language and speech AI, such as chatbots.
PhysicsNeMo is for physics.

## 2. The problem it solves

Suppose you want to know the temperature everywhere inside a motor. You have three choices:

| Method | Good | Bad |
|---|---|---|
| **Measure** with sensors | Real values | You only know the few points where sensors fit |
| **Simulate** with engineering software | Detailed and trusted | Can take hours or days for each case |
| **AI model** (a surrogate) | Answers very quickly | Needs training, and is an approximation |

Engineering simulation has two common types:

- **CFD** (computational fluid dynamics): air, water and other flows
- **FEM** (finite element method): often used for stress, vibration and heat in solid parts

PhysicsNeMo builds the third option. A **surrogate** is a fast AI copy of a slow calculation. You pay
the cost once, during training. After that, each answer is cheap.

## 3. How AI can learn physics

### Way 1: From data

Show the model many solved examples. It learns the pattern.

- **Needs:** many simulation results or measurements
- **Risk:** it can give impossible answers in situations it has not seen

### Way 2: From the equation

Give the model the physics equation. During training it is penalised whenever its answer breaks the
equation. This is a **PINN**, a physics-informed neural network.

- **Needs:** the right equation and boundary conditions, with little or no data
- **Risk:** it can be slow and difficult to train

### Way 3: From both

Combine some data with the equation. This suits real equipment, where you have a few sensors and you
know some of the physics.

```text
total loss  =  error against the data  +  error against the physics equation
```

The **loss** is one number that says how wrong the model is. Training makes it smaller.

### An example

A motor has one sensor on its casing.

- Data only: the model knows about that one point.
- Data and the heat equation: the model can also estimate the temperature **inside**, because heat has
  to flow in a way that fits the sensor reading.

This is called a **virtual sensor**, and it is one of the most useful ideas for maintenance.

## 4. What is inside PhysicsNeMo

| Part | What it gives you |
|---|---|
| `models` | Ready-made neural networks for physics |
| `sym` | Turns physics equations into training losses |
| `datapipes` | Loads simulation data efficiently |
| `mesh` | Handles 3D shapes and simulation meshes |
| `metrics` | Measures how good a prediction is |
| `distributed` | Trains on many GPUs |
| Examples | Complete projects to learn from and adapt |

### The main model families

You do not need to understand these yet. Just know that each suits a type of problem.

| Family | Simple idea | Good for |
|---|---|---|
| Fully connected network | Numbers in, numbers out | Simple problems and PINNs |
| FNO (Fourier neural operator) | Learns patterns as waves | Fields on a regular grid |
| MeshGraphNet | Neighbouring points pass messages | Irregular shapes, real parts |
| Transolver, DoMINO | Handle complex 3D geometry | Cars, aircraft, large parts |
| Diffusion models | Create several realistic outcomes | Weather detail, uncertainty |

## 5. How you use it

Every project follows the same seven steps:

1. **Define the question.** For example: what is the hottest point in this motor?
2. **Get data or equations.** From simulation, sensors or theory.
3. **Choose a model** that suits the problem.
4. **Train it** on a GPU.
5. **Test it** against results it has not seen.
6. **Deploy it** so that other software can call it.
7. **Monitor it**, and retrain when the equipment changes.

Creating a model takes only a few lines of Python:

```python
import torch
from physicsnemo.models.mlp.fully_connected import FullyConnected

model = FullyConnected(in_features=32, out_features=64)
output = model(torch.randn(128, 32))  # 128 samples, 32 inputs each
print(output.shape)                   # torch.Size([128, 64])
```

This model knows nothing yet. Most of the real work is in the data, the physics and the testing.

## 6. Where it is used

The speed and accuracy figures below are claims made by the companies involved. They apply to those
specific cases.

### Closest to maintenance

| Who | What they built | Reported result |
|---|---|---|
| [Siemens Energy](https://developer.nvidia.com/blog/spotlight-siemens-energy-accelerates-power-grid-asset-simulation-10000x-using-nvidia-physicsnemo/) | A PINN that finds the hotspot temperature in transformer bushings | Under one second, with error under 4%. In field trials in 2024 |
| [Siemens Energy](https://developer.nvidia.com/blog/spotlight-siemens-energy-accelerates-power-grid-asset-simulation-10000x-using-nvidia-physicsnemo/) | A graph network for heat in gas-insulated switchgear | About 10,000 times faster than CFD. Proof of concept |
| [Siemens Energy](https://blogs.nvidia.com/blog/siemens-energy-nvidia-industrial-digital-twin-power-plant-omniverse/) | A model of steam and water flow in power plant pipes, to estimate corrosion | Aim: from up to eight weeks to hours. Announced in 2021 |
| [Wistron](https://blogs.nvidia.com/blog/digital-twins-nvidia-physicsnemo-wistron) | A digital twin of temperature and airflow in a test room | From nearly 15 hours to 3.3 seconds |

The bushing example is very close to the final project of this course.

### Other industries

| Industry | Example uses |
|---|---|
| Cars and aircraft | Airflow around a shape, faster design |
| Weather and climate | Forecasts, floods, hurricane risk |
| Energy | Wind farms, reservoirs, CO2 storage |
| Electronics | Heat in chips and data centres |
| Machinery | Centrifugal pump simulation |
| Healthcare | Blood flow |

NVIDIA lists more on its [PhysicsNeMo page](https://developer.nvidia.com/physicsnemo).

## 7. What it could do for a CMMS

A CMMS stores equipment, work orders and maintenance history. PhysicsNeMo does not replace it. It gives
the CMMS better information.

```text
Sensors  -->  PhysicsNeMo model  -->  Health estimate  -->  Rule  -->  CMMS work order
(casing       (temperature inside,    (cooling is        (below a
 temperature,  cooling rate)           30% weaker)        limit?)
 load, speed)
```

| Equipment | Physics | What it could estimate |
|---|---|---|
| Motor | Heat | Winding temperature, blocked cooling |
| Bearing | Friction, heat, vibration | Lubrication problems, wear |
| Pump | Fluid flow | Efficiency loss, cavitation risk |
| Heat exchanger | Heat and flow | Fouling (dirt build-up) |
| Pipe | Flow and corrosion | Wall thinning |
| Structure or shaft | Stress and vibration | Fatigue |

These are ideas, not ready-made features. Each one needs its own model, data and testing.

### How it fits with other NVIDIA tools

| Tool | Job |
|---|---|
| **PhysicsNeMo** | Predict the physical condition of the equipment |
| Omniverse | Show the equipment and results in 3D |
| Triton Inference Server | Serve the trained model to other software |
| RAPIDS | Process large amounts of sensor data |
| NeMo Agent Toolkit | Let an AI agent use the result, such as drafting a work order |

## 8. When not to use it

Knowing the limits is as important as knowing the uses.

- **You need one accurate answer for one case.** Use a normal solver. One
  [study](https://arxiv.org/pdf/2302.04107) found that PINNs did not beat the finite element method when
  both time and accuracy were considered.
- **A simple formula or rule works.** Use that. A temperature limit may be enough.
- **There is no known physics and little data.** The model has nothing to learn from.
- **The situation is outside the training range.** The answer may be wrong and still look believable.
- **Safety depends on it.** Do not rely on the model alone. Keep the normal protection and inspections.

PhysicsNeMo is most useful when you need **many fast answers**, or when you need to **estimate something
you cannot measure**.

## 9. Words to remember

| Word | Meaning |
|---|---|
| Simulation | Calculating how a system behaves |
| Surrogate | A fast AI copy of a slow calculation |
| PINN | A network trained to obey a physics equation |
| PDE | An equation describing change in space and time, such as heat flow |
| Boundary condition | What happens at the edges, such as "this side is 25 °C" |
| Forward problem | Known cause, find the effect |
| Inverse problem | Known effect, find the cause. Used to find faults |
| Neural operator | A model that learns a whole family of cases |
| Digital twin | A digital copy of real equipment, updated with its data |
| Inference | Using a trained model to get an answer |

## 10. Your project

Create `tasks/task-00-introduction/notes.md` and complete three parts.

**Part A: Explain it.** In five sentences or fewer, explain PhysicsNeMo to a maintenance manager who
does not know AI.

**Part B: Choose a method.** For each case, choose *normal solver*, *data-driven surrogate*,
*physics-informed model* or *simple rule*, and give a one-line reason.

1. Check the stress in one bracket, once, before manufacturing.
2. Predict airflow for 5,000 fan designs. You already have 800 simulations.
3. Estimate the temperature inside a motor from two outside sensors.
4. Send an alarm when oil temperature goes above 80 °C.
5. Estimate how blocked a heat exchanger is from its inlet and outlet temperatures.

**Part C: Your idea.** Choose one machine you know. Write down:

- the failure you want to catch
- the physics involved
- what you can measure
- the hidden value you want to estimate
- what the CMMS should do with the result

Keep Part C. It can become your final project.

## Done when

- [ ] `notes.md` has parts A, B and C in your own words
- [ ] You can explain the three ways to train a model without looking
- [ ] Your notes are pushed to GitHub

## Review questions

1. What is the difference between a simulation and a surrogate?
2. Why can a physics-informed model estimate a temperature where there is no sensor?
3. Give one situation where you should not use PhysicsNeMo.

## Read more

- [PhysicsNeMo documentation](https://docs.nvidia.com/physicsnemo/latest/index.html)
- [PhysicsNeMo code and examples](https://github.com/NVIDIA/physicsnemo)
- [Model architectures](https://docs.nvidia.com/physicsnemo/latest/user-guide/model_architectures.html)
