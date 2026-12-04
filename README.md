# Arduino Sensor Logger

A small hardware-to-database pipeline that reads sensor readings, stores them, and answers simple questions about them. Built in stages as a Python practice project.

## What it does

- Counts how many readings there are
- Computes the average reading
- Finds the highest reading
- Counts how many readings are above a threshold
- Handles an empty list without crashing

## Project stages

| Stage | What it adds                                                    | Status      |
| ----- | --------------------------------------------------------------- | ----------- |
| 1     | Python stats functions + pytest tests                           | In progress |
| 2     | Real readings from an Arduino over serial                       | Not started |
| 3     | Store readings in a SQLite table                                | Not started |
| 4     | Turn the stats into a short plain-English summary with an LLM   | Not started |
| 5     | Show the summary on a display (terminal, web page, or XR panel) | Not started |

## Files

```
sensor.py        # the stats functions
test_sensor.py   # pytest unit tests
```

## Functions (`sensor.py`)

| Function                         | Returns                                                 | Empty list returns |
| -------------------------------- | ------------------------------------------------------- | ------------------ |
| `count_readings(values)`         | How many readings                                       | `0`                |
| `avg_readings(values)`           | The average reading                                     | `0`                |
| `highest(values)`                | The largest reading                                     | `None`             |
| `count_above(values, threshold)` | How many readings are strictly greater than `threshold` | `0`                |

The functions use loops and accumulators on purpose instead of the built-ins `len()`, `sum()`, and `max()`.

## Setup

Requires Python 3 and pytest.

```bash
pip install pytest
```

## Running the tests

From the project folder:

```bash
pytest
```

Each test checks a normal case and an edge case (empty list, one item, or a value equal to the threshold).

## Design rule

Code computes the facts; AI only phrases them. The stats in `sensor.py` are exact, free, and instant, so they stay as plain code. The later AI summary stage only rewords numbers this code has already calculated, which keeps the summary grounded and trustworthy.
