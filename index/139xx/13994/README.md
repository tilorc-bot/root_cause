# 13994: Incorrect derivative of a Product over an Indexed object

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13994](https://github.com/sympy/sympy/issues/13994) |
| **State** | open |
| **Labels** | `Wrong Result`, `tensor` |
| **Opened** | 2018-01-22 |
| **Updated** | 2018-01-23 |

## Body

This result could be simpler: 
```
x = IndexedBase("x")
i, j = symbols("i j", cls=Idx)
n = symbols("n")
Sum(Product(x[j], (j, 1, n)).diff(x[i]), (i, 1, n)).doit()
```
returns `Derivative(Product(x[j], (j, 1, n)), x[i])*n` which is wrong (and doesn't really make sense since `i` is a dummy variable). Apparently, since `Product(x[j], (j, 1, n))` does not explicitly involve `i`, the derivative is decided to be independent of `i` as well. 
