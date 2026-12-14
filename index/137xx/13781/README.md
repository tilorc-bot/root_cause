# 13781: Converting log(Product(...)) to Sum(log(...)) using "replace"

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13781](https://github.com/sympy/sympy/issues/13781) |
| **State** | open |
| **Labels** | `assumptions`, `simplify` |
| **Opened** | 2017-12-21 |
| **Updated** | 2019-02-27 |

## Body

Here's the setup:
```
import sympy as sp
m, n, k = sp.symbols("m, n, k")
f = sp.Function("f")
expr = 1 + sp.log(sp.Product(f(m,k), (m, 1, n)))
```

I want to rewrite `expr` in terms of Sum(log(...)) instead of log(Product(...)).

I've tried using the following code:
```
def log_of_product(x):
    a, b, c, d = [sp.Wild(ch) for ch in "abcd"]
    result = x.replace(sp.log(sp.Product(a, (b, c, d))), sp.Sum(sp.log(a), (b, c, d)))
    return result

expr2 = log_of_product(expr)
print(expr2)
```
However, the result I get is `Sum(log(f(m, k)), (b_, 1, n)) + 1` instead of `Sum(log(f(m, k)), (m, 1, n)) + 1`.  In particular, the `replace` function doesn't properly handle the dummy variable in the summation.

Related, but not part of the above issue: based on @asmeurer's suggestion on gitter, I can almost get what I'm looking for with `expr.rewrite(sp.Sum)`, but there's still a log(exp(...)), and I can't figure out how to get that bit to cancel out completely.  (Maybe I need to introduce some assumptions?)
