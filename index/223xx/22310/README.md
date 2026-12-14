# 22310: Symbol is Expr, but x.func(*x.args) fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22310](https://github.com/sympy/sympy/issues/22310) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2021-10-18 |
| **Updated** | 2021-11-20 |

## Body


![afbeelding](https://user-images.githubusercontent.com/35560762/137700477-2680e2f0-b14c-4869-a631-d7839a996ec9.png)

Should `x==x.func(*x.args)` not be True for any `Expr`? Maybe `Atom` should not be an `Expr`?

This came up when I was looping through `__mro__` to find out how to handle an object.

