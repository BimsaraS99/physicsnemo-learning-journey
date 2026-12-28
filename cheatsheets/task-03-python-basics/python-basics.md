# Python basics cheat sheet

The Python needed for the [Task 03 equipment log](../../tasks/task-03-python-basics/LESSON.md). The
examples use vibration readings in mm/s, and the limits are made up.

## 1. What is a variable?

A name for a value. The value has a **type**:

```python
machine = "motor-01"    # text (str)
vibration = 4.2         # decimal number (float)
alarms = 0              # whole number (int)
running = True          # yes or no (bool)

alarms += 1             # add 1, so alarms is now 1
```

## 2. Why is a number from a file text?

Everything read from a CSV file is text. Python cannot compare text with a number, so convert it first:

```python
text = "4.2"
number = float(text)
print(number > 4.0)     # True
```

`float("")` gives an error, so check for an empty value before converting.

## 3. What is the difference between a list and a dictionary?

| | List `[ ]` | Dictionary `{ }` |
|---|---|---|
| Holds | Values in order | Names with values |
| Find a value by | Position, starting at 0 | Name, called a **key** |
| Good for | All readings | The limit of each machine |

```python
readings = [2.1, 3.5]
readings.append(5.0)            # add to the end
print(readings[0])              # 2.1

limits = {"motor-01": 4.5, "pump-01": 7.1}
print(limits["pump-01"])        # 7.1
limits["fan-01"] = 2.8          # add a new name
print("fan-01" in limits)       # True
```

One line of a CSV file can become a dictionary: `{"machine": "motor-01", "vibration": "4.2"}`.

## 4. How do `if` and `for` work?

`for` repeats steps for each item. `if` chooses what to do:

```python
for value in readings:
    if value > 4.5:
        print(value, "too high")
    else:
        print(value, "ok")
```

| Sign | Meaning |
|---|---|
| `>` | Above |
| `>=` | Above or equal |
| `==` | Equal. One `=` saves a value, two `==` compare |
| `not in` | The name is not there |

The spaces at the start of a line show what is inside the loop or the `if`.

## 5. What is a function?

Steps with a name. You give it inputs, and `return` gives the answer back:

```python
def is_vibrating_too_much(value, limit):
    return value > limit


print(is_vibrating_too_much(5.0, 4.5))    # True
```

## 6. How do I find the biggest value?

Remember the biggest one so far, and replace it when a bigger one appears:

```python
biggest = readings[0]
for value in readings:
    if value > biggest:
        biggest = value
print(biggest)                  # 5.0
```

## 7. Is the equipment log AI, or a rule-based system?

**It is rule-based.** A person wrote the rule "above the limit means alarm", and nothing is learned from data.

| | Rule-based (Task 03) | Data-driven AI (Task 02) | Physics-informed AI (later) |
|---|---|---|---|
| Knowledge comes from | A person | Examples | A physics equation, often with some data |
| Strength | Simple, easy to explain | Finds patterns that are hard to write as rules | Can work with less data |
| Weakness | Knows only its rules | Can be wrong outside its training range | Harder to build, needs the right equation |

The two can work together. A model predicts the expected temperature, and a rule decides what to do:

```text
Model predicts 75 °C  ->  sensor reads 88 °C  ->  rule: more than 10 °C apart, create a work order
```
