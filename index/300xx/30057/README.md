# 30057: `Abs` handler gives incorrect results when the argument is imaginary or infinite

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30057](https://github.com/sympy/sympy/issues/30057) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-07-12 |
| **Updated** | 2026-07-22 |

## Body

```python
from sympy import *
x = Symbol('x')

print(ask(Q.positive(Abs(x)), Q.imaginary(x)))  # False: Wrong Behaviour (|imaginary| > 0)
print(ask(Q.zero(Abs(x)), Q.imaginary(x)))      # True: Wrong Behaviour (|imaginary| is never 0)
print(ask(Q.extended_positive(Abs(x)), Q.infinite(x)))  # False: Wrong Behaviour (|oo| = oo > 0)
print(ask(Q.zero(Abs(x)), Q.infinite(x)))       # True: Wrong Behaviour (|oo| = oo, not 0)
```

Code Tested on:
Py version: Python 3.13.5
OS: Ubuntu 24.04.3
Version of sympy: Master branch of sympy (1.15.0.dev0)
