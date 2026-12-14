# 23295: ITE evaluates all args at the same time

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23295](https://github.com/sympy/sympy/issues/23295) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2022-03-27 |
| **Updated** | 2022-04-15 |

## Body

In the [API documentation](https://docs.sympy.org/latest/modules/logic.html#sympy.logic.boolalg.ITE) it says
> ITE(A, B, C) evaluates and returns the result of B if A is true else it returns the result of C.

however it likely evaluates `B` even if `A` is false.
```python
import sympy as sym
beta = sym.Symbol("beta")
expr = sym.ITE(sym.Abs(beta) > 0, 1/beta > 1, False)
expr.subs(beta, 0)
```
This yields `TypeError: Invalid comparison of non-real zoo`. We can manually evaluate each `args` but it means we cannot safely lambdify this expression. Seems like these lines are causing the problem.
https://github.com/sympy/sympy/blob/66d7aef9dc1b26055af22e27ba42004c40b95d7c/sympy/core/basic.py#L1076-L1082
