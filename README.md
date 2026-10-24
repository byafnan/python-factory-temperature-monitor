# Factory temperature monitor

[![tests](https://github.com/afnanamirruddin/python-factory-temperature-monitor/actions/workflows/tests.yml/badge.svg)](https://github.com/afnanamirruddin/python-factory-temperature-monitor/actions/workflows/tests.yml)
[![Open factory_temperature_monitor.ipynb in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/afnanamirruddin/python-factory-temperature-monitor/blob/main/factory_temperature_monitor.ipynb)

A small monitoring loop for a factory floor. The operator enters a production line, then the temperature of its three machines. Low readings are skipped with `continue`, a critical reading stops that line with `break`, and the whole program runs until the operator enters -1.

## Rules

| Reading | Action |
|---|---|
| below 20 | ignored (`continue`) |
| 20 to 90 | *Temperature recorded: n* |
| above 90 | *Critical temperature detected! Stop checking this production line.* and skip the line's other machines (`break`) |
| line number -1 | *Monitoring system stopped.* |

## Sample run

```text
Enter production line number (-1 to stop): 1
Enter temperature for machine 1: 18
Enter temperature for machine 2: 45
Temperature recorded: 45
Enter temperature for machine 3: 50
Temperature recorded: 50
Enter production line number (-1 to stop): 2
Enter temperature for machine 1: 60
Temperature recorded: 60
Enter temperature for machine 2: 95
Critical temperature detected! Stop checking this production line.
Enter production line number (-1 to stop): -1
Monitoring system stopped.
```

## Design

```mermaid
flowchart TD
    A[Read line number] --> B{-1?}
    B -- yes --> Z[Monitoring system stopped]
    B -- no --> C[machine = 1..3]
    C --> D[Read temperature]
    D --> E{below 20?}
    E -- yes --> C
    E -- no --> F{above 90?}
    F -- yes --> G[Critical message] --> A
    F -- no --> H[Temperature recorded] --> C
    C -- done --> A
```

## Test cases

| ID | Input | Expected |
|---|---|---|
| FM-01 | line 1: 18, 45, 50 | 18 ignored; 45 and 50 recorded |
| FM-02 | line 2: 60, 95 | 60 recorded, critical message, no prompt for machine 3 |
| FM-03 | 20 and 90 | both recorded (edges) |
| FM-04 | 19 and 91 | 19 ignored; 91 critical |
| FM-05 | -1 first | only *Monitoring system stopped.* |

## Limitations

- Non-numeric input raises `ValueError`.
- Readings are printed, not stored or averaged.

## Run it

**In the browser:** click the Colab badge above, then run the code cell and answer the prompts.

**On your computer** (Python 3.8 or later):

```bash
pip install notebook
jupyter notebook factory_temperature_monitor.ipynb
```

Open `factory_temperature_monitor.ipynb`, run the code cell and type your answers when asked.

## Tests

The tests run each notebook's code with scripted keyboard input and check what it prints.

```bash
pip install -r requirements-dev.txt
pytest -q
```

GitHub Actions runs the same tests on every push.

## License

© Afnan Amirruddin. All rights reserved. Shared for viewing and learning.
