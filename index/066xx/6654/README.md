# 6654: Simplify Stats expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6654](https://github.com/sympy/sympy/issues/6654) |
| **State** | open |
| **Labels** | `Enhancement`, `imported`, `stats` |
| **Opened** | 2012-12-12 |
| **Updated** | 2021-11-19 |

## Body

```
SymPy.stats doesn't attempt to simplify expressions given statistical knowledge.  Instead it generates integrals and trusts in those more mature algorithms.  

This fails in a number of solvable cases.  A simple example

X = Normal('X', mu, sigma)
expr = X**2
density(expr)

This fails (the integral is difficult to solve/simplify) but the density of X**2 is well known as a special case of the chi-squared distribution.

By adding another simplification layer at the higher statistical level we can likely simplify many more problems.

I was motivated to post this because I stumbled across this visual database of relations between distributions http://www.math.wm.edu/~leemis/chart/UDR/UDR.html These would be relatively simple to implement with unification and rewrite rules if anyone wants to give it a try.
```

Original issue for #6654: http://code.google.com/p/sympy/issues/detail?id=3555
Original author: https://code.google.com/u/109882876523836932473/

