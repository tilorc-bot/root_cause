# 8513: Lambdify dict substitution does not work on symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8513](https://github.com/sympy/sympy/issues/8513) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2014-11-24 |
| **Updated** | 2019-03-23 |

## Body

I would like something like the following to work:

``` python
import sympy
sympy.init_session()
f = -t + y*x
d = {x: lambda : param[0], y:lambda : param[1], t:lambda:param[2]}
param = sympy.Symbol('param')
l = sympy.lambdify(param, f, d)
l([0,0,0])
```

Is there any way of converting lamda parameters to a list in lamdify?

What I am trying to do is use numba to compile my expression to faster code. Since it won't swallow an *args, I need to pass the parameters as a list. 

