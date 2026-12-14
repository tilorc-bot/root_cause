# 11869: Better "partial" factorization

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11869](https://github.com/sympy/sympy/issues/11869) |
| **State** | open |
| **Labels** | `polys`, `simplify` |
| **Opened** | 2016-11-17 |
| **Updated** | 2025-02-20 |

## Body

I know this has been discussed before, but I couldn't find an issue. 

A lot of people want to be able to factor parts of an expression. As an example, consider (from http://stackoverflow.com/questions/40620585/expression-simplification-in-sympy/40643065), `e + a*c + a*d + b*c + b*d` -> `e + (a + b)*(c + d)`. This case can be done using `collect(expr, e, func=factor)`. 

That doesn't work in general, though. Consider a more complicated example (extracted from http://stackoverflow.com/questions/40652810/sympy-simplify-a-larger-expression-with-binomial-formula-and-quadratic-compleme), `Ry**2*Y**2 + 4*Ry*Ryz*Rz*Rzy*Y*Z - 2*Ry*Rz*Y*Z + Rz**2*Z**2`. The desire is to rewrite this as `(Ry*Y + Rz*Z)**2 - 4*Ry*Rz*Y*Z*(1 - Ryz*Rzy)`. You can get part of the way there by replacing `Ry*Y + Rz*Z` with a variable `x` and using the approach above:

```
In [88]: collect(expand(a.subs(Ry*Y, x - Rz*Z)), x, func=factor)
Out[88]:
      2  2                                           2
- 4⋅Rz ⋅Z ⋅(Ryz⋅Rzy - 1) + 4⋅Rz⋅Z⋅x⋅(Ryz⋅Rzy - 1) + x
```

However, this doesn't factor the last part, `Ryz*Rzy - 1`, since it appears on different factors of `x`. 

So I think a more general way is needed. This problem is not well defined (there is in general multiple ways to factor parts of an expression), but I think we can come up with a way to make it well defined and give what people want, or close to what people want. Perhaps something that checks which subterms can give the most "factored-like" form when factored independently. This doesn't handle "completing the square" cases, but it's a good start. 
