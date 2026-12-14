# 30234: wrong result: `integrate(1 / (1 + sqrt(1 - x**2)), x, meijerg=True)`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30234](https://github.com/sympy/sympy/issues/30234) |
| **State** | open |
| **Labels** | `integrals.meijerg` |
| **Opened** | 2026-08-10 |
| **Updated** | 2026-09-22 |

## Body

sympy commit hash: c0a595d78fb2a2c4b0dfa7f2ee720fde84918c6c
python version: 3.12.3
OS: Ubuntu 24.04.4 LTS

reproduce:

```python
In [1]: x = symbols('x')

In [2]: f = 1 / (1 + sqrt(1 - x**2))

In [3]: F_meijerg = integrate(f, x, meijerg=True)

In [4]: str(F_meijerg)
Out[4]: 'Piecewise((-I*acosh(x) + I*sqrt(x**2 - 1)/x - 1/x, Abs(x**2) > 1), (-x/sqrt(1 - x**2) + asin(x) - 1/x + 1/(x*sqrt(1 - x**2)), True))'

In [5]: f.subs(x, -2 + I/10).evalf() - diff(F_meijerg, x).subs(x, -2 + I/10).evalf()
Out[5]: 0.0765131718595859 - 1.14896716106784⋅ⅈ
expected result = 0
```

