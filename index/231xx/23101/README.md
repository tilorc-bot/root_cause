# 23101: sympy.solveset returns set that contains sympy.nan

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23101](https://github.com/sympy/sympy/issues/23101) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2022-02-18 |
| **Updated** | 2022-02-18 |

## Body

`sympy.solveset` returns a solution that contains NaN when asked to solve `4*e^(5*x) = 7*e^(4*x)` over the complex numbers:
```
Python 3.8.10 (default, Nov 26 2021, 20:14:08) 
[GCC 9.3.0] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> import sympy
s>>> sympy.__version__
'1.9'
>>> x=sympy.Dummy('x')
>>> e=sympy.Eq(4*sympy.exp(5*x), 7*sympy.exp(4*x))
>>> 
>>> sympy.solveset(e,x,sympy.S.Complexes)
Union({nan}, ImageSet(Lambda(_n, 2*_n*I*pi + log(7/4)), Integers))
```

The equations `4*e^(5*x) = 7*e^(4*x)` and `e^(4*x)*(4*e^x-7) = 0` share the same solution set, but `sympy.solveset` returns the correct solution for the latter:
```
>>> e=sympy.Eq(sympy.exp(4*x)*(4*sympy.exp(x)-7), 0)
>>> e
Eq((4*exp(_x) - 7)*exp(4*_x), 0)
>>> sympy.solveset(e,x,sympy.S.Complexes)
ImageSet(Lambda(_n, 2*_n*I*pi + log(7/4)), Integers)
```

