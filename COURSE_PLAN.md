# PhysicsNeMo course plan: from zero to an equipment digital twin

**Goal:** start with no knowledge, understand the theory properly, and finish by building a
physics-informed model of real equipment that can support a CMMS (maintenance management system).

## What is PhysicsNeMo?

Engineers predict things like temperature, stress and airflow by solving physics equations with
simulation software. This is accurate but often slow.

PhysicsNeMo is NVIDIA's open-source Python library, built on PyTorch, for training AI models that
learn this physics. Once trained, a model can give an approximate answer very quickly.

| Way to train | The model learns from | Example |
|---|---|---|
| Data-driven | Simulation or sensor data | Learn from 1,000 solved cases |
| Physics-informed | The physics equation itself | Penalise answers that break the heat equation |
| Both together | Some data and the equation | Few sensors, but known physics |

**Why this matters for a CMMS:** a sensor may only measure the outside of a motor. A physics-informed
model can estimate the temperature inside, or estimate a hidden value such as friction or cooling
loss. That can trigger a work order before a failure.

## How each task works

1. **Learn:** read the theory lesson for the task.
2. **Note:** write `notes.md` in your own words.
3. **Build:** do the project in code.
4. **Check:** compare with the "Done when" column, and answer the review questions.
5. **Push:** commit and push to GitHub.
6. **Next:** share the result, get feedback, then receive the next task.

Do not skip the notes. They are what you will come back to later.

## Course map

| Phase | Topic | Tasks |
|---|---|---|
| 0 | Introduction, setup and Git | 00-02 |
| 1 | Python for science | 03-05 |
| 2 | The maths you need | 06-08 |
| 3 | Physics and simulation | 09-12 |
| 4 | Deep learning with PyTorch | 13-16 |
| 5 | PINNs from scratch | 17-20 |
| 6 | PhysicsNeMo core | 21-24 |
| 7 | Neural operators | 25-27 |
| 8 | Meshes and graph networks | 28-29 |
| 9 | Advanced topics | 30-32 |
| 10 | Final project: equipment digital twin | 33-37 |

## Shorter path

Changed on 2026-12-28, to reach physics-informed models sooner. The task numbers below stay the same.

1. **Tasks 06 to 08:** one maths task, in the folder `task-06-to-08-maths-for-physics`.
2. **Task 09:** simulate heat in a metal rod.
3. **Tasks 13 and 14:** one PyTorch task, in the folder `task-13-to-14-pytorch`.
4. **Task 17:** the first physics-informed model, on motor cooling.
5. **Tasks 18, 21 and 22:** the same ideas with PhysicsNeMo's own tools.

When one folder covers several tasks, its name shows them, such as `task-06-to-08-...`.

The other tasks (2D heat, vibration, fluids and the rest of PyTorch) come later, when a project needs them.

## Phase 0: Introduction, setup and Git

| Task | Learn | Project | Done when |
|---|---|---|---|
| 00 | What PhysicsNeMo is, how it works, uses and limits | Explain it simply and choose a maintenance use case | Your notes cover all three parts |
| 01 | Git basics: commit, push, README, `.gitignore` | Set up this repo and write your first note | The repo is on GitHub with a README and one note |
| 02 | WSL, virtual environments, GPU, what a surrogate model is | Install PhysicsNeMo and train your first model on motor cooling | The model is saved, reloaded and plotted against the true curve |

## Phase 1: Python for science

| Task | Learn | Project | Done when |
|---|---|---|---|
| 03 | Variables, loops, functions, files | Equipment log: read readings, flag high temperatures | The script reports the correct alarms |
| 04 | NumPy arrays, shapes, vectorised code | Analyse a made-up day of motor sensor data | Statistics are computed without loops |
| 05 | Matplotlib: lines, heatmaps, labels | Plot temperature over time and as a 2D map | Plots are saved with units and titles |

## Phase 2: The maths you need

| Task | Learn | Project | Done when |
|---|---|---|---|
| 06 | Derivatives and slopes, numerical derivatives | Find the heating rate of a motor from its readings | Your derivative matches the exact one |
| 07 | Partial derivatives, gradient, vectors, matrices | Plot a temperature field and its gradient arrows | Arrows point towards rising temperature |
| 08 | ODEs and PDEs, initial and boundary conditions | Solve Newton's law of cooling with Euler steps | Smaller steps give a smaller error |

## Phase 3: Physics and simulation

| Task | Learn | Project | Done when |
|---|---|---|---|
| 09 | Heat conduction and the 1D heat equation | Simulate a heated rod with finite differences | The result matches a known solution |
| 10 | 2D heat, stability, grid size | Simulate a hot spot on a metal plate | You can show and explain an unstable run |
| 11 | Vibration: mass, spring, damper, resonance | Simulate a machine with imbalance | The resonance peak is at the expected frequency |
| 12 | Fluids: velocity, pressure, Reynolds number, Navier-Stokes | Simulate flow in a simple channel | The velocity profile is a parabola |

## Phase 4: Deep learning with PyTorch

| Task | Learn | Project | Done when |
|---|---|---|---|
| 13 | Tensors, autograd, gradient descent | Fit a line, with the update step written by hand | The learned line matches the data |
| 14 | Neural networks, loss, optimisers, activations | Train a network to learn a curve | The loss falls and the curve fits |
| 15 | Train/validation/test, overfitting, scaling | Predict motor temperature from load and speed | Error is reported on unseen data |
| 16 | GPU training, checkpoints, tidy project layout | Turn Task 15 into a clean, reusable project | Training can stop and resume |

## Phase 5: PINNs from scratch

A PINN is a physics-informed neural network. You build it by hand first, so that PhysicsNeMo is
not a black box later.

