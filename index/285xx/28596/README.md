# 28596: Indefinite integral `1/(a+x²)` is calculated incorrectly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28596](https://github.com/sympy/sympy/issues/28596) |
| **State** | open |
| **Labels** | `integrals`, `polys` |
| **Opened** | 2025-11-13 |
| **Updated** | 2025-11-17 |

## Body

Test case
```python
from sympy import *
a,x = symbols('a x', real=True)

print(integrate(1/(a  + x**2), x))
```

Result depends on sympy's version:

- 14.0: `0`
- 13.3: `-sqrt(-1/a)*log(-a*sqrt(-1/a) + x)/2 + sqrt(-1/a)*log(a*sqrt(-1/a) + x)/2` which is correct when `a<0`. 

If `a` is replaced with number integral evaluates correctly.

Form of integral depends sign of `a` or more generally on sign of discriminant of quadratic function in denominator. It seems this isn't taken into account
