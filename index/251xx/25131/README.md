# 25131: Bug: get_dimensional_expr if isinstance(expr, Add) assumes all args of expr have the same dimensionality

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25131](https://github.com/sympy/sympy/issues/25131) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-05-11 |
| **Updated** | 2023-05-15 |

## Body

When doing the following you get as a result time. 
I assumed the implementation of get_dimensional_expr should would call itself for each item of expr.args and only if all are the same use the 1st, otherwise it should raise an error.

```
from sympy.physics.units import meter, second
from sympy.physics.units.systems.mks import MKS

expr = 2 * meter/second + 2 * second
print(MKS.get_dimensional_expr(expr))

```

