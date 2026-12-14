# 23610: Crash in `integrate`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23610](https://github.com/sympy/sympy/issues/23610) |
| **State** | open |
| **Labels** | `integrals.risch` |
| **Opened** | 2022-06-09 |
| **Updated** | 2024-08-12 |

## Body

Consider the following complete example:
```py
from sympy import * #Using SymPy 1.10.1 in Python 3.10.4

a = Symbol("a")
x = Symbol("x")

fxa = (x**a-1) / log(x)

Ia = Integral( fxa, (x,0,1) )
print(Ia)

dIa_da = simplify(diff(Ia,a))
print(dIa_da)

Ia = integrate( dIa_da, a ) #crash
print(Ia)
```
This produces:
```text
Integral((x**a - 1)/log(x), (x, 0, 1))
Integral(x**a, (x, 0, 1))
Traceback (most recent call last):
  File "path/to/test.py", line 14, in <module>
    Ia = integrate( dIa_da, a ) #crash
  File "path/to/sympy/integrals/integrals.py", line 1566, in integrate
    return integral.doit(**doit_flags)
  File "path/to/sympy/integrals/integrals.py", line 500, in doit
    did = self.xreplace(reps).doit(**hints)
  File "path/to/sympy/integrals/integrals.py", line 548, in doit
    antideriv = function._eval_integral(xab[0],
  File "path/to/sympy/functions/elementary/piecewise.py", line 502, in _eval_integral
    anti = integrate(abei[i][-2], x, **kwargs)
  File "path/to/sympy/integrals/integrals.py", line 1566, in integrate
    return integral.doit(**doit_flags)
  File "path/to/sympy/integrals/integrals.py", line 613, in doit
    antideriv = self._eval_integral(
  File "path/to/sympy/integrals/integrals.py", line 956, in _eval_integral
    result, i = risch_integrate(f, x, separate_integral=True,
  File "path/to/sympy/integrals/risch.py", line 1849, in risch_integrate
    i = NonElementaryIntegral(i.function.subs(DE.backsubs),i.limits)
AttributeError: 'NaN' object has no attribute 'function'. Did you mean: 'is_Function'?
```
I assume the `integrate` function is not supposed to ever crash, so this would be a bug.

Note that this example is intended as a simple demonstration of Feynman integration, and should be easily solvable by this means.
