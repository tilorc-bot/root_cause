# 19543: rs_series throws TypeError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19543](https://github.com/sympy/sympy/issues/19543) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-06-13 |
| **Updated** | 2025-02-28 |

## Body

```python
>>> from sympy.polys.ring_series import rs_series
>>> from sympy.abc import a, b
>>> rs_series(sin(a**QQ(3,7))*exp(a + b**QQ(6,7)), a, 2)
Traceback (most recent call last):
  File "/usr/lib/python3.6/code.py", line 91, in runcode
    exec(code, self.locals)
  File "<console>", line 1, in <module>
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/polys/ring_series.py", line 1997, in rs_series
    series = _rs_series(expr, series, a, prec)
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/polys/ring_series.py", line 1926, in _rs_series
    min_pows[i])
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/polys/ring_series.py", line 1910, in _rs_series
    R(a), prec)
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/polys/ring_series.py", line 1148, in rs_exp
    return const*rs_exp(p1, x, prec)
  File "/home/czgdp1807ssd/sympy_project/sympy/sympy/polys/ring_series.py", line 1155, in rs_exp
    for k in range(prec):
TypeError: 'Rational' object cannot be interpreted as an integer
```

Originally reported in https://github.com/sympy/sympy/issues/10191
