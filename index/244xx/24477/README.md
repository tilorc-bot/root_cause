# 24477: Expand before integrate gives different results with big O

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24477](https://github.com/sympy/sympy/issues/24477) |
| **State** | open |
| **Labels** | `integrals`, `series` |
| **Opened** | 2023-01-07 |
| **Updated** | 2024-02-03 |

## Body

I observed a weird result when I `expand` or not an expression before using `integrate`. 
Maybe this has to do with big O and/or trigonometric expressions, but I am not sure as I could not find any similar result without the big O. 

Here is the code:
```python
from sympy import *

r = Symbol('r', positive=True)
theta = Symbol('theta')

expr1 = r * sin(theta) + O(r**4)
expr2 = r * expr1
expr3 = expand(expr2)

print(integrate(expr1, (theta, 0, 2*pi))) # -> O(r**4) (OK)
print(integrate(expr2, (theta, 0, 2*pi))) # -> 0       (wrong! should be O(r**5) as below)
print(integrate(expr3, (theta, 0, 2*pi))) # -> O(r**5) (OK)
```
Here `expr2` and `expr3` are the same expression, but one is expanded while the other is not. 
However their integration gives a different result.

I could not find any clue in the documentation of SymPy about big O notation and integration, is it working well?


