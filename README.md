# BMI Fitness Tracker
**Introduction to Programming 2 — Final Project**

A command-line BMI and weight tracking system built with Python. Users can register, log their weight, view BMI history, and track progress with an ASCII chart.

---

## How to Run

```bash
# Run the application
python main.py

# Run all unit tests
python -m unittest tests/test_tracker.py -v
```

---

## Project Architecture

```
bmi_fitness_tracker/
├── main.py                  ← Entry point, orchestrates all modules
├── requirements.txt
├── data/                    ← Auto-created at runtime
│   ├── users.json           ← User profiles (JSON)
│   └── entries.csv          ← Weight/BMI log (CSV)
├── models/
│   ├── __init__.py
│   ├── user.py              ← BaseProfile → User (inheritance)
│   └── entry.py             ← WeightEntry → BMIEntry (inheritance)
├── modules/
│   ├── __init__.py
│   ├── database.py          ← Member 1: File I/O (JSON + CSV)
│   ├── processor.py         ← Member 2: BMI logic, functional tools, iterator
│   └── ui.py                ← Member 3: CLI menus, input validation
└── tests/
    └── test_tracker.py      ← 20+ unit tests with unittest
```

---

## Class Hierarchy (Design Document)

```
BaseProfile          ← abstract-style base class
    └── User         ← inherits name/age, adds height/gender/entries

WeightEntry          ← stores weight + date
    └── BMIEntry     ← inherits WeightEntry, adds BMI calculation + category
```

**Association:** `User` HAS-A list of `WeightEntry` objects (one-to-many).
**Polymorphism:** Both `User` and `BaseProfile` define `get_info()`; `User` overrides it. Same for `BMIEntry.get_summary()` overriding `WeightEntry.get_summary()`.

---

## Requirements Coverage

| # | Requirement | Where |
|---|---|---|
| 1 | Control flow, while/for loops, CLI | `modules/ui.py`, `main.py` |
| 2 | Lists, dicts, sets, tuples; JSON + CSV | `models/`, `modules/database.py` |
| 3 | Core OOP (classes, encapsulation) | `models/user.py`, `models/entry.py` |
| 3 | Advanced OOP (inheritance, polymorphism, association) | `models/user.py` → `BaseProfile`, `entry.py` → `WeightEntry` |
| 4 | Functions, lambda, map, filter | `modules/processor.py` → `calculate_stats()` |
| 5 | Packages with `__init__.py`, modular imports | `models/__init__.py`, `modules/__init__.py` |
| 6 | 20+ unit tests with `unittest` | `tests/test_tracker.py` |
| 6 | Custom decorator `@log_action` | `modules/database.py` |
| 6 | Custom iterator `EntryIterator` + generator `bmi_history_generator` | `modules/processor.py` |
| 6 | Regex input validation | `modules/processor.py` → `validate_name()`, `validate_number()` |
| 7 | Design doc (this README), PEP8, docstrings, error handling | All files |

---

## Individual Contributions

| Member | Module | Responsibility |
|---|---|---|
| Member 1 | `modules/database.py` | File I/O: JSON save/load, CSV append/read, `@log_action` decorator |
| Member 2 | `modules/processor.py` | BMI calculation, stats, lambda/map/filter, iterator, generator, regex |
| Member 3 | `modules/ui.py` | CLI menus, input collection, display, validation loops |

All members contributed to `models/` and `tests/` during integration.

---

## Key Concepts Demonstrated

- **Inheritance**: `User` extends `BaseProfile`; `BMIEntry` extends `WeightEntry`
- **Encapsulation**: Private (`__height_cm`) and protected (`_name`) attributes with `@property`
- **Polymorphism**: `get_info()` and `get_summary()` overridden in child classes
- **Association**: `User` manages a list of `BMIEntry` objects
- **Decorator**: `@log_action` wraps database methods to log operations
- **Iterator**: `EntryIterator` implements `__iter__` / `__next__`
- **Generator**: `bmi_history_generator` uses `yield`
- **Regex**: `re.compile()` for name and number validation
- **Functional**: `lambda`, `map()`, `filter()` in `calculate_stats()`
- **File I/O**: `json` module for profiles, `csv` module for entries, `os` for paths
