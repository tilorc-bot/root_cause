# 14789: Lambdified Piecewise produces "RuntimeWarning: invalid value encountered in log"

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14789](https://github.com/sympy/sympy/issues/14789) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2018-06-10 |
| **Updated** | 2018-06-13 |

## Body

Simple example: 
```python
import sympy as sym

x = sym.Symbol('x')
f = sym.Piecewise((sym.log(-x), x < 0),
                  (sym.log(x), True))
lf = sym.lambdify(x, f)
print(lf(10))
```
gives: 
```
2.302585092994046
/home/georgy/miniconda3/lib/python3.6/site-packages/numpy/__init__.py:1: RuntimeWarning: invalid value encountered in log
  """
```
Value is calculated correctly, then why is there a warning?

