# 28571: `is_monotonic` misclassifies monotonic functions with stationary points

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28571](https://github.com/sympy/sympy/issues/28571) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-11-09 |
| **Updated** | 2025-11-10 |

## Body

## Description
`is_monotonic` should return `True` for functions that are monotonic over the given interval, even if their derivative vanishes at isolated points. Currently, it returns `False` whenever the derivative has a zero inside the interval, misclassifying functions like `x**3`, which is strictly increasing on the entire real line.

```python
from sympy import symbols, Interval, is_increasing, is_monotonic

x = symbols('x')
interval = Interval(-10, 10)

print(is_increasing(x**3, interval))
print(is_monotonic(x**3, interval))
```

```python
True
False
```

I think both checks should return True. A stationary point at `x=0` does not break monotonicity for `x**3`, so `is_monotonic(x**3, interval)`should not rely solely on derivative roots.

## Sympy versions tested on:
1.14.0

## Operating systems tested on:
Linux
