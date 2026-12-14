# 21076: evalf gives incorrect results for division by zero when using subs option

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21076](https://github.com/sympy/sympy/issues/21076) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2021-03-12 |
| **Updated** | 2021-03-22 |

## Body

`evalf` gives incorrect result when division by zero occurs while using `subs` parameter. Expected result is obtained if `subs` is performed on the expression before `evalf`. If the denominator is `0.` instead of `0` for the `subs` option to `evalf`, then `evalf` raises `ZeroDivisionError`.  

```python
>>> import sympy
>>> x,y = sympy.symbols('x,y')
>>> test = x/y
>>> test.subs({x:1, y:0}).evalf()
zoo
>>> test.evalf(subs={x:1, y:0})
0
>>> test.evalf(subs={x:1, y:0.})
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/home/grem/anaconda3/envs/jupyter/lib/python3.8/site-packages/sympy/core/evalf.py", line 1473, in evalf
    result = evalf(self, prec + 4, options)
  File "/home/grem/anaconda3/envs/jupyter/lib/python3.8/site-packages/sympy/core/evalf.py", line 1325, in evalf
    r = rf(x, prec, options)
  File "/home/grem/anaconda3/envs/jupyter/lib/python3.8/site-packages/sympy/core/evalf.py", line 574, in evalf_mul
    arg = evalf(arg, prec, options)
  File "/home/grem/anaconda3/envs/jupyter/lib/python3.8/site-packages/sympy/core/evalf.py", line 1325, in evalf
    r = rf(x, prec, options)
  File "/home/grem/anaconda3/envs/jupyter/lib/python3.8/site-packages/sympy/core/evalf.py", line 694, in evalf_pow
    return mpf_pow_int(re, p, target_prec), None, target_prec, None
  File "/home/grem/anaconda3/envs/jupyter/lib/python3.8/site-packages/mpmath/libmp/libmpf.py", line 1070, in mpf_pow_int
    if n == -1: return mpf_div(fone, s, prec, rnd)
  File "/home/grem/anaconda3/envs/jupyter/lib/python3.8/site-packages/mpmath/libmp/libmpf.py", line 960, in mpf_div
    raise ZeroDivisionError
ZeroDivisionError
>>>
```
