# 27655: combinatorial.number.harmonic returns faulty function while using lambdify with sympy.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27655](https://github.com/sympy/sympy/issues/27655) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2025-02-24 |
| **Updated** | 2026-11-25 |

## Body

**Using lambdify on multiplication by harmonic number, while using scipy module gives incorrect results.**

Versions used:

```
Python 3.13.2
sympy==1.13.3
scipy==1.15.2
numpy==2.2.3
```

Example:
```python
import sympy
import scipy
import numpy

x = sympy.Symbol('x')
expr = 5 * sympy.harmonic(x)
lmb1 = sympy.lambdify(x, expr, modules = ["scipy", "numpy"])
lmb2 = sympy.lambdify(x, expr, modules = ["numpy", "mpmath"])

print("Lmb1(3):", lmb1(3))
print("Lmb2(3):", lmb2(3))
```

Prints:
```
Lmb1(3): 6.857804007060534
Lmb2(3): 9.16666666666667
```

From what I researched it's due to lack of parenthesis placed around expression when harmonic number is converted to its real number form:
`harmonic(x) = digamma(x+1) + euler_gamma`

Example:
```python
print("5 * digamma(3 + 1) + euler_gamma = ", 5 * scipy.special.digamma(3 + 1) + numpy.euler_gamma)
print("5 * (digamma(3 + 1) + euler_gamma) = ", 5 * (scipy.special.digamma(3 + 1) + numpy.euler_gamma))
```

Prints:
```
5 * digamma(3 + 1) + euler_gamma =  6.857804007060534
5 * (digamma(3 + 1) + euler_gamma) =  9.166666666666664
```
First value is the same as results given by scipy/numpy lambdify, while second (right way) is the same to numpy/mpmath way. There is no difference in this behavior when harmonic is used with a float value.

