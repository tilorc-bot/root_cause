# 23102: sympy.Sum yields wrong value for geometric series

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23102](https://github.com/sympy/sympy/issues/23102) |
| **State** | open |
| **Labels** | `concrete`, `core.evalf`, `floats` |
| **Opened** | 2022-02-18 |
| **Updated** | 2022-02-18 |

## Body

Calling .evalf() on a Sum for the geometric series yields 1, even though the correct value would be 1/(1-r). Curiously, summation yields the correct result.

Example for r = 0.1:

```
from sympy import Sum, symbols, oo

n = symbols('n')
print(Sum(0.1**n, (n, 0, oo)).evalf())  # yields 1.0 (not correct)
print(summation(0.1**n, (n, 0, oo))) # yields 10/9 (correct)
```

sympy 1.9
Python 3.8
