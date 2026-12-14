# 23675: Improve manual integration for rational function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23675](https://github.com/sympy/sympy/issues/23675) |
| **State** | open |
| **Labels** | `integrals`, `integrals.manualintegrate` |
| **Opened** | 2022-06-24 |
| **Updated** | 2022-06-25 |

## Body

Rational function always has closed-form integral. However, manual integration in SymPy has several problems:
1. Too slow for simple form, and has complicated steps and result
```py
In [1]: from sympy import *

In [2]: x = Symbol("x")

In [3]: %timeit integrate((x+2)/((x+3)*(x-4)), manual=True)
4.52 s ± 34.7 ms per loop (mean ± std. dev. of 7 runs, 1 loop each)

In [4]: integrate((x+2)/((x+3)*(x-4)), manual=True)
Out[4]: 5*log(2*x - 8)/14 - 5*log(2*x + 6)/14 + log(7*x + (x - 4)**2 - 28)/2
```
For steps see https://sympy-beta.vercel.app/input/(x+2)%2F((x+3)*(x-4))

2. Not able to integrate slightly more complicated expression
```py
In [5]: integrate(1 / (x**2 + 2 * x + 2) ** 2, manual=True)
Out[5]: Integral((x**2 + 2*x + 2)**(-2), x)

In [6]: integrate(x / (x**2 + 2 * x + 2) ** 2, manual=True)
Out[6]: Integral(x/(x**2 + 2*x + 2)**2, x)
```
3. Not able to integrate expression with quartic denominator
```py
In [7]: integrate(1 / (x**4 + 1), manual=True)
Out[7]: Integral(1/(x**4 + 1), x)
```
4. Not able to integrate expression with quintic denominator
```py
In [8]: integrate(1/(x**5+x+3), manual=True)
Out[8]: Integral(1/(x**5 + x + 3), x)
```
Wolfram Alpha has a beautiful result https://www.wolframalpha.com/input?i=integrate+1%2F%28x**5%2Bx%2B3%29
