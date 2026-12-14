# 24676: Logs do not simplify using product/exponent formula

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24676](https://github.com/sympy/sympy/issues/24676) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-02-07 |
| **Updated** | 2023-03-02 |

## Body

```py
>>> x = Symbol('x', complex=True)
>>> (log(x) + log(1/x)).simplify()
log(1/x) + log(x)
```
Expected it to be `log(x) + log(1/x) = log(x*(1/x)) = log(1) = 0` or `log(x) + log(1/x) = log(x) + log(x^-1) = log(x) + (-1)log(x) = 0`.

A more complicated example:
```py
>>> x = Symbol('x', complex=True)
>>> asin_ = -I*log(I*x + sqrt(1-x*x))
>>> acos_ = -I*log(x + I*sqrt(1-x*x))
>>> (asin_ + acos_).simplify()
I*(-log(x + I*sqrt(1 - x**2)) - log(I*x + sqrt(1 - x**2)))
```
Expected it to be `= -I*( log(I*x + sqrt(1-x*x)) + log(x + I*sqrt(1-x*x)) ) = -I*log( (I*x + sqrt(1-x*x)) * (x + I*sqrt(1-x*x)) ) = -I*log(I) = pi/2`

Sometimes it does work, not sure why:
```py
>>> x = Symbol('x', complex=True)
>>> (log(x)+log(2)).simplify()
log(2*x)
```

