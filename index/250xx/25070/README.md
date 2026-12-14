# 25070: Investigate speeding up sympy.physics.vector/mechanics by using coeff instead of diff

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25070](https://github.com/sympy/sympy/issues/25070) |
| **State** | open |
| **Labels** | `physics.mechanics`, `physics.vector` |
| **Opened** | 2023-04-20 |
| **Updated** | 2024-03-18 |

## Body

There are many places in the two modules where we use jacobian() and thus diff() to extract the linear coefficients of expressions. In general, we know that the expressions are linear in certain variables. We've never compared using other methods to simply extract the coefficients (for example how coeff() may work). Maybe we are just naively using jacobian because it was easier to use.

For example if you have the equations of motion and you want the mass matrix, then we use jacobian. But there is no need to differentiate a bunch of nodes in the tree we know will be zero.
