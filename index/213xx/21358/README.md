# 21358: Sympy series skips fractional powers if an undefined function is used

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21358](https://github.com/sympy/sympy/issues/21358) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2021-04-20 |
| **Updated** | 2022-01-10 |

## Body

Python 3.9.0
Sympy 1.7.1

```
import sympy as sp
from sympy import exp, pi
w = sp.Symbol('w')
F = sp.Function('F')
sp.series(F(exp(w**(1/pi))), w, 0, n=1)
```

It returns
F(1) + O(w)
skipping the intermediate powers of `w`.

Moreover, with two terms it returns NotImplementedError and without the outer function F it returns a correct result (but these are just details).

Cheers

