# Notebook cheat sheet

How to use Jupyter notebooks (`.ipynb`) in VS Code with WSL. Used in the
[Tasks 13 and 14 lesson](../../tasks/task-13-to-14-pytorch/LESSON.md).

## 1. What is the difference between .py and .ipynb?

| | `.py` script | `.ipynb` notebook |
|---|---|---|
| Runs | The whole file | One cell at a time |
| Plots | Saved to a file | Shown under the code |
| Good for | Tools and long training runs | Learning, experiments and explaining results |
| On GitHub | Shows the code | Shows the code, text and plots |

## 2. How do I set it up in WSL?

Do this once. Install the notebook package in the environment:

```bash
source ~/venvs/physicsnemo/bin/activate
```

```bash
uv pip install ipykernel
```

Give the environment a name that VS Code can show:

```bash
python -m ipykernel install --user --name physicsnemo --display-name PhysicsNeMo
```

VS Code also needs the **Jupyter** extension, installed in WSL.

VS Code may not find an environment in `~/venvs` by itself. If so, create `.vscode/settings.json` in the repo
folder, with your own user name in the path:

```json
{
  "python.defaultInterpreterPath": "/home/YOUR_NAME/venvs/physicsnemo/bin/python"
}
```

## 3. How do I run one?

1. Open the repo folder in VS Code **through WSL**. The bottom left corner must say `WSL: Ubuntu-24.04`.
2. Open the notebook.
3. Click the kernel name at the top right, then **Select Another Kernel**, **Python Environments**, and
   **physicsnemo**. If it is missing, click the refresh button at the top of the list.

The **kernel** is the Python that runs the cells. It remembers your variables between cells.

| I want to | Do this |
|---|---|
| Run a cell | Shift+Enter |
| Run everything | **Run All** |
| Forget all variables | **Restart** |

## 4. Why does my notebook give a strange result?

Usually because the cells ran in the wrong order, or an old variable is still in memory. Click **Restart**, then
**Run All**. Do this before every push too, so the saved results match the code.

## 5. How do I know the kernel is correct?

The top right of the notebook must include the name **physicsnemo**. If it says only **Python 3.12.3**, that is Ubuntu's own
Python, which has no PyTorch. The version number can be the same, so check the path in a cell:

```python
import sys
print(sys.executable)
```

The path must contain `venvs/physicsnemo`. The terminal and the notebook choose their Python separately, so
`(physicsnemo)` in the terminal does not mean that the notebook is correct.
