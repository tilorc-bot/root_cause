# 6946: Derivatives of special functions, step by step

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6946](https://github.com/sympy/sympy/issues/6946) |
| **State** | open |
| **Labels** | `Enhancement`, `SymPy Gamma`, `imported` |
| **Opened** | 2013-05-26 |
| **Updated** | 2021-11-19 |

## Body

```
Currently the sympy gamma step by step integrator gives up on special functions: http://www.sympygamma.com/input/?i=diff%28fresnels%28x%29%2Cx%29 An idea would be to add a "table lookup" step. Then
is could print out something like this:

1.) Look up the definition of the special function "fresnels(x)".
    It is defined as: ...
    From the definition we get the following derivative: ...

The derivative can "in the back" be computed by sympy.

With that artificial step, gamma could show a step by step solution
to, for example:

diff(fresnels(x + cosh(x)), x)

as:

1.) The definition of fresnels(x) is ...
    Its derivative is therefore: ...

2.) Apply the chain rule ...

3.) "Normal" step by step computation for x + cosh(x)
    follows here ... http://www.sympygamma.com/input/?i=diff%28fresnels%28x+%2B+cosh%28x%29%29%2C+x%29
```

Original issue for #6946: http://code.google.com/p/sympy/issues/detail?id=3847
Original author: https://code.google.com/u/107490137238222069432/
Original owner: https://code.google.com/u/112898427768461421869/

