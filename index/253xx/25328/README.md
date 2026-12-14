# 25328: Cannot match Piecewise with `replace`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25328](https://github.com/sympy/sympy/issues/25328) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2023-07-05 |
| **Updated** | 2023-07-05 |

## Body

Repro:
```python
 from sympy import Piecewise, Symbol, Wild

q0 = Symbol("q0")
expr = Piecewise((15 - q0, q0 > 7), (7 - q0, True))

def fn(a, b, c):
    return Piecewise((a, b), (c, True))

expr.replace(Piecewise((Wild("a"), Wild("b")), (Wild("c"), True)), fn)
```

cc @asmeurer 
