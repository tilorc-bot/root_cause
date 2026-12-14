# 26626: Formal Power Series with even or odd terms shouldn't return Piecewise formula for coefficients

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26626](https://github.com/sympy/sympy/issues/26626) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-05-27 |
| **Updated** | 2024-05-30 |

## Body

In relation to Stack Overflow question about the [Formal Power Series of the Sine function](https://stackoverflow.com/questions/25172492/how-to-find-the-nth-term-of-a-taylor-series-in-sympy/78524208#78524208), it appears that current [fps](https://docs.sympy.org/latest/modules/series/formal.html#sympy.series.formal.fps) function returns a Formal Power Series with a coefficient formula which is a [Piecewise](https://docs.sympy.org/latest/modules/functions/elementary.html)-defined function (base on the oddity of the index k). Instead, the result would be simpler if the series was reindexed (k = 2n+1).

So here is an illustrative example to obtain the n<sup>th</sup> term of the power series of the sine function (which has only *odd* nonzero terms):

```python
from sympy import simplify, fps, sin
from sympy.abc import x, n
sin_fps = fps(sin(x))
```
Here is the LaTeX display of the series, which isn't as compact as classically written since the series summation is done for all integers while only odd terms are non zeros.
[![LaTeX display of Formal Power Series of sine computed by sympy.fps(sin(x))][1]][1]

This expression can be simplified by replacing k by 2*n+1, but it requires quite some work: 

1. extract coefficient formula
2. extract the formula of the odd term from within [Piecewise](https://docs.sympy.org/latest/modules/functions/elementary.html) expression
3. substitute k replaced by 2n+1

Extraction of odd term formula:
```
ak = sin_fps.ak.formula # Piecewise expression
ak_odd = ak.args[0][0] # digging into Piecewise.args
```
[![odd coefficient of the power series of sine][2]][2]

Substitute k by 2n+1 (this requires some extra work to get a reference to the [Dummy](https://docs.sympy.org/latest/modules/core.html#sympy.core.symbol.Dummy) variable k that got actually used when building the formula):
```
k = sin_fps.ak.variables[0]
ak_odd.subs(k, 2*n+1)
```

[![odd coefficient of the power series of sine with k replaced by 2n+1][3]][3]

and this matches the classical formulation of sine series coefficients by having in mind that *Γ(2n+2) = (2n+1)!* (cf [Gamma function](https://en.wikipedia.org/wiki/Gamma_function)).

  [1]: https://i.sstatic.net/eu4xWVvI.png
  [2]: https://i.sstatic.net/n39F5APN.png
  [3]: https://i.sstatic.net/F0aH7TtV.png
