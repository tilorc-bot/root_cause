# 28894: erf(sqrt(2)/2) + erfc(sqrt(2)/2)) should simplify to 1

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28894](https://github.com/sympy/sympy/issues/28894) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-01-06 |
| **Updated** | 2026-01-08 |

## Body

The expectation of a standard log-normal variable is $\mathrm{e}^{1/2}$.

SymPy fails to simplify this completely.

Output from Python console for SymPy 1.14.0 (Python 3.10.12-64-bit):
```python
>>> integrate(exp(x)*exp(-x**2/2)/sqrt(2*pi), (x, -oo, oo)).simplify()
(-erf(sqrt(2)/2) - erfc(sqrt(2)/2) + 3)*exp(1/2)/2
>>> (erf(sqrt(2)/2) + erfc(sqrt(2)/2)).simplify()
erfc(sqrt(2)/2) + erf(sqrt(2)/2)
>>> _.n()
1.00000000000000

```

