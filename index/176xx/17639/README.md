# 17639: OverflowError/TypeError with evalf ceiling(log(1)/log(2))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17639](https://github.com/sympy/sympy/issues/17639) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2019-09-22 |
| **Updated** | 2019-09-23 |

## Body

```python
Python 3.7.3 (default, Apr  3 2019, 19:16:38) 
[GCC 8.0.1 20180414 (experimental) [trunk revision 259383]] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> import sympy
>>> test = sympy.symbols('test')
>>> print(sympy.ceiling(sympy.log(test) / sympy.log(2)).evalf(subs={test: 1}))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 1442, in evalf
    result = evalf(self, prec + 4, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 1309, in evalf
    r = rf(x, prec, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 410, in evalf_ceiling
    return get_integer_part(expr.args[0], 1, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 400, in get_integer_part
    re_, re_acc = calc_part(re(expr, evaluate=False), ire)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 356, in calc_part
    re_im, size, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 1309, in evalf
    r = rf(x, prec, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 251, in evalf_re
    return get_complex_part(expr.args[0], 0, prec, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 237, in get_complex_part
    res = evalf(expr, workprec, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 1309, in evalf
    r = rf(x, prec, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 561, in evalf_mul
    arg = evalf(arg, prec, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 1309, in evalf
    r = rf(x, prec, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 678, in evalf_pow
    re, im, re_acc, im_acc = evalf(base, prec + 5, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 1309, in evalf
    r = rf(x, prec, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 847, in evalf_log
    re = mpf_log(mpf_abs(xre), prec, rnd)
  File "/path/to/lib/python3.7/site-packages/mpmath/libmp/libelefun.py", line 689, in mpf_log
    return from_man_exp(exp*ln2_fixed(wp), -wp, prec, rnd)
  File "/path/to/lib/python3.7/site-packages/mpmath/libmp/libelefun.py", line 98, in g
    newprec = int(prec*1.05+10)
OverflowError: cannot convert float infinity to integer
>>> print(sympy.ceiling(sympy.log(test) / sympy.log(3)).evalf(subs={test: 1}))
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 1442, in evalf
    result = evalf(self, prec + 4, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 1309, in evalf
    r = rf(x, prec, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 410, in evalf_ceiling
    return get_integer_part(expr.args[0], 1, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 400, in get_integer_part
    re_, re_acc = calc_part(re(expr, evaluate=False), ire)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 356, in calc_part
    re_im, size, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 1309, in evalf
    r = rf(x, prec, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 251, in evalf_re
    return get_complex_part(expr.args[0], 0, prec, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 237, in get_complex_part
    res = evalf(expr, workprec, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 1309, in evalf
    r = rf(x, prec, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 561, in evalf_mul
    arg = evalf(arg, prec, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 1309, in evalf
    r = rf(x, prec, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 678, in evalf_pow
    re, im, re_acc, im_acc = evalf(base, prec + 5, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 1309, in evalf
    r = rf(x, prec, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 847, in evalf_log
    re = mpf_log(mpf_abs(xre), prec, rnd)
  File "/path/to/lib/python3.7/site-packages/mpmath/libmp/libelefun.py", line 736, in mpf_log
    m = -log_agm(to_fixed(x, wp), wp)
  File "/path/to/lib/python3.7/site-packages/mpmath/libmp/libmpf.py", line 518, in to_fixed
    else:           return man >> (-offset)
TypeError: unsupported operand type(s) for >>: 'int' and 'float'
>>> 
```

Using sympy 1.4. Using a variable seems to be required to reproduce this.
