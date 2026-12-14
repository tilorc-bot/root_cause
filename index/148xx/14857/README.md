# 14857: sympy.Lambda does not support higher order function as parameter

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14857](https://github.com/sympy/sympy/issues/14857) |
| **State** | open |
| **Labels** | `core`, `functions` |
| **Opened** | 2018-07-02 |
| **Updated** | 2019-02-09 |

## Body

I am using sympy 1.1.1, if I run:
```
x,G = sympy.symbols('x G')
F1 = sympy.Lambda(x, x/2)
F2 = sympy.Lambda((G,x), G(x) + 1)
print(F2(F1,x))
```
It returns G(x) + 1 instead of x/2 + 1
