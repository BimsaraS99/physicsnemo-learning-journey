# Cheat sheet index

Start here to find something you forgot. Each task has its own folder, with the same name as its folder
in `tasks/`.

To search all notes on GitHub, press `/` on the repo page and type a word.

## By task

| Task | Cheat sheet | What is inside |
|---|---|---|
| 00 Introduction | [PhysicsNeMo overview](task-00-introduction/physicsnemo-overview.md) | What it is, how it learns, when to use it |
| 00 Introduction | [Physics-informed training](task-00-introduction/physics-informed-training.md) | How an equation is used to train a model |
| 01 Git setup | [Git](task-01-git-setup/git.md) | Everyday commands, undo, new repo |
| 02 First model | [First model](task-02-first-model/first-model.md) | What the training script does, PyTorch compared with PhysicsNeMo, when to trust a model |
| 03 Python basics | [Python basics](task-03-python-basics/python-basics.md) | Types, lists, dictionaries, loops, functions |
| 04 NumPy | [NumPy](task-04-numpy/numpy.md) | Common commands, missing values, shape and axis |
| 05 Matplotlib | [Plotting](task-05-matplotlib/plotting.md) | Line plots, temperature maps, showing model errors |
| 06 to 08 Maths | [Maths for physics](task-06-to-08-maths-for-physics/maths.md) | Slopes, equations, solving in steps, physics error |
| 09 Heat in a rod | [Heat equation](task-09-heat-in-a-rod/heat-equation.md) | Heat conduction, simulation, stability |
| 13 and 14 PyTorch | [PyTorch](task-13-to-14-pytorch/pytorch.md) | Tensors, slopes, gradient descent, training lines |
| 13 and 14 PyTorch | [Notebooks](task-13-to-14-pytorch/notebooks.md) | Set up and run `.ipynb` files in VS Code with WSL |
| 17 First PINN | [PINN](task-17-first-pinn/pinn.md) | Physics loss, check points, why data matters, PINN or surrogate for complex simulations |
| 18 Heat PINN | [Heat PINN](task-18-heat-pinn/heat-pinn.md) | Learning without data, the loss formula with numbers, T(0, t), edges, the heat equation |
| 21 PhysicsNeMo models | [Models](task-21-physicsnemo-models/models.md) | Make, save and load a model, one model for many motors |
| 22 PhysicsInformer | [PhysicsInformer](task-22-physics-informer/physics-informer.md) | Write an equation, get the physics error |

## By question

### Basics

