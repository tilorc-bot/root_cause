# 25273:  Ei cannot be lambdified by sympy

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25273](https://github.com/sympy/sympy/issues/25273) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-06-20 |
| **Updated** | 2023-06-21 |

## Body

I am attempting to use the sympy's [exponential integral, Ei(z),](https://docs.sympy.org/latest/modules/functions/special.html#sympy.functions.special.error_functions.Ei) in a [symfit fitting routine](https://github.com/tBuLi/symfit/issues/369#issuecomment-1584612851). The routine fails because `Ei` cannot be lambdified by sympy. Eg. the following section:

    from sympy import Symbol, Ei, lambdify
    x = Symbol('x') 
    expr = Ei(x)
    f = lambdify([x], expr, dummify=False)  
    f(3)

results in a NameError. I would therefore like to put this in as a feature request.


