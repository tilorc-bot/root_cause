# 7992: difference of noncommutative symbols: 'is_zero' returns false

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7992](https://github.com/sympy/sympy/issues/7992) |
| **State** | open |
| **Labels** | `NonCommutative`, `assumptions` |
| **Opened** | 2014-09-06 |
| **Updated** | 2019-03-24 |

## Body

```
In [63]: A, B = symbols("A B", commutative=False)

In [64]: A.is_zero
Out[64]: False

In [65]: (A-B).is_zero
Out[65]: False
```

Both these results are wrong: even if they are non-zero, doesn't imply anything of their difference.

Causing test failures in #7960, but this issue itself does not have a test.

