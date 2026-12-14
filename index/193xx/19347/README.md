# 19347: Arithmetic with Lambda should raise

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19347](https://github.com/sympy/sympy/issues/19347) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-05-17 |
| **Updated** | 2020-05-18 |

## Body

Observation by @oscarbenjamin in #19261:

> Lambda is a subclass of Expr. [but addition of Lambas -- like addition of Eq -- should raise an errror]....A function is not anything like a number. The application of the function can give an expression but the function itself is a "callable". Also it's not necessarily the case that a Lambda even evaluates to an Expr:
```console
In [22]: f = Lambda(x, (x, x))
In [23]: f(1)
Out[23]: (1, 1)
```

