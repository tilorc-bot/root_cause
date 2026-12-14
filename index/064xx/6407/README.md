# 6407: integrate a derivative with a substituted argument

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6407](https://github.com/sympy/sympy/issues/6407) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2012-06-27 |
| **Updated** | 2021-11-19 |

## Body

```
Defining
f = symbols('f', cls=Function)
t, x = symbols('t x')

Sympy is not able to apply the fundamental theorem of calculus when the integrand is a derivative with a substituted argument.
(bug report related to https://groups.google.com/d/topic/sympy/v7XTpoxWqEc/discussion )

As pointed out by Aaron, 
>>> integrate(f(t).diff(t), (t, 0 , x))
works fine and gives (f(x) - f(0)), while  

>>> integrate(subs(f(x).diff(x), x), x, x - t), (t, 0, x)))
should also be supported by integrate since the answer (f(x) - f(0)) is computable


Best,
Pierre
```

Original issue for #6407: http://code.google.com/p/sympy/issues/detail?id=3308
Original author: https://code.google.com/u/106969333070346612002/

