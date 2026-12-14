# 20694: ValueError: Abs(1*1) is not an integer

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20694](https://github.com/sympy/sympy/issues/20694) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2020-12-29 |
| **Updated** | 2021-01-23 |

## Body


```python
from sympy.abc import x
from sympy import sqrt, cbrt, evaluate
from sympy import __version__
__version__
'1.7.1'
with evaluate(False):
    (sqrt(9+2*x)-5)/(cbrt(x)-2)
```

```
>>> from sympy.abc import x
>>> from sympy import sqrt, cbrt, evaluate
>>> from sympy import __version__
>>> __version__
'1.7.1'
>>> with evaluate(False):
...     (sqrt(9+2*x)-5)/(cbrt(x)-2)
... 
Traceback (most recent call last):
  File "/home/satels/workenvs/krcore/lib/python3.8/site-packages/sympy/core/compatibility.py", line 373, in as_int
    return operator.index(n)
TypeError: 'Abs' object cannot be interpreted as an integer

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "<stdin>", line 2, in <module>
  File "/home/satels/workenvs/krcore/lib/python3.8/site-packages/sympy/functions/elementary/miscellaneous.py", line 208, in cbrt
    return Pow(arg, Rational(1, 3), evaluate=evaluate)
  File "/home/satels/workenvs/krcore/lib/python3.8/site-packages/sympy/core/cache.py", line 72, in wrapper
    retval = cfunc(*args, **kwargs)
  File "/home/satels/workenvs/krcore/lib/python3.8/site-packages/sympy/core/numbers.py", line 1664, in __new__
    gcd = igcd(abs(p), q)
  File "/home/satels/workenvs/krcore/lib/python3.8/site-packages/sympy/core/numbers.py", line 252, in igcd
    args_temp = [abs(as_int(i)) for i in args]
  File "/home/satels/workenvs/krcore/lib/python3.8/site-packages/sympy/core/numbers.py", line 252, in <listcomp>
    args_temp = [abs(as_int(i)) for i in args]
  File "/home/satels/workenvs/krcore/lib/python3.8/site-packages/sympy/core/compatibility.py", line 375, in as_int
    raise ValueError('%s is not an integer' % (n,))
ValueError: Abs(1*1) is not an integer
```
