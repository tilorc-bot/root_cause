# 30008: wrong result: `polytope_integrate`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30008](https://github.com/sympy/sympy/issues/30008) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-07-02 |
| **Updated** | 2026-10-28 |

## Body

sympy commit hash: c0a595d78fb2a2c4b0dfa7f2ee720fde84918c6c

---

```python
from sympy.integrals.intpoly import *

cube = [
    [
        (0, 0, 0),
        (0, 0, 5),
        (0, 5, 0),
        (0, 5, 5),
        (5, 0, 0),
        (5, 0, 5),
        (5, 5, 0),
        (5, 5, 5),
    ],
    [2, 6, 7, 3],
    [3, 7, 5, 1],
    [7, 6, 4, 5],
    [1, 5, 4, 0],
    [3, 1, 0, 2],
    [0, 4, 6, 2],
]

print(polytope_integrate(cube, x**2 + y**2 + z**2 + x * y + y * z + x * z))
```

output:

```python
-21875/4
```

---

Expected:

```python
21875/4
```
