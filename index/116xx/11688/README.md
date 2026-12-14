# 11688: SolveSet: solveset(x/y, y) == EmptySet()   -   Wrong Result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11688](https://github.com/sympy/sympy/issues/11688) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2016-10-01 |
| **Updated** | 2019-03-13 |

## Body

Hi again, other problem, this time solveset, (solve can't handle this), basically this:

```
>>> solveset(x/y, y)
EmptySet()
```

analyzing a little, case by case, we have basically two sets of solutions, first, when x is 0, y is UniversalSet() excluding 0, +oo, and -oo, with x every number except -oo and oo, the solution of y is +oo and -oo, if x and y go to +oo or -oo y is indeterminate, note, that its different to EmptySet, its like nan.

Excluding limit concept, its only the first solution, x is 0, and y is UniversalSet excluding 0.

Thx. Cya.

