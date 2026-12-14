# 21341: Issues with continued fraction for real roots of cubic polynomials

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21341](https://github.com/sympy/sympy/issues/21341) |
| **State** | open |
| **Labels** | `ntheory` |
| **Opened** | 2021-04-17 |
| **Updated** | 2021-04-20 |

## Body

I have found an error `PrecisionExhausted` while trying to compute the continued fraction for Casus irreducible example in https://en.wikipedia.org/wiki/Casus_irreducibilis
For second or third roots of the polynomial (Which also should be real), it gives hanging result

```python3
from sympy import *

x = Symbol('x')
roots = roots(2*x**3 - 9*x**2 - 6*x + 3, x)
roots = list(roots.keys())
iterator = continued_fraction_iterator(roots[0])
print(next(iterator))
print(next(iterator))
print(next(iterator))
```
