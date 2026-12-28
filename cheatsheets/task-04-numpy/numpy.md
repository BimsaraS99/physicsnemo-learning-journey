# NumPy cheat sheet

Working with many numbers at once. Used in the [Task 04 lesson](../../tasks/task-04-numpy/LESSON.md).

## Common commands

| I want to | Code |
|---|---|
| Make an array | `np.array([1.0, 2.0])` |
| Read a CSV of numbers | `np.genfromtxt(path, delimiter=",", skip_header=1)` |
| See the size | `a.shape` |
| Take one column | `a[:, 1]` |
| Average, highest | `np.mean(a)`, `np.max(a)` |
| Position of the highest | `np.argmax(a)` |
| Count matches | `np.sum(a > 90)` |
| Positions of matches | `np.where(a > 90)[0]` |
| Rearrange | `a.reshape(24, 60)` |
| One average per row | `a.mean(axis=1)` |

## What does vectorised mean?

One line works on the whole array, with no loop: `a - 25` subtracts 25 from every value.

## What is `nan`?

A missing number. One `nan` makes a normal average `nan` too. Use `np.nanmean`, `np.nanmax` and
`np.nanargmax` to skip missing values.

## What do shape and axis mean?

Shape `(24, 60)` means 24 rows and 60 columns. `axis=1` works along each row, and `axis=0` works down
each column.

`reshape` only checks that the count matches. It cannot tell you if the arrangement makes sense.
