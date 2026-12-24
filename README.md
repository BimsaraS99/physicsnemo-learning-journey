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
| 02 | [Environment and first PhysicsNeMo model](tasks/task-02-first-model/LESSON.md) | Next |

The full path has 38 tasks: see the [course plan](COURSE_PLAN.md).

## Cheat sheets

**New to this topic? Start with the first one.**

- [PhysicsNeMo overview](cheatsheets/physicsnemo-overview.md): what it is, how it learns and when to use it
- [Physics-informed training](cheatsheets/physics-informed-training.md): how an equation is used to train a model
- [Git](cheatsheets/git.md): everyday commands

## Repo contents

- `tasks/`: the lesson, notes and project for each task
- `cheatsheets/`: short answers and commands to look up
- `COURSE_PLAN.md`: the full plan

## Tools

Python, PyTorch, PhysicsNeMo, Ubuntu 24.04 on WSL, NVIDIA RTX 5050 Laptop GPU (8 GB)
