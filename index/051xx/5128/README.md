# 5128: Poly simplification functions need a deep option

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5128](https://github.com/sympy/sympy/issues/5128) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `polys`, `simplify` |
| **Opened** | 2010-08-19 |
| **Updated** | 2019-08-01 |

## Body

```
I know there is the use() function in polys11, but I think there should also just be a deep option to the Poly simplification functions like factor() and cancel() that works similar to the deep options to expand() and powsimp().  For example, suppose I want to simplify the following:

In [1]: print cancel(log((x**2 - 1)/(x + 1)))
-log(1 + x) + log(-1 + x**2)

In [2]: print factor(log(x**2 - 1))
log(-1 + x**2)

Now, this is how I would expect it to work:

In [3]: print cancel(log((x**2 - 1)/(x + 1)), deep=True)
log(-1 + x)

In [4]: print factor(log(x**2 - 1), deep=True)
log(-(1 + x)*(1 - x))

Ideally you could then call expand() on the output of [4] and get log(x + 1) + log(-1 + x), but expand() has assumptions based restrictions on log expansion that prevent it from doing that (these make it worthless in my opinion, but that's another issue).
```

Original issue for #5128: http://code.google.com/p/sympy/issues/detail?id=2029
Original author: https://code.google.com/u/asmeurer@gmail.com/
Original owner: https://code.google.com/u/101069955704897915480/

