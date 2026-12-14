# 29268: solve_triangulated crashes with ValueError on positive-dimensional systems [DeepTest]

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29268](https://github.com/sympy/sympy/issues/29268) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-02-27 |
| **Updated** | 2026-02-27 |

## Body

`solve_triangulated` raises a `ValueError: min() iterable argument is empty` when given a polynomial system with infinitely many solutions. A cleaner option is to raise a `NotImplementedError`.

## Reproduce

```python
from sympy import symbols, solve_triangulated
x, y = symbols('x y')
solve_triangulated([x*y, y**2 - y], x, y)
```

## Traceback

```
File "sympy/solvers/polysys.py", line 462, in solve_triangulated
    p = min(H, key=lambda h: h.degree())
ValueError: min() iterable argument is empty
```

## Suggested fix

1. Guard against empty `H` at line 462:

```python
if not H:
    raise NotImplementedError(
        "solve_triangulated only supports zero-dimensional systems "
        "(finitely many solutions)")
```

2. Document the zero-dimensional requirement in the docstring.

## Version

SymPy 1.14.0, Python 3.13
