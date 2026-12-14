# 17612: evaluating euler(3, inf) and other specfun at infinity

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17612](https://github.com/sympy/sympy/issues/17612) |
| **State** | open |
| **Labels** | `floats` |
| **Opened** | 2019-09-11 |
| **Updated** | 2019-09-16 |

## Body

Before #16727, we had:
```py
>>> euler(3, float('inf'))
inf
```
Now (after #16727) we have 
```py
>>> euler(3, float('inf'))
nan
```
(note those are `float` inputs not `Float`).

Do we care?  Perhaps its not really a design goal but it is handy that SymPy functions generally behave like double-precision `import math` functions (e.g., lambdify falls back on them when there are no `math` function).  This generally happens because of mpmath.  When we sidestep mpmath, we sometimes lose that behaviour.