| Task | Learn | Project | Done when |
|---|---|---|---|
| 17 | PINN idea, residual loss, collocation points | Solve the cooling ODE with a PINN | It matches your solution from Tasks 06 to 08 |
| 18 | PINNs for PDEs, boundary loss | Solve the 1D heat equation with a PINN | It is compared with your Task 09 solver |
| 19 | Why PINNs fail: loss weights, scaling, sampling | Break a PINN on purpose, then repair it | A table shows what helped and what did not |
| 20 | Inverse problems: finding unknown values | Estimate thermal diffusivity from noisy sensors | The true value is recovered within a stated error |

## Phase 6: PhysicsNeMo core

| Task | Learn | Project | Done when |
|---|---|---|---|
| 21 | Library structure, models, saving and loading | Train a PhysicsNeMo `FullyConnected` model | The model is saved, reloaded and gives the same output |
| 22 | SymPy equations and `PhysicsInformer` | Redo Task 18 with PhysicsNeMo | You can compare it with your handmade version |
| 23 | Hydra config, logging, experiment tracking | Run several experiments from config files | Results are in one comparison table |
| 24 | Navier-Stokes PINN | Official lid-driven cavity example (`cfd/ldc_pinns`) | You can explain every loss term and the flow plot |

## Phase 7: Neural operators

A PINN normally solves one case. An operator learns a whole family of cases.

| Task | Learn | Project | Done when |
|---|---|---|---|
| 25 | Operators and surrogates, Fourier transform, FNO | Official Darcy flow example (`cfd/darcy_fno`) | Predictions are compared with true solutions |
| 26 | Making your own dataset, datapipes | FNO that predicts plate temperature from heat sources | Error and speed are compared with your Task 10 solver |
| 27 | Data plus physics | Official example (`cfd/darcy_physics_informed`) | You show whether physics helps when data is limited |

## Phase 8: Meshes and graph networks

| Task | Learn | Project | Done when |
|---|---|---|---|
| 28 | Meshes, nodes, cells, PyVista, PhysicsNeMo Mesh | Load, inspect and colour an equipment part | The part is displayed with a temperature field |
| 29 | Graph neural networks, MeshGraphNet | Small version of vortex shedding (`cfd/vortex_shedding_mgn`) | You can explain message passing and show a rollout |

## Phase 9: Advanced topics

| Task | Learn | Project | Done when |
|---|---|---|---|
| 30 | Transformer and geometry models: Transolver, DoMINO | Compare Transolver with FNO on Darcy flow | A table compares error, memory and speed |
| 31 | Uncertainty and out-of-range inputs | Add confidence ranges to your Task 26 model | It warns you on unfamiliar inputs |
| 32 | Diffusion models, active learning, multi-GPU training | Write a guide: which method for which problem | The guide covers every method in the course |

## Phase 10: Final project, equipment digital twin for a CMMS

The planned machine is an electric motor with a bearing. You can choose another machine at Task 33.

| Task | Build | Done when |
|---|---|---|
| 33 | Problem definition: machine, equations, sensors, failure types | A one-page design is written |
| 34 | Simulator and dataset for healthy and faulty states | The data is checked against expected physics |
| 35 | PhysicsNeMo surrogate that predicts the temperature field | Error is measured on unseen conditions |
| 36 | Inverse model that estimates hidden health values from sensors | It detects faults in test data, with false alarms reported |
| 37 | API and dashboard that create a CMMS work order | The demo runs from sensor reading to work order |

**Optional next step:** show the results on a 3D model in NVIDIA Omniverse.

## Repo layout

```text
physicsnemo-learning-journey/
  README.md            what this repo is, and your progress
  COURSE_PLAN.md       this file
  tasks/
    task-01-git-setup/
      LESSON.md        theory and project steps
      notes.md         theory in your own words
      project/         code
      results/         plots and small outputs
  cheatsheets/
    README.md          index: find a note by task or by question
    task-01-git-setup/ cheat sheets for that task
  capstone/            final project
```

Do not push large datasets, model checkpoints, virtual environments or passwords.

## Computer used

Checked on 2026-12-24.

| Item | Found | Meaning for this course |
|---|---|---|
| GPU | RTX 5050 Laptop, 8 GB | Good for learning. Large examples need smaller settings |
| RAM | 16 GB | Keep datasets small |
| Ubuntu 24.04 (WSL) | Installed, sees the GPU | PhysicsNeMo runs here |
| Python | 3.12 in Ubuntu | Supported by PhysicsNeMo |
| Git, VS Code, Docker | Installed on Windows | Docker is optional |

PhysicsNeMo changes quickly. In 2026 the older `physicsnemo-sym` repo was archived and moved into
the main library, so many older tutorials no longer match. Use the official links below.

## Official links

- Code: https://github.com/NVIDIA/physicsnemo
- Documentation: https://docs.nvidia.com/physicsnemo/latest/index.html
- Installation: https://docs.nvidia.com/physicsnemo/latest/getting-started/installation.html
- First training tutorial: https://docs.nvidia.com/physicsnemo/latest/user-guide/simple_training_example.html
- Examples: https://github.com/NVIDIA/physicsnemo/tree/main/examples

## Progress

- [ ] Phase 0: Introduction, setup and Git
- [ ] Phase 1: Python for science
- [ ] Phase 2: The maths you need
- [ ] Phase 3: Physics and simulation
- [ ] Phase 4: Deep learning with PyTorch
- [ ] Phase 5: PINNs from scratch
- [ ] Phase 6: PhysicsNeMo core
- [ ] Phase 7: Neural operators
- [ ] Phase 8: Meshes and graph networks
- [ ] Phase 9: Advanced topics
- [ ] Phase 10: Final project
