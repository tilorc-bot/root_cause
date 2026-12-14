# 30685: Wrong definite integral of (1 + sqrt(1 - x**2))**3: sign of the square root is lost

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30685](https://github.com/sympy/sympy/issues/30685) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-10-06 |
| **Updated** | 2026-10-06 |

## Body

* The Issue *

`integrate` returns a wrong value for the integral of an odd power of a sum containing a square root. The result is the integral of `(1 - sqrt(1 - x**2))**3` instead of `(1 + sqrt(1 - x**2))**3`, i.e. the sign of the square root is lost. No warning is given.

```python
import sympy as sp
x = sp.Symbol('x')
f = (1 + sp.sqrt(1 - x**2))**3

sp.integrate(f, (x, -1, 1))                  # 6 - 15*pi/8   (wrong, approx. 0.1095)
sp.N(sp.Integral(f, (x, -1, 1)))             # 11.8904862254809
sp.integrate(sp.expand(f), (x, -1, 1))       # 6 + 15*pi/8   (correct)
sp.integrate(f, (x, -1, 1), manual=True)     # 6 + 15*pi/8   (correct)
sp.integrate(f, (x, -1, 1), meijerg=True)    # 6 - 15*pi/8   (wrong)
```

The indefinite integral is wrong as well: it does not differentiate back to the integrand.

```python
F = sp.integrate(f, x)
sp.N((F.diff(x) - f).subs(x, sp.Rational(1, 2)))   # -6.495..., should be 0
```

*Observations:*
- `(1 + sqrt(1 - x**2))**2` and `(1 - x**2)**(3/2)` are integrated correctly; the problem appears for the odd power of the sum.
- Expanding the integrand first, or `manual=True`, gives the correct result. `meijerg=True` reproduces the wrong one, so the problem seems to be in the Meijer G path (possibly related to the sign problems in #26525).
- It occurred in practice when computing a double integral over a disk not centred on the x-axis, e.g. `integrate(integrate(3*x**2 + 3*y**2, (y, 2 - w, 2 + w)), (x, -1, 3))` with `w = sqrt(4 - (x - 1)**2)` gives `24*pi` instead of `84*pi`, because the inner integral produces `(2 + w)**3 - (2 - w)**3`.

*SymPy version*
My SymPy version is 1.14.0

*disclosure on AI usage*
The issue was discovered and reported to me by claude. I verified its findings.
