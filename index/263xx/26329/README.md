# 26329: simplify is not able to cancel exponentials that would result in a simpler expression:

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26329](https://github.com/sympy/sympy/issues/26329) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2024-03-08 |
| **Updated** | 2024-03-14 |

## Body

```
# Example:
from sympy import *
t, k01, k11 = symbols('t k01 k11', real=True)
myexp = (exp(k01*t) - exp(k11*t))*exp(-t*(k01 + k11))/(k01 - k11)

# simplify does nothing:
myexp2 = print(simplify(myexp))
(exp(k01*t) - exp(k11*t))*exp(-t*(k01 + k11))/(k01 - k11)

# removing denominator, simplifying, and then putting back does simplify:
myexp3 = print(simplify(myexp*(k01 - k11))/(k01 - k11))
(exp(-k11*t) - exp(-k01*t))/(k01 - k11)
```
