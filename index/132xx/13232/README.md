# 13232: cannot sympify Intersection involving Complexes

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13232](https://github.com/sympy/sympy/issues/13232) |
| **State** | open |
| **Labels** | `parsing`, `solvers.solveset` |
| **Opened** | 2017-08-31 |
| **Updated** | 2019-04-13 |

## Body

I've been working on adding numpy to a site, and have noticed an odd error occuring.

When calling solveset on `sin(x+5)` for `Symbol("x")` it creates the solution following solution:

```Union(Intersection(Complexes(S.Reals x S.Reals, False), ImageSet(Lambda(_n, -I*(I*(2*_n*pi - atan(sin(5)/cos(5))) + log(sqrt(cos(5)**2 + sin(5)**2)))), S.Integers)), Intersection(Complexes(S.Reals x S.Reals, False), ImageSet(Lambda(_n, -I*(I*(2*_n*pi - pi - atan(sin(5)/cos(5))) + log(sqrt(cos(5)**2 + sin(5)**2)))), S.Integers)))```

Parsing this back to an equation, via `parse_expr([String from above], transformations=standard_transformations)` it generates an invalid syntax error.

Simply put: `parse_expr(str(solveset(parse_expr("sin(x+5)"), Symbol("x"))))` creates an error

Sorry if this a stupid question, or if i've missed something in the docs.
