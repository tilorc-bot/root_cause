# 28837: Function of singleton matrices in the stats module: MatrixExpr or MatrixElement

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28837](https://github.com/sympy/sympy/issues/28837) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2025-12-26 |
| **Updated** | 2025-12-30 |

## Body

In the stats module there are some PDF where a singleton matrix (i.e. of shape `(1, 1)`) is fed to a function. For example, the multivariate normal distribution.

Should we modify the code to feed the `MatrixElement` with `[0, 0]` object instead of just passing a 1x1-shaped matrix expression?
