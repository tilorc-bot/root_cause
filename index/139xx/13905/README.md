# 13905: Improvement of inequalities in solveset

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13905](https://github.com/sympy/sympy/issues/13905) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2018-01-12 |
| **Updated** | 2021-08-21 |

## Body

For time being, solveset gives following error if we try it for inequalities without passing its domain as `S.Reals` (for example: on `solveset(x<2,x)`) : 
### inequalities in the complex domain are not supported. Try the real domain by setting domain=S.Reals
This gives `open(-oo,2)` if we explicitly make `domain=S.Reals`
But as all real numbers are a proper subset of complex numbers, therefore it should give the above result even for a complex domain.

