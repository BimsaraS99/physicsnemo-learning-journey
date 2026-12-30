# PhysicsNeMo learning journey

Learning [NVIDIA PhysicsNeMo](https://github.com/NVIDIA/physicsnemo) from zero, one task at a time.
Each task has theory, notes and a small project.

## What is PhysicsNeMo?

PhysicsNeMo is an open-source Python library, built on PyTorch, for training AI models that learn
physics such as heat, vibration and fluid flow. A model can learn from data, from the physics
equation itself, or from both.

## Why this project?

The goal is a physics-informed digital twin of an electric motor for a maintenance management system
(CMMS). It should estimate conditions that sensors cannot measure directly, then raise a work order
before the equipment fails.

## Progress

| Task | Topic | Status |
|---|---|---|
| 00 | [Introduction to PhysicsNeMo](tasks/task-00-introduction/LESSON.md) | In progress |
| 01 | [Git basics](tasks/task-01-git-setup/LESSON.md) | Done |
| 02 | [Environment and first PhysicsNeMo model](tasks/task-02-first-model/LESSON.md) | Done |
| 03 | [Python basics: equipment log](tasks/task-03-python-basics/LESSON.md) | Done |
| 04 | [NumPy: a day of motor data](tasks/task-04-numpy/LESSON.md) | Done |
| 05 | [Matplotlib: plots and temperature maps](tasks/task-05-matplotlib/LESSON.md) | Done |
| 06 to 08 | [Maths behind physics-informed models](tasks/task-06-to-08-maths-for-physics/LESSON.md) | Done |
| 09 | [Simulate heat in a metal rod](tasks/task-09-heat-in-a-rod/LESSON.md) | Done |
| 13 and 14 | [Learning from data with PyTorch](tasks/task-13-to-14-pytorch/LESSON.md) | Done |
| 17 | [First physics-informed neural network](tasks/task-17-first-pinn/LESSON.md) | Done |
| 18 | [A PINN for heat in a rod](tasks/task-18-heat-pinn/LESSON.md) | Next |
| 21 | [One PhysicsNeMo model for many motors](tasks/task-21-physicsnemo-models/LESSON.md) | Lesson ready |
| 22 | [Let PhysicsNeMo check the physics](tasks/task-22-physics-informer/LESSON.md) | Lesson ready |

The full path has 38 tasks. Tasks 10 to 12, 15, 16, 19 and 20 come later: see the [shorter path](COURSE_PLAN.md#shorter-path) in the course plan.

## Cheat sheets

**New to this topic? Start with the first one.**

- [PhysicsNeMo overview](cheatsheets/task-00-introduction/physicsnemo-overview.md): what it is, how it learns and when to use it
- [Cheat sheet index](cheatsheets/README.md): find any note by task or by question

## Repo contents

- `tasks/`: the lesson, notes and project for each task
- `cheatsheets/`: short answers and commands, in one folder per task
- `COURSE_PLAN.md`: the full plan

## Tools

Python, PyTorch, PhysicsNeMo, Ubuntu 24.04 on WSL, NVIDIA RTX 5050 Laptop GPU (8 GB)
