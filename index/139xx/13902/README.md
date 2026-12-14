# 13902: A strange-looking binomial sum is evaluated incorrectly. 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13902](https://github.com/sympy/sympy/issues/13902) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2018-01-12 |
| **Updated** | 2019-02-27 |

## Body

```
>>> from sympy import *
>>> k, n = symbols('k n', integer=True, positive=True)
>>> Sum(binomial(2, k)*k**2, (k, 1, n)).doit()
-(n + 1)**2*binomial(2, n + 1) + 2
```
The result is wrong: when n is 1, it evaluates to -2 while the actual sum is 2. 

I recognize it's weird to have `binomial(2, k)` but still, it is meaningful and the result is wrong.
