# 27359: Wrong result when simplifying summation with Kronecker delta and Piecewise

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27359](https://github.com/sympy/sympy/issues/27359) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `simplify` |
| **Opened** | 2024-12-10 |
| **Updated** | 2024-12-12 |

## Body

```python
from sympy.abc import i, j, n
from sympy import *

x = IndexedBase('x')
U = -Sum(Piecewise((KroneckerDelta(i, j, (1, n)), x[i] > 0), (0, True)), (i, 1, n))
print(simplify(U))
# Output: Piecewise((-1, x[i] > 0), (0, True))
# Which is wrong because i should not be a free variable here
# because it wasn't a free variable in the input.
# answer should be Piecewise((-1, x[j] > 0), (0, True))

# Another example without the minus sign in front of the Sum
# need to invoke piecewise_fold and doit in this case
U1 = Sum(Piecewise((KroneckerDelta(i, j, (1, n)), x[i] > 0), (0, True)), (i, 1, n))
print(simplify(piecewise_fold(U1)).doit())
# Output: Piecewise((1, x[i] > 0), (0, True))
# (wrong for the same reason as before)
```
The problem seems to be related to piecewise_fold because `piecewise_fold(U1)` already gives wrong output: `Piecewise((Sum(KroneckerDelta(i, j, (1, n)), (i, 1, n)), x[i] > 0), (Sum(0, (i, 1, n)), True))`.

I think piecewise_fold shouldn't do anything at all in this case. There's no way for piecewise_fold to "know" that the condition should really be `x[j] > 0` - replacing i with j should be the result of interaction between the KroneckerDelta and the Sum and should only  happen when the Sum gets eliminated. And `x[i] > 0` is wrong. So there's nothing correct for piecewise_fold to do but leave it alone.
