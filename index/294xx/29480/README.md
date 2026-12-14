# 29480: `ask` raises incorrect result for Mul 0 with irrational/imaginary numbers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29480](https://github.com/sympy/sympy/issues/29480) |
| **State** | open |
| **Labels** | `Wrong Result`, `assumptions` |
| **Opened** | 2026-03-21 |
| **Updated** | 2026-03-23 |

## Body

```python
from sympy import *
n = Symbol('n')

print(ask(Q.real(n * pi), Q.zero(n))) # True: Correct Behaviour
print(ask(Q.real(n * I), Q.zero(n))) # False: Wrong Behaviour
print(ask(Q.imaginary(n * I), Q.zero(n))) # True: Correct Behvaiour (SymPy considers 0 to be both real and imaginary)
print(ask(Q.integer(n * pi), Q.zero(n))) # False: Wrong Behaviour
```

`ask` doesn't raise the correct result when numbers are multiplied by 0, it seems to skip over this edge case.

Code Tested on:
Py version: Python 3.13.5
OS: Ubuntu 24.04.3
Version of sympy: Master branch of sympy (1.15.0.dev0)
