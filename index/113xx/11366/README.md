# 11366: codegen: Braces around nested relationals

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11366](https://github.com/sympy/sympy/issues/11366) |
| **State** | open |
| **Labels** | `codegen` |
| **Opened** | 2016-07-09 |
| **Updated** | 2020-04-06 |

## Body

With the addition of printer for relationals after this [PR](https://github.com/sympy/sympy/pull/11336) a new issue must be looked upon.

```
In [1]: expr = Eq(x, Le(y, z))
In [2]: ccode(expr)
Out[2]: 'x == y <= z'
```

So far, we don't have parenthesis around nested relationals. However, as mentioned by @cbm755, the solution for the same should be the one with braces as one would typically expect.

```
In [1]: expr = Eq(x, Le(y, z))
In [2]: ccode(expr)
Out[2]: 'x == (y <= z)'
```

