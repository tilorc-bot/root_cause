# 21063: Wrong value of improper integral when using unevaluated -oo as boundary

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21063](https://github.com/sympy/sympy/issues/21063) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2021-03-09 |
| **Updated** | 2021-03-12 |

## Body

Evaluating improper integrals works fine when the boundaries are -oo->oo. For example, this works:
`assert integrate(exp(-x ** 2), (x, -oo, oo)) == sqrt(pi)`
But when changing -oo to Mul((-1), oo, evaluate=False) gives the wrong results. This assertion is not satisfied:
`assert integrate(exp(-x ** 2), (x, Mul((-1), oo, evaluate=False), oo)) == sqrt(pi)`
The value returned by the integrate function is sqrt(pi)/2, instead of sqrt(pi), as if the lower boundary is 0 and not -oo.

Trying to find the source of the bug, I saw that in meijerint.py, in the function meijerint_definite, the check of the boundaries is done by `a is -oo` for example. When a is `-oo` this condition is obviously True, but it is False for `Mul((-1), oo, evaluate=False)`.

Using `Mul((-1), oo, evaluate=False)` may seem weird, but it is not that weird, because this is the format given when parsing Latex to sympy. I would expect that a code like this would work, but it doesn't (AssertionError is raised):
```
from sympy import *
from sympy.parsing.latex import parse_latex
expr = parse_latex(r"\int_{-\infty}^{\infty}\exp(-x^{2})dx")
assert expr.doit() == sqrt(pi)
```

Note: when using integrate with parameter `manual=True` the integral assertion is actually satisfied (The right value of sqrt(pi) is returned).

I can try and help solving this, but I'm not sure what is the right thing to do.
One simple solution is to change the check `a is -oo` to `Eq(a, -oo)`. This will solve the problem in this specific case.
Is it good to do so?
