# 29144: `ask` returns None for `Q.nonzero(exp(x))` given `Q.real(x)`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29144](https://github.com/sympy/sympy/issues/29144) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2026-02-12 |
| **Updated** | 2026-02-17 |

## Body

`ask` fails to answer this query:

```python
from sympy import *
from sympy.abc import x

print(ask(Q.nonzero(exp(x)), Q.real(x))) # Prints None, Expected Output -> True
```

But it is able to answer queries like:

```python
from sympy import *
from sympy.abc import x , y

print(ask(Q.nonzero(Pow(x, y)), Q.positive(x) & Q.real(y))) # Prints True
print(ask(Q.positive(exp(x)), Q.real(x)))                   # Prints True
```

Code Tested on:
Py version: Python 3.13.5
OS: Ubuntu 24.04.3
Version of sympy: Master branch of sympy (1.15.0.dev0)
