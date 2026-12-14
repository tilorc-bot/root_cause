# 17642: TypeError: cannot unpack non-iterable NoneType object with chop=True

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17642](https://github.com/sympy/sympy/issues/17642) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2019-09-23 |
| **Updated** | 2019-09-24 |

## Body

To reproduce this:

```python
import sympy
sympy.floor(sympy.log(sympy.symbols('i'))).evalf(subs={sympy.symbols('i'): 5e-324}, chop=True)
```

Error:

```
Traceback (most recent call last):
    sympy.floor(sympy.log(sympy.symbols('i'))).evalf(subs={sympy.symbols('i'): 5e-324}, chop=True)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 1442, in evalf
    result = evalf(self, prec + 4, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 1309, in evalf
    r = rf(x, prec, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 414, in evalf_floor
    return get_integer_part(expr.args[0], -1, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 315, in get_integer_part
    ire, iim, ire_acc, iim_acc = evalf(expr, assumed_size, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 1309, in evalf
    r = rf(x, prec, options)
  File "/path/to/lib/python3.7/site-packages/sympy/core/evalf.py", line 845, in evalf_log
    imaginary_term = (mpf_cmp(xre, fzero) < 0)
  File "/path/to/lib/python3.7/site-packages/mpmath/libmp/libmpf.py", line 581, in mpf_cmp
    ssign, sman, sexp, sbc = s
TypeError: cannot unpack non-iterable NoneType object
```
