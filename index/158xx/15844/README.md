# 15844: Implicitly converting floats to Rational in SymPy APIs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15844](https://github.com/sympy/sympy/issues/15844) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2019-01-25 |
| **Updated** | 2019-05-29 |

## Body

Does SymPy have any policy on implicit conversion of `float` to `Rational` at API entry points?

It seems to me like there are many functions that work a lot better if you pass in Rationals even for simple numbers like 0.1. I would consider that important advice to users: pass in exact inputs where possible.

On the other hand there are lots of users who really want to be able to write `0.1` instead of `S(1)/10` etc and have SymPy treat it the same. I see this come up often in issues/questions so I think the current behaviour breaks common user expectations.

OTOH I might prefer `0.1` to be treated as exactly `S('0.1000000000000000055511151231257827021181583404541015625')` but I suspect I would be in the minority among users.

I'm asking this because `Point` auto-converts float to Rational (inexactly using `nsimplify`). `Circle` passes some arguments to `Point` but keeps the radius itself so
```
In [38]: Circle([0.1,0.1],0.1)                                                                                                                 
Out[38]: Circle(Point2D(1/10, 1/10), 0.100000000000000)
```

The fix proposed in #15816 is to convert the radius as well but actually I wonder if the mistake is the fact that `Point` does auto-conversion.

This then leads on to questions like what should `is_tangent` do in the presence of floats. Normally a floating point routine for a question like that would be based on some tolerance `return abs(dist) < tol`. Maybe the answer should be put back to users: don't use floats or don't use functions like is_tangent with floats etc.

See also #11484.
