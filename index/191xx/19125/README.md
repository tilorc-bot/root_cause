# 19125: add a post-cse processor to make Lambda for expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19125](https://github.com/sympy/sympy/issues/19125) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-04-14 |
| **Updated** | 2020-04-15 |

## Body

It is possible to optimize computation of an expression within a SymPy session by creating a Lambda from the `cse` representation of the expression(s). Here is a toy example showing the the calcuation of roots of a quadratic equation for different input values:

```python
>>> var('a:c x')
(a, b, c, x)
>>> r, e = cse(solve(a*x**2+b*x+c, x))
>>> v = (a,b,c,x)
>>> Pts = Lambda(v, tuple([i[1] for i in r]+list(v)))
>>> Pts(1,2,3,4)
(2*sqrt(2)*I, 1/2, 1, 2, 3, 4)
>>> Func = Lambda(tuple([i[0] for i in r]+list(v)), tuple(e))
>>> Func(*Pts(1,2,3,4))
(-1 + sqrt(2)*I, -1 - sqrt(2)*I)
```

It's just a suggestive example. It would be nice if the final result could be called as `Func(1,2,3,4)`. I also see that `x` is not necessary in this case.

There are already a few post-processors defined in `cse_main`.

See also #18916
