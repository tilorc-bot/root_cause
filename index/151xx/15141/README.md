# 15141: Incorrect result with rref()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15141](https://github.com/sympy/sympy/issues/15141) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2018-08-24 |
| **Updated** | 2019-10-16 |

## Body

While tracing down the issue #15118, #15125, I had found another issue from rref.
```
from sympy import *

q = symbols("q", positive = True)
m = Matrix([
[-2*cosh(q/3),      exp(-q),            1],
[      exp(q), -2*cosh(q/3),            1],
[           1,            1, -2*cosh(q/3)]])
m.rref()
```
```
(Matrix([
 [1, 0, 0],
 [0, 1, 0],
 [0, 0, 1]]), (0, 1, 2))
```

While the result from Mathematica is
```
$Assumptions = q>0;
RowReduce[
{
{-2*Cosh[q/3], Exp[-q],1},
{Exp[q], -2*Cosh[q/3], 1},
{1, 1, -2*Cosh[q/3]}
}
]//FullSimplify
```
```
{{1, 0, -E^(-q/3)}, {0, 1, -E^(q/3)}, {0, 0, 0}}
```

I think there are some fundamental issue from the algorithm, that it fails to detect some complex formula like below
```
(-exp(q) - 2*cosh(q/3))*(-2*cosh(q/3) - exp(-q)) - (4*cosh(q/3)**2 - 1)**2
```
that it is zero, some weird cross canceling occurs after recognizing it as a pivot rather than zero, and then the row multiplied with these kinds of formula gets broken.

See Also
--------
#15322, #13087, #10279, #10120, #9060, #7567, #4227
