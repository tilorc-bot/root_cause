# 25123: Assumption of negative causes incorrect sign of hyperexpand with meijerg.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25123](https://github.com/sympy/sympy/issues/25123) |
| **State** | open |
| **Labels** | `integrals.meijerg` |
| **Opened** | 2023-05-10 |
| **Updated** | 2026-09-05 |

## Body

This was found by diving into issue #25052 ([this comment](https://github.com/sympy/sympy/issues/25052#issuecomment-1540886537)) where a positive integral gave negative results.  Here, assuming `x` is negative as opposed to real for `y` yields a different sign after calling `hyperexpand`.

```
import sympy as sp
x = sp.symbols('x', negative=True)
y = sp.symbols('y', real=True)
X, Y = [sp.meijerg(((-sp.S('1/2'),), (0, 0,sp. S('1/2'), 1)), ((-S('1/2'), 0, 0), ()), _x**(-2))
    for _x in (x, y)]
print(sp.hyperexpand(X))  # Incorrect?  (-2*x + sin(2*x))/sqrt(pi)
print(sp.hyperexpand(Y))  # Correct?  (2*y - sin(2*y))/sqrt(pi)
```

The second expression ultimately gives the correct result in the integral, so I assume it is correct, but don't know enough about `meijerg` to say for sure.
