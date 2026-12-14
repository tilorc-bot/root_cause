# 30231: wrong result: `integrate(sqrt(x**2 - 9)/x, x)`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30231](https://github.com/sympy/sympy/issues/30231) |
| **State** | open |
| **Labels** | `integrals.meijerg` |
| **Opened** | 2026-08-09 |
| **Updated** | 2026-09-22 |

## Body

sympy commit hash: c0a595d78fb2a2c4b0dfa7f2ee720fde84918c6c
python version: 3.12.3
OS: Ubuntu 24.04.4 LTS

```python
In [1]: x = symbols('x')

In [2]: f = sqrt(x**2 - 9)/x

In [3]: F = integrate(f, x)

In [4]: str(F)
Out[4]: 'Piecewise((sqrt(x**2 - 9) - 3*I*log(x) + 3*I*log(x**2)/2 + 3*asin(3/x), Abs(x**2) > 9), (I*sqrt(9 - x**2) + 3*I*log(x**2)/2 - 3*I*log(sqrt(1 - x**2/9) + 1), True))'

In [5]: f.subs(x, -4).evalf()
Out[5]: -0.661437827766148

In [6]: diff(F, x).subs(x, -4).evalf()
Out[6]: -2.36227795630767

In [7]: f.subs(x, -4).evalf() - diff(F, x).subs(x, -4).evalf()
Out[7]: 1.70084012854152
expected result = 0
```

