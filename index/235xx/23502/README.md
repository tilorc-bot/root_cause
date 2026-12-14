# 23502: integrate( 2*x*(a-x)*sqrt(a-x)*x , x) returns unevaluated

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23502](https://github.com/sympy/sympy/issues/23502) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2022-05-16 |
| **Updated** | 2022-06-29 |

## Body

As specified in the title.

```
a, x=symbols("a x", real=True)
integrate( 2*x*(a-x)*sqrt(a-x)*x , x)
```

Searching around, https://github.com/sympy/sympy/issues/23485 https://github.com/sympy/sympy/issues/22863 https://github.com/sympy/sympy/issues/21711  looks similar. (although this one is a bit simpler, the expression inside the sqrt is only linear in x instead of quadratic)

Using these instead (as suggested in some linked issues) would be successful:

```
( 2*x*(a-x)*sqrt(a-x)*x ).integrate( x, meijerg=False)

from sympy.integrals.manualintegrate import *
manualintegrate( 2*x*(a-x)*sqrt(a-x)*x , x)
```
