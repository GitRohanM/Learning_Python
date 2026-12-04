# Dataclasses & Type Hints

---

## 1. Type Hints

Type hints let you annotate the expected data types of variables, function parameters, and return values.

> **Important:** Python does **not** enforce type hints at runtime. They exist for code readability, better IDE autocomplete, and static type checkers (like `mypy` or `pyright`).

### Variables & Functions
```python
name: str = "Rohan"
age: int = 24
marks: float = 94.5
is_passed: bool = True

def add(a: int, b: int) -> int:
    return a + b

def log_message(msg: str) -> None:  # Use `None` when a function returns nothing
    print(msg)
```

### Built-in Collections (Python 3.9+)
```python
scores: list[int] = [98, 97, 88]
prices: dict[str, int] = {"tea": 20, "coffee": 50}
unique_ids: set[int] = {101, 102, 103}
student_pair: tuple[str, int] = ("Rohan", 82)   # Fixed length & types
many_nums: tuple[int, ...] = (1, 2, 3, 4)       # Variable length of ints
```

### Union & Optional Types (Python 3.10+)
Use `|` to allow multiple types (older Python uses `Union` and `Optional` from `typing`):
```python
def find_score(name: str) -> int | None:   # Returns int or None (same as Optional[int])
    scores = {"Rohan": 82, "Sid": 67}
    return scores.get(name)

user_id: int | str = "USR-101"             # Can be either int or str
```

### Other Common Hints (`from typing import ...`)
- `Any` — disables type checking for a value (`data: Any`).
- `Callable[[int, int], int]` — a function taking `(int, int)` and returning `int`.

---

## 2. Dataclasses (`@dataclass`)

A **dataclass** is a clean way to create classes whose main job is storing data, without writing repetitive boilerplate code.

Using `@dataclass` from the built-in `dataclasses` module automatically generates:
- `__init__` (constructor)
- `__repr__` (readable string output when printed)
- `__eq__` (compares objects by their field values using `==`)

> **Note:** Dataclass fields **must** have type hints — that is how `@dataclass` knows which attributes belong to the class.

### Normal Class vs `@dataclass`
```python
from dataclasses import dataclass

@dataclass
class Student:
    name: str
    marks: int
    passed: bool = True   # Default values must come after required fields

s1 = Student("Rohan", 82)
s2 = Student("Rohan", 82)

print(s1)        # Student(name='Rohan', marks=82, passed=True)
print(s1 == s2)  # True (compared by value)
```

### Mutable Defaults (`field(default_factory=...)`)
Never assign a mutable object like `[]` or `{}` directly as a default — use `field(default_factory=...)` so each instance gets its own fresh copy:
```python
from dataclasses import dataclass, field

@dataclass
class Profile:
    name: str
    skills: list[str] = field(default_factory=list)
```

### Useful `@dataclass` Options
| Option | Effect |
| --- | --- |
| `@dataclass(frozen=True)` | Makes instances **immutable** (read-only, raises error on modification). |
| `@dataclass(order=True)` | Auto-generates `<`, `<=`, `>`, `>=` (compares fields in definition order). |
| `@dataclass(slots=True)` | Uses less memory and prevents adding unexpected attributes dynamically. |

### Post-Init Validation / Derived Fields (`__post_init__`)
`__post_init__` runs automatically right after the generated `__init__`:
```python
from dataclasses import dataclass

@dataclass
class Student:
    name: str
    marks: int

    def __post_init__(self) -> None:
        if not 0 <= self.marks <= 100:
            raise ValueError("Marks must be between 0 and 100")
```

### Converting to Dict or Tuple
```python
from dataclasses import asdict, astuple

s = Student("Rohan", 82)
asdict(s)   # {'name': 'Rohan', 'marks': 82}
astuple(s)  # ('Rohan', 82)
```

---

## Quick Cheat Sheet
- `x: int = 10` — variable type hint
- `def f(x: int) -> str:` — function parameter & return hint
- `list[str]`, `dict[str, int]` — typed collections
- `int | None` — optional value (`int` or `None`)
- `@dataclass` — auto-generates `__init__`, `__repr__`, `__eq__`
- `field(default_factory=list)` — safe default for mutable fields
- `frozen=True` — immutable dataclass
- `__post_init__` — custom logic/validation after `__init__`
