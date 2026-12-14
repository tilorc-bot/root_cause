# 14909: Summation returns false region of convergence?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14909](https://github.com/sympy/sympy/issues/14909) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2018-07-13 |
| **Updated** | 2019-02-09 |

## Body

```
import sympy
n, x = sympy.symbols('n x')
termGeneral    = x**n / n
termParticular = termGeneral.subs(x, sympy.S('0 + I / 2'))
def theSum(term): return sympy.summation(term, (n, 1, sympy.oo)).simplify()
print(theSum(termParticular))
print(theSum(termGeneral))
```

prints:

```
-log(1 - exp_polar(I*pi/2)/2)
Piecewise((-log(-x + 1), (x >= -1) & (x < 1)), (Sum(x**n/n, (n, 1, oo)), True))
```

Sympy shows convergence of the general term only for x in `(x >= -1) & (x < 1)`. In Mathematica's language, `(x >= -1) & (x < 1)` would imply that x must be *real* in order for the sum to converge. In fact, the sum converges for some non-real values, like termParticular. When I naively interpret sympy's answer, it tells me x must real in order for the sum to converge; but that assertion is false. Am I misinterpreting Sympy's response? Is the correct interpretation documented in the manual?
