# 13486: Symbolic roots returned by roots_quartic() are not correct in some circumstances

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13486](https://github.com/sympy/sympy/issues/13486) |
| **State** | open |
| **Labels** | `Wrong Result`, `polys` |
| **Opened** | 2017-10-19 |
| **Updated** | 2020-03-08 |

## Body

There is an issue regarding the symbolic roots returned by `roots_quartic` (in [polyroots.py](https://github.com/sympy/sympy/blob/master/sympy/polys/polyroots.py#L245)) using Ferrari's method.

The documentation for `roots_quartic` states

>     Although no general solution that is always applicable for all
>     coefficients is known to this reviewer, certain conditions are tested
>     to determine the simplest 4 expressions that can be returned:
> 
>       1) `f = c + a*(a**2/8 - b/2) == 0`
>       2) `g = d - a*(a*(3*a**2/256 - b/16) + c/4) = 0`
>       3) if `f != 0` and `g != 0` and `p = -d + a*c/4 - b**2/12` then
>         a) `p == 0`
>         b) `p != 0`

The problem is that for symbolic expressions the check for `f == 0` or `g == 0` cannot be done, in general, before numerical substitutions are performed. This issue is taken into account for `p == 0` at the end of the Ferrari roots code section, by using Piecewise(), but that branch assumes already that `f != 0` or `g != 0`.

Seems like more Piecewise() branches should be added to the roots_quartic solutions to account for the assumptions on `f` and `g`.

The following example code (tested with SymPy 1.1.1) shows a situation where the numeric values for the roots should be identical and yet the SymPy output differs. It is easy to see that the specific numeric substitution leads to the intermediate `f == 0` causing `roots_quartic` to run different codepaths for the polynomial in symbolic and in numerical form. 

```
from sympy import *
from sympy.abc import a,b,c,d,e,x
from sympy.polys.polyroots import roots_quartic

numeric = {a:1, b:2, c:-1, d:-2, e:-3}

expr = a*x**4+b*x**3+c*x**2+d*x+e

p = poly(expr.subs(numeric),x)
ps = poly(expr,x)

print(N(Matrix(list(roots_quartic(p)))))
print(N(Matrix(list(roots_quartic(ps))).subs(numeric)))
```
