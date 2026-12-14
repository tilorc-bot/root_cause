# 7624: getO() and removeO() for Mul

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7624](https://github.com/sympy/sympy/issues/7624) |
| **State** | open |
| **Labels** | `Needs Decision`, `series` |
| **Opened** | 2014-06-22 |
| **Updated** | 2014-06-22 |

## Body

Series like `(1 + 1/x + O(1/x**2)*exp(x)` is not able to get the order term because getO() and removeO() methods are only for `Add` instances.
Because of this, `series()` is not able to get order term for such series.

Does it make sense to have `getO()` and `removeO()` for `Mul` instances too?
Then,
`(1 + 1/x + O(1/x**2)*exp(x).getO()` = `O(exp(x)/x**2)`
`(1 + 1/x + O(1/x**2)*exp(x).removeO()` = `(1 + 1/x)*exp(x)`

