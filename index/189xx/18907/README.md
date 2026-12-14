# 18907: minpoly based simplify function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18907](https://github.com/sympy/sympy/issues/18907) |
| **State** | open |
| **Labels** | `polys`, `simplify` |
| **Opened** | 2020-03-18 |
| **Updated** | 2020-03-26 |

## Body

We should have a simplification function that simplifies algebraic numbers and algebraic functions by using minpoly. It will work well in any case where the expression reduces down to a very simple expression. This has been mentioned in some other issues (search the tracker for "minpoly"), but I don't think we have a real issue for it.

In particular, if the minimal polynomial is linear or constant, then the simplification is obvious. The resulting expression should generally be simpler. For example

```py
>>> minpoly((sqrt(x)+1)/(sqrt(x)*(x+sqrt(x))), y)
x*y - 1
```

This proves that the expression `(sqrt(x)+1)/(sqrt(x)*(x+sqrt(x)))` is equal to `1/x` (the root of the polynomial `x*y - 1` in `y`).

If the polynomial has a higher degree it is harder, because you have to make sure you keep the same root. Also the root finding algorithms might not necessarily produce a simpler expression (or even find an expression at all). 

It should be easy to start with something that works for the degree <= 1 case. Then we can expand it to work in the higher degree cases.
