# 29905: besselsimp sometimes automatically factorizes the result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29905](https://github.com/sympy/sympy/issues/29905) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2026-06-17 |
| **Updated** | 2026-06-20 |

## Body

First discussed in #29879.
Whenever `besselsimp` attempts to simplify things with the three consecutive orders identity, it first factors the common terms then outputs it.

https://github.com/sympy/sympy/blob/574175d9b453fce7ee13ac4aced72fc80eacc4fb/sympy/simplify/simplify.py#L1337-L1338


#29898 Improves a part of the besselsimp and because of the factor line the the output is more complicated:
```Python
# gh pr checkout 29898, NOT MASTER
In [3]: from sympy import besselj, besselsimp, symbols
   ...: a, b, x = symbols('a b x')
In [4]: besselsimp(besselj(a, x) + besselj(a+1, x) + besselj(a+2, x) + besselj(
b, x) + besselj(b+1, x) + besselj(b+2, x))
Out[4]: (2*a*besselj(a+1,x) + 2*b*besselj(b+1,x) + x*besselj(a+1,x) + x*besselj(b+1,x) + 2*besselj(a+1,x) + 2*besselj(b+1,x))/x
# Factorized by orders: (1 + (2*a + 2)/x)*besselj(a + 1, x) + (1 + (2*b + 2)/x)*besselj(b + 1, x)
```

Either the result should be fully expanded/not touched or should be factorized by common orders of the bessels. 
The change could be something like, although I am not sure,
```Python
    if expr != orig_expr:
        bessels = list(expr.find(
            lambda x: isinstance(x, (besselj, bessely, besseli, besselk))))
        expr = collect(expand(expr), bessels, func=factor)
```
or
```Python
    if expr != orig_expr:
        expr = cancel(expr)
```


