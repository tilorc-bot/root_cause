# 4459: "integrate" doesn't allow the use of functions as the variable of integration.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4459](https://github.com/sympy/sympy/issues/4459) |
| **State** | open |
| **Labels** | `Bug`, `Needs Better Patch`, `imported`, `integrals` |
| **Opened** | 2009-03-30 |
| **Updated** | 2021-11-19 |

## Body

bc.. >>> integrate(sin(x),sin(x))
.
.
ValueError: Invalid integration variable or limits: (sin(x),)

This should be quite easy to fix for indefinite integrals - multiply the
integrand with the derivative of the variable and then integrate with
respect to x.

For definite integrals, I guess it'll have to solve for the value of x, or
somehow put the integrand as a function in terms of the new variable - what
if the function is not bijective ? Assume something about the x ?

This feature doesn't seem to be implemented -properly- in either Maxima or
Axiom.

p. Original issue for "#4459":https://github.com/sympy/sympy/issues/4459: "http://code.google.com/p/sympy/issues/detail?id=1360":http://code.google.com/p/sympy/issues/detail?id=1360

p. Original author: "https://code.google.com/u/107935137289803450816/":https://code.google.com/u/107935137289803450816/

