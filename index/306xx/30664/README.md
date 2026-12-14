# 30664: feature request: `integrate(1 / sqrt(sin(x)), (x, 0, pi / 2))`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30664](https://github.com/sympy/sympy/issues/30664) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-10-04 |
| **Updated** | 2026-11-28 |

## Body

sympy commit hash: 9bc95b1a80941bcfe64c1d60e3417fc7bea2562a (current master)

---

```python
>>> from sympy import *
>>> x = symbols('x')
>>> integrate(1 / sqrt(sin(x)), (x, 0, pi / 2))
Integral(1/sqrt(sin(x)), (x, 0, pi/2))
```

Expected:

```python
gamma(Rational(1, 4)) ** 2 / (2 * sqrt(2 * pi))
```

Update:

```python
beta(Rational(1, 4), Rational(1, 2)) / 2
```

might be a better expected result as discussed in  https://github.com/sympy/sympy/issues/30664#issuecomment-5982254505.

```python
2*hyper((1/4, 1/2), (5/4,), 1)
```

might be a better expected result as discussed in https://github.com/sympy/sympy/issues/30664#issuecomment-5987965593

Update: see also #29882, #30458, #29836, #30290.

