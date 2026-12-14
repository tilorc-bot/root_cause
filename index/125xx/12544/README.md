# 12544: Sum(cos(1/n) - 1, (n, 1, oo)).is_convergent() returns false

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12544](https://github.com/sympy/sympy/issues/12544) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2017-04-15 |
| **Updated** | 2020-05-16 |

## Body

The following code

```
n = Symbol('n')
expr = cos(1/n) - 1
print(Sum(expr, (n, 1, oo)).is_convergent())

```
returns `False`. This is not correct. Indeed this series has the same behavior of `Sum(1/n**2)`, which is convergent.
