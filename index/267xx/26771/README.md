# 26771: Result of `lambdify()` an expression containing `binomial` not properly parenthesized

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26771](https://github.com/sympy/sympy/issues/26771) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-07-05 |
| **Updated** | 2024-07-24 |

## Body

I am using Python 3.11.9 and SymPy 1.12.1.

Running the following code
```python3
from sympy import *
import inspect

n, m = symbols("n m")
f = lambdify([n, m], n / binomial(m, n), modules=["numpy"])
print(inspect.getsource(f))
```
prints
```python3
def _lambdifygenerated(n, m):
    return n/gamma(m + 1)/(gamma(n + 1)*gamma(m - n + 1))
```
while the correct expression should be something like `n/(gamma(m + 1)/(gamma(n + 1)*gamma(m - n + 1)))` (note the parenthesis for the denominator).

Also note that `lambdify([n, m], 1 / binomial(m, n), modules=["numpy"])` results in `gamma(m + 1)/(gamma(n + 1)*gamma(m - n + 1))**(-1.0)`, while `lambdify([n, m], n / (2 * binomial(m, n)), modules=["numpy"])` results in `(1/2)*n/gamma(m + 1)/(gamma(n + 1)*gamma(m - n + 1))`.
