# 6948: Sympy Gamma fails for sin(x)*cosh(x)+cos(x)*sinh(x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6948](https://github.com/sympy/sympy/issues/6948) |
| **State** | open |
| **Labels** | `Bug`, `SymPy Gamma`, `imported`, `integrals` |
| **Opened** | 2013-05-26 |
| **Updated** | 2022-05-14 |

## Body

```
Sympy Gamma get a time-out for the easy integrand sin(x)*cosh(x)+cos(x)*sinh(x): http://www.sympygamma.com/input/?i=integrate%28sin%28x%29*cosh%28x%29%2Bcos%28x%29*sinh%28x%29%2Cx%29 In a local sympy session

 integrate(sin(x)*cosh(x)+cos(x)*sinh(x), x)

returns almost immediately the correct answer sin(x)*sinh(x).

If it can not do it step by step, it should at least return
the correct answer computed by some other method.
```

Original issue for #6948: http://code.google.com/p/sympy/issues/detail?id=3849
Original author: https://code.google.com/u/107490137238222069432/
Original owner: https://code.google.com/u/112898427768461421869/

