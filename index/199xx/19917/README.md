# 19917: Simplify behaves worse on sinh / cosh on sympy master

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19917](https://github.com/sympy/sympy/issues/19917) |
| **State** | open |
| **Labels** | `regression`, `simplify` |
| **Opened** | 2020-08-07 |
| **Updated** | 2020-11-19 |

## Body

For the following code:
```python
from sympy import *
alpha, t, x = symbols("alpha t x")
y = (t*sinh(alpha/2)**2 + t*cosh(alpha/2)**2 - 2*x*sinh(alpha/2)*cosh(alpha/2)).simplify()
```
on sympy master `y` (edit: and f7318dbfef2bf61e5ed8bc55f3e374880ec6ea67 onwards) gives
```python
2*t*sinh(alpha/2)**2 + t - x*sinh(alpha)
```
but in sympy 1.6.1 this gives
```python
t*cosh(alpha) - x*sinh(alpha)
```

The latter is clearly simpler
