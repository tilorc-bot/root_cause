# 8833: Comparing symbolic matrices

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8833](https://github.com/sympy/sympy/issues/8833) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2015-01-16 |
| **Updated** | 2019-03-22 |

## Body

The following is rather unexpected:

``` python
>>> A = MatrixSymbol('A', 2, 3)
>>> B = MatrixSymbol('B', 2, 3)
>>> A < B
True
>>> A > B
False
```

I guess that this is so as `MatrixSymbol` does not define comparison methods?

