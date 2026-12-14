# 5139: Better way to make a rational function out of an expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5139](https://github.com/sympy/sympy/issues/5139) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals`, `polys` |
| **Opened** | 2010-08-26 |
| **Updated** | 2021-11-19 |

## Body

```
In the Risch Algorithm ( issue 5109 ), I need to convert the expression into a rational function, which is done by first converting the non-rational parts (exp, log) into dummy variables.  My current method is along the lines of

if expr.is_rational_function(*T):
    a, d = expr.as_numer_denom()
    a, d = Poly(a, t), Poly(d, t)

Where t = T[-1].  This works fine in most cases, but it fails in cases like this one:

expr = sqrt(x**2 + y**2 + 2*x*y)
T = [x, y]

because expr.is_rational_function(*T) fails on it, but it really is a rational function because expr == sqrt((x + y)**2) = x + y.  So I think there needs to be some function that not only is smarter about making rational functions out expressions, but also streamlines the above process.  

(P.S., I know about all the assumptions nonsense.  Basically, when we work with integration, we ignore assumptions and work with things algebraically, and I need a function that does that.)

By the way, here's an example function that requires this functionality in risch_integrate() to work.  It is equivalent to log(x + 1) + log(x + 2) or just log(x**2 + 3*x + 2):

sqrt(log(x**2 + 3*x + 2)*(log(x + 1) + log(x + 2)))
```

Original issue for #5139: http://code.google.com/p/sympy/issues/detail?id=2040
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #5109
Original owner: https://code.google.com/u/asmeurer@gmail.com/

