# 23028: solveset reals ambiguity

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23028](https://github.com/sympy/sympy/issues/23028) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2022-02-06 |
| **Updated** | 2026-08-05 |

## Body

```py
>>> from sympy import *
>>> x=Symbol('x')
>>> solveset(sqrt(x)-I, domain=S.Complexes)
{-1}
>>> solveset(sqrt(x)-I, domain=S.Reals)
EmptySet
```
It seems if domain is S.Reals, intermediate expression must also be real.
If this example looks wierd as `I` is present when we want real root, here is another example:
```py
>>> eq = 2*x**(1/S(3))-1-sqrt(3)*sqrt(x)
>>> solveset(eq, domain=S.Complexes)
ConditionSet(x, Eq(2*x**(1/3) - sqrt(3)*sqrt(x) - 1, 0), {(sqrt(3)/2 - I/2)**6, (sqrt(3)/2 + I/2)**6})
>>> solveset(eq, domain=S.Reals)
EmptySet
>>> eq.subs(x, -1).evalf()
0.e-125 + 0.e-125*I
```
This logic makes sense, but there's a test case that is contrary to it:
https://github.com/sympy/sympy/blob/3b96442d2d72d3fe3243788372898898bad72280/sympy/solvers/tests/test_solveset.py#L454-L455
How to make it consistent?