- [What is PhysicsNeMo?](task-00-introduction/physicsnemo-overview.md#1-what-is-physicsnemo)
- [What is it used for?](task-00-introduction/physicsnemo-overview.md#2-what-is-it-used-for)
- [How can it help a CMMS?](task-00-introduction/physicsnemo-overview.md#3-how-can-it-help-a-cmms)
- [If a sensor measures the temperature, why train a model?](task-00-introduction/physicsnemo-overview.md#4-if-a-sensor-measures-the-temperature-why-train-a-model)
- [What does this word mean?](task-00-introduction/physicsnemo-overview.md#words-to-know)

### Training and ground truth

- [How can an AI model learn to predict temperature?](task-00-introduction/physicsnemo-overview.md#5-how-can-an-ai-model-learn-to-predict-temperature)
- [What are the inputs and outputs?](task-00-introduction/physicsnemo-overview.md#6-what-are-the-inputs-and-outputs)
- [Where does the ground truth come from?](task-00-introduction/physicsnemo-overview.md#7-where-does-the-ground-truth-come-from)
- [How do I create a simulation?](task-00-introduction/physicsnemo-overview.md#8-how-do-i-create-a-simulation)
- [What does the Task 02 script do?](task-02-first-model/first-model.md#1-what-does-the-task-02-script-do)
- [What does the training output mean?](task-02-first-model/first-model.md#2-what-does-the-output-mean)
- [Why can a low loss hide a poor model?](task-02-first-model/first-model.md#why-can-a-low-loss-hide-a-poor-model)
- [Why did the model fail outside its training range?](task-02-first-model/first-model.md#why-did-the-model-fail-after-60-minutes)

### Physics in the model

- [Does the equation go in the loss or the architecture?](task-00-introduction/physics-informed-training.md#1-where-does-the-equation-go-the-loss-or-the-architecture)
- [How is the physics error calculated?](task-00-introduction/physics-informed-training.md#2-how-is-the-physics-error-calculated)
- [Can the architecture change too?](task-00-introduction/physics-informed-training.md#3-can-the-architecture-change-too)
- [What is a PINN?](task-17-first-pinn/pinn.md#1-what-is-a-pinn)
- [How do I write the physics loss?](task-17-first-pinn/pinn.md#2-how-do-i-write-the-physics-loss)
- [What are check points?](task-17-first-pinn/pinn.md#3-what-are-check-points)
- [Can a PINN learn without measurements?](task-17-first-pinn/pinn.md#4-can-a-pinn-learn-without-measurements)
- [If physics alone works, why do we need data?](task-17-first-pinn/pinn.md#5-if-physics-alone-works-why-do-we-need-data)
- [Does a complex simulation need many equations in the loss?](task-17-first-pinn/pinn.md#6-does-a-complex-simulation-need-many-equations-in-the-loss)
- [How can a network learn without data?](task-18-heat-pinn/heat-pinn.md#1-how-can-a-network-learn-without-data)
- [What do we give the network?](task-18-heat-pinn/heat-pinn.md#2-what-do-we-give-the-network)
- [Does the equation give the GT temperature?](task-18-heat-pinn/heat-pinn.md#3-does-the-equation-give-the-gt-temperature)
- [What does the full loss look like? (formulas)](task-18-heat-pinn/heat-pinn.md#4-what-does-the-full-loss-look-like)
- [Does the code switch between the losses?](task-18-heat-pinn/heat-pinn.md#5-does-the-code-switch-between-the-losses)
- [Why are the start and edges needed?](task-18-heat-pinn/heat-pinn.md#6-why-are-the-start-and-edges-needed)
- [How is a loss calculated? (with numbers)](task-18-heat-pinn/heat-pinn.md#7-how-is-a-loss-calculated)
- [What does T(0, t) mean?](task-18-heat-pinn/heat-pinn.md#8-what-does-t0-t-mean)
- [Is the edge loss only there to keep both ends at 25 °C?](task-18-heat-pinn/heat-pinn.md#9-is-the-edge-loss-only-there-to-keep-both-ends-at-25-c)
- [How do I read the heat equation with numbers?](task-18-heat-pinn/heat-pinn.md#10-how-do-i-read-the-heat-equation-with-numbers)
- [What do the heat PINN results mean? (figures)](../tasks/task-18-heat-pinn/results/explained/README.md)
- [What do the PINN results mean? (figures)](../tasks/task-17-first-pinn/results/explained/README.md)

### PhysicsNeMo tools

- [How do I make a PhysicsNeMo model?](task-21-physicsnemo-models/models.md#1-how-do-i-make-a-physicsnemo-model)
- [How do I save and load it?](task-21-physicsnemo-models/models.md#2-how-do-i-save-and-load-it)
- [How can one model work for many motors?](task-21-physicsnemo-models/models.md#3-how-can-one-model-work-for-many-motors)
- [How do I write an equation?](task-22-physics-informer/physics-informer.md#1-how-do-i-write-an-equation)
- [How do I get the physics error?](task-22-physics-informer/physics-informer.md#2-how-do-i-get-the-physics-error)
- [What do names like T__x__x mean?](task-22-physics-informer/physics-informer.md#3-what-do-the-names-mean)

### Choosing a method

- [If we have an equation, why use AI?](task-00-introduction/physicsnemo-overview.md#9-if-we-have-an-equation-why-use-ai)
- [If we have a simulation, why use AI?](task-00-introduction/physicsnemo-overview.md#10-if-we-have-a-simulation-why-use-ai)
- [Why not use a simple neural network?](task-00-introduction/physicsnemo-overview.md#11-why-not-use-a-simple-neural-network)
- [What is the difference between a PyTorch network and a PhysicsNeMo model?](task-02-first-model/first-model.md#3-what-is-the-difference-between-a-pytorch-network-and-a-physicsnemo-model)
- [Must the equations be in the loss at all? PINN or surrogate?](task-17-first-pinn/pinn.md#7-must-the-equations-be-in-the-loss-at-all)
- [Which method should I use?](task-00-introduction/physicsnemo-overview.md#which-method-should-i-use)

### Python

- [What is a variable?](task-03-python-basics/python-basics.md#1-what-is-a-variable)
- [Why is a number from a file text?](task-03-python-basics/python-basics.md#2-why-is-a-number-from-a-file-text)
- [What is the difference between a list and a dictionary?](task-03-python-basics/python-basics.md#3-what-is-the-difference-between-a-list-and-a-dictionary)
- [How do if and for work?](task-03-python-basics/python-basics.md#4-how-do-if-and-for-work)
- [What is a function?](task-03-python-basics/python-basics.md#5-what-is-a-function)
- [How do I find the biggest value?](task-03-python-basics/python-basics.md#6-how-do-i-find-the-biggest-value)
- [Is the equipment log AI, or a rule-based system?](task-03-python-basics/python-basics.md#7-is-the-equipment-log-ai-or-a-rule-based-system)
- [Which NumPy command do I need?](task-04-numpy/numpy.md#common-commands)
- [What does vectorised mean?](task-04-numpy/numpy.md#what-does-vectorised-mean)
- [What is nan?](task-04-numpy/numpy.md#what-is-nan)
- [What do shape and axis mean?](task-04-numpy/numpy.md#what-do-shape-and-axis-mean)

### Maths

- [What is a derivative?](task-06-to-08-maths-for-physics/maths.md#1-what-is-a-derivative)
- [How do I read a differential equation?](task-06-to-08-maths-for-physics/maths.md#2-how-do-i-read-a-differential-equation)
- [How does a computer solve it?](task-06-to-08-maths-for-physics/maths.md#3-how-does-a-computer-solve-it)
- [What is the physics error?](task-06-to-08-maths-for-physics/maths.md#4-what-is-the-physics-error)
- [What does the physics error look like? (figures)](../tasks/task-06-to-08-maths-for-physics/results/explained/README.md)
- [What do ODE, PDE and boundary condition mean?](task-06-to-08-maths-for-physics/maths.md#5-what-do-the-other-words-mean)

### Simulation

- [What does the heat equation say?](task-09-heat-in-a-rod/heat-equation.md#1-what-does-the-heat-equation-say)
- [How is it different from the motor cooling equation?](task-09-heat-in-a-rod/heat-equation.md#2-how-is-it-different-from-the-motor-cooling-equation)
- [How do I simulate heat?](task-09-heat-in-a-rod/heat-equation.md#3-how-do-i-simulate-it)
- [Why did my simulation explode?](task-09-heat-in-a-rod/heat-equation.md#4-why-did-my-simulation-explode)
- [What are initial and boundary conditions?](task-09-heat-in-a-rod/heat-equation.md#5-initial-and-boundary-conditions)
- [Is the rod being heated during the simulation?](task-09-heat-in-a-rod/heat-equation.md#6-is-the-rod-being-heated-during-the-simulation)
- [Is each point calculated separately?](task-09-heat-in-a-rod/heat-equation.md#7-is-each-point-calculated-separately)
- [How do I read the heatmap?](task-09-heat-in-a-rod/heat-equation.md#8-how-do-i-read-the-heatmap)
- [Where do the exact values come from?](task-09-heat-in-a-rod/heat-equation.md#9-where-do-the-exact-values-come-from)
- [What do the rod results mean? (figures)](../tasks/task-09-heat-in-a-rod/results/explained/README.md)

### PyTorch

- [What is a tensor?](task-13-to-14-pytorch/pytorch.md#1-what-is-a-tensor)
- [What is autograd?](task-13-to-14-pytorch/pytorch.md#2-what-is-autograd)
- [What is gradient descent?](task-13-to-14-pytorch/pytorch.md#3-what-is-gradient-descent)
- [What are the three training lines?](task-13-to-14-pytorch/pytorch.md#4-what-are-the-three-training-lines)
- [Why does a network need an activation function?](task-13-to-14-pytorch/pytorch.md#5-why-does-a-network-need-an-activation-function)
- [How do I get dT/dt from a network?](task-13-to-14-pytorch/pytorch.md#6-how-do-i-get-dtdt-from-a-network)
- [What is k?](task-13-to-14-pytorch/pytorch.md#7-what-is-k)
- [Is k different for each motor?](task-13-to-14-pytorch/pytorch.md#8-is-k-different-for-each-motor)
- [What is the equation in the cooling function?](task-13-to-14-pytorch/pytorch.md#9-what-is-the-equation-in-the-cooling-function)
- [Can the model predict where there is no sensor?](task-13-to-14-pytorch/pytorch.md#10-can-the-model-predict-where-there-is-no-sensor)
- [What is overfitting?](task-13-to-14-pytorch/pytorch.md#11-what-is-overfitting)
- [What do the PyTorch results mean? (figures)](../tasks/task-13-to-14-pytorch/results/explained/README.md)

### Notebooks

- [What is the difference between .py and .ipynb?](task-13-to-14-pytorch/notebooks.md#1-what-is-the-difference-between-py-and-ipynb)
- [How do I set up notebooks in WSL?](task-13-to-14-pytorch/notebooks.md#2-how-do-i-set-it-up-in-wsl)
- [How do I run a notebook?](task-13-to-14-pytorch/notebooks.md#3-how-do-i-run-one)
- [Why does my notebook give a strange result?](task-13-to-14-pytorch/notebooks.md#4-why-does-my-notebook-give-a-strange-result)
- [How do I know the kernel is correct?](task-13-to-14-pytorch/notebooks.md#5-how-do-i-know-the-kernel-is-correct)

### Plotting

- [Which plotting command do I need?](task-05-matplotlib/plotting.md#common-commands)
- [How do I show whether a physics model is good?](task-05-matplotlib/plotting.md#how-do-i-show-whether-a-physics-model-is-good)
- [Which colours should I use?](task-05-matplotlib/plotting.md#which-colours-should-i-use)
- [Why is my map upside down?](task-05-matplotlib/plotting.md#why-is-my-map-upside-down)

### Git

- [Everyday commands](task-01-git-setup/git.md#every-day)
- [How do I undo a change?](task-01-git-setup/git.md#undo)
- [How do I start a new repo?](task-01-git-setup/git.md#start-a-new-repo)
