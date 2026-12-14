# 10612: UserWarning plot3d

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10612](https://github.com/sympy/sympy/issues/10612) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2016-02-17 |
| **Updated** | 2020-01-24 |

## Body

I have the following code

```
import sympy as sym
from sympy.plotting import plot3d

x, y = sym.symbols("x y")
plot3d(sym.atan2(y, x), (x, -1, 1), (y, -1, 1))
```

That outputs:

```
C:\Python27\lib\site-packages\sympy\plotting\experimental_lambdify.py:165:
UserWarning: The evaluation of the expression is problematic. We are trying
a failback method that may still work. Please report this as a bug.
```

The output looks alright, though

![figure_1](https://cloud.githubusercontent.com/assets/1097787/13096061/3d8e3662-d4e4-11e5-824d-4b71bcc8981d.png)

