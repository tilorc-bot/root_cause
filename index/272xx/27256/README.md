# 27256: Geometric series with free symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27256](https://github.com/sympy/sympy/issues/27256) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2024-11-13 |
| **Updated** | 2024-12-19 |

## Body

The summation function does not seem to work when the expression contains free symbols:

```
>>> from sympy import *
>>> x = Symbol('x')
>>> summation(exp(x), (x, -oo, 0))
1/(1 - exp(-1))
>>> r = Symbol('r')
>>> summation(exp(r*x), (x, -oo, 0))
Sum(exp(r*x), (x, -oo, 0))
```

In the above example I expected the expression to simplify to `e^r / (e^r - 1)` (eg. [wolfram alpha](https://www.wolframalpha.com/input?i2d=true&i=Sum%5BPower%5Be%2Crx%5D%2C%7Bx%2C-infinity%2C0%7D%5D)). Is this currently doable?
