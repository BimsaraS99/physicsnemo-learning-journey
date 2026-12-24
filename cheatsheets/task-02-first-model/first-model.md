# First model cheat sheet

What happens when you train a small model, and how PhysicsNeMo differs from plain PyTorch. The full
code is in the [Task 02 lesson](../../tasks/task-02-first-model/LESSON.md).

## 1. What does the Task 02 script do?

It shows a neural network 2,000 examples of a cooling motor. The network learns to predict the
temperature **without being given the cooling equation**.

| Step | What happens | Everyday version |
|---|---|---|
| 1. Data | A formula makes 2,000 training and 500 test examples | Practice questions, plus a separate exam |
| 2. Model | A network is created with random weights | A new student |
| 3. Training | It guesses, measures the error and adjusts, 3,001 times | Practising and correcting mistakes |
| 4. Test | It predicts the 500 examples it has never seen | Sitting the exam |
| 5. Save | The trained model is stored in a `.mdlus` file | Keeping the trained student for later |
| 6. Plot | The model is compared with the exact answer | Marking the work |

One example:

```text
Input:   20 minutes after stopping, cooling rate k = 0.05
Answer:  48.9 °C
```

## 2. What does the output mean?

| Output | Meaning |
|---|---|
| `Device: cuda` | It is running on the NVIDIA GPU |
| `loss` | How wrong the model is on the training data. It should shrink towards 0 |
| `Mean error` | The average mistake on the test data, in °C |
| `Worst error` | The biggest single mistake on the test data, in °C |
| `Reloaded model gives the same output: True` | The saved file works |

## 3. What is the difference between a PyTorch network and a PhysicsNeMo model?

**For a simple network like this one, there is almost no difference.** PhysicsNeMo is built on PyTorch,
and `FullyConnected` is made of normal PyTorch layers.

The same network, written both ways:

```python
# PyTorch
model = torch.nn.Sequential(
    torch.nn.Linear(2, 64), torch.nn.SiLU(),
    torch.nn.Linear(64, 64), torch.nn.SiLU(),
    torch.nn.Linear(64, 64), torch.nn.SiLU(),
    torch.nn.Linear(64, 1),
)

# PhysicsNeMo
model = FullyConnected(in_features=2, layer_size=64, out_features=1, num_layers=3)
```

Tested with PhysicsNeMo 2.3.0: both have 8,577 weights, and with the same weights they give the same
answers.

**Using PhysicsNeMo does not make a model know physics.** The Task 02 model learns only from data. A
model becomes physics-informed when an equation is added to its loss. See
[Physics-informed training](../task-00-introduction/physics-informed-training.md).

### So what does PhysicsNeMo add?

| Need | Plain PyTorch | PhysicsNeMo |
|---|---|---|
| Simple network | Write the layers | One line |
| Save and reload | Usually save the weights, then rebuild the same network in code | `.mdlus` stores the settings and weights together |
| Physics equation in the loss | Write the slopes and the error yourself | `PhysicsInformer` helps |
| Maps and 3D shapes | Build or find the model yourself | Ready-made models such as FNO and MeshGraphNet |

**Everyday version:** PyTorch is a box of parts. PhysicsNeMo is a workshop built with those parts, with
some machines for physics already assembled.

### Which one should I use?

- **A few numbers in and out, with no equation:** plain PyTorch is enough.
- **An equation, a map or a 3D shape:** PhysicsNeMo saves a lot of work.

Task 02 uses PhysicsNeMo on an easy problem to learn the tools before the harder ones.

## Remember

- PhysicsNeMo **uses** PyTorch. It does not replace it.
- The training loop, optimiser and GPU code in Task 02 are all PyTorch.
- The physics comes from the **loss, the data or the design**, not from the library's name.
