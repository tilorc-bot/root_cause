# 31711: solve drops an inconsistent equation that has a symbolic denominator

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31711](https://github.com/sympy/sympy/issues/31711) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-12-11 |
| **Updated** | 2026-12-12 |

## Body

```python
from sympy import solve, sin, cos
from sympy.abc import c, x

solve([x, 1/(c + 1) + c/(c + 1)], x)  # {x: 0}, expected []
```

I noticed that `solve` gives an unexpected result for this system. It returns `{x: 0}`, even though there should be no solution.
The second equation actually simplifies to `1` (where it's defined), so the system is inconsistent.
Interestingly, this works as expected if I write the equation using trigonometric functions:

```python
solve([x, sin(c)**2 + cos(c)**2], x)  # []
```

So it seems to be related specifically to equations with symbolic denominators.
I looked into `solvers.py` (around line 1099), and it seems that `solve` drops equations that don't contain the solve variable unless `is_constant()` returns `True`.
In this case, `is_constant()` returns `None` because of the denominator involving `c + 1`. Since `None` is treated like `False`, the equation gets dropped instead of being checked.
Would it make sense to keep equations when `is_constant()` returns `None`, allowing the empty-symbols check added in #30886 to handle them? Or would checking with `simplify` be a better approach?
Related: #25849, #25857
I'd be happy to work on a fix for this.
Tested on current master (`c6bdc7b415`).
