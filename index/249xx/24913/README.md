# 24913: series of expression with big-O ignore the big-O

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24913](https://github.com/sympy/sympy/issues/24913) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2023-03-15 |
| **Updated** | 2023-08-15 |

## Body

It seems that when an expression involves a big-O, then its series expansion does note take into account this big-O. 

The example below shows the expansion of `1/(1+x)` and `1/(1+x+O(x**n))` at point `0` and order `4`, which I believe should be different 
```python
from sympy import *

x = Symbol('x')

f = 1 / (1 - x)
g = 1 / (1 - x + O(x**2))

# Ok: 1 + x + x**2 + x**3 + x**4 + O(x**5)
print(series(f, x, 0, 4)) 

# Wrong: 1 + x + x**2 + x**3 + x**4 + O(x**5) 
# Expected: 1 + x + O(x**2)
print(series(g, x, 0, 4))

```
It seems that the `O(x**5)`  is ignored right?
