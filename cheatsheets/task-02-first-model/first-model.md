# First model cheat sheet

What happens when you train a small model, how PhysicsNeMo differs from plain PyTorch, and when a model
can be trusted. The full code is in the [Task 02 lesson](../../tasks/task-02-first-model/LESSON.md).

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

## 4. What did the experiments show?

Each experiment broke the model on purpose. The full results are in the
[Task 02 notes](../../tasks/task-02-first-model/notes.md).

| Experiment | Worst error | Lesson |
|---|---|---|
| Normal | 2.25 °C | Enough data and enough training |
| Only 20 samples | 9.29 °C | A low loss can hide a poor model |
| Only 201 steps | 16.91 °C | The model stopped before it finished learning |
| 180 minutes | About 27 °C, at 180 minutes | Do not trust a model outside its training range |

### Why can a low loss hide a poor model?

The loss is measured on the **training** data. With 20 samples the loss was still very small, but the
worst error on new data was about four times bigger than normal. The model fitted its few examples and
guessed badly in the gaps. This is why we test on unseen data.

### Why did the model fail after 60 minutes?

It only saw times from 0 to 60 minutes. For a cooling rate of 0.05:

| Time | Exact | Model |
|---|---|---|
| 60 minutes | 28.3 °C | 27.9 °C |
| 90 minutes | 25.7 °C | 25.8 °C |
| 120 minutes | 25.2 °C | 30.9 °C |
| 180 minutes | 25.0 °C | 52.5 °C |

The model learned the shape of the curve, not the rule behind it. It does not know that a motor cannot
heat itself up, and **it gives no warning** when it is wrong. Being right at 90 minutes was luck.

Adding the cooling equation to the loss can help, because the rule can also be checked at times where
there is no data.

### Why does this matter for maintenance?

A model trained only on normal operation may be wrong during a fault, which is when it is needed most.
Always check that a new reading is inside the range the model was trained on.

## Remember

- PhysicsNeMo **uses** PyTorch. It does not replace it.
- The training loop, optimiser and GPU code in Task 02 are all PyTorch.
- The physics comes from the **loss, the data or the design**, not from the library's name.
- A low training loss is not proof of a good model. Check the error on **unseen data**.
- Trust a model only **inside the range** it was trained on.
