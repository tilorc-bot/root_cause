# 27589: SymPy can't solve relational with power

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27589](https://github.com/sympy/sympy/issues/27589) |
| **State** | open |
| **Labels** | `solvers.inequalities` |
| **Opened** | 2025-02-14 |
| **Updated** | 2026-10-06 |

## Body

```
import sympy

x = sympy.Symbol("x", real=True, positive=True, nonzero=True)
iteration_counter = sympy.Symbol("iteration_counter", real=True, positive=True, nonzero=True)

sympy.solve(1/(2**iteration_counter) * x <= 1, iteration_counter, domain=sympy.S.Reals)
```

results in `NotImplementedError: relationship did not evaluate: 2**(log(1/x)/log(2) + 1)*x - 1 <= 0`, yet `(1/(2**iteration_counter) * x <= 1).subs(iteration_counter, sympy.log(x, 2))` is true, so sympy should be able to solve this.
