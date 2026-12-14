# 12763: Vector module: make sure all elements in the expression tree are SymPy objects.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12763](https://github.com/sympy/sympy/issues/12763) |
| **State** | open |
| **Labels** | `vector` |
| **Opened** | 2017-06-17 |
| **Updated** | 2019-03-07 |

## Body

There are instances where `.has(...)` raises exceptions, this should never happen. Apparently Python integers are passed to the expression tree without being converted to SymPy integers.
