# 12292: Fatal Python error: Cannot recover from stack overflow

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12292](https://github.com/sympy/sympy/issues/12292) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2017-03-11 |
| **Updated** | 2019-03-12 |

## Body

Happens when executing this:
```
 mak  ~  python3
Python 3.5.2 (default, Sep 14 2016, 11:28:32) 
[GCC 6.2.1 20160901 (Red Hat 6.2.1-1)] on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> from sympy import *
>>> var('x')
x
>>> f = diff(floor(x), x)
>>> f
Derivative(floor(x), x)
>>> N(f.subs(x, 3))
Fatal Python error: Cannot recover from stack overflow.

Current thread 0x00007f6fded09700 (most recent call first):
  File "/usr/lib/python3.5/site-packages/sympy/core/basic.py", line 299 in __eq__
  File "/usr/lib/python3.5/site-packages/sympy/core/cache.py", line 93 in wrapper
  File "/usr/lib/python3.5/site-packages/sympy/core/expr.py", line 141 in __mul__
  File "/usr/lib/python3.5/site-packages/sympy/core/decorators.py", line 118 in binary_op_wrapper
  File "/usr/lib/python3.5/site-packages/sympy/core/decorators.py", line 77 in __sympifyit_wrapper
  File "/usr/lib/python3.5/site-packages/sympy/core/function.py", line 520 in _eval_derivative
  File "/usr/lib/python3.5/site-packages/sympy/core/function.py", line 1143 in __new__
  File "/usr/lib/python3.5/site-packages/sympy/core/function.py", line 1273 in doit
  File "/usr/lib/python3.5/site-packages/sympy/core/function.py", line 1571 in doit
  File "/usr/lib/python3.5/site-packages/sympy/core/function.py", line 1574 in evalf
  File "/usr/lib/python3.5/site-packages/sympy/core/function.py", line 1574 in evalf
  File "/usr/lib/python3.5/site-packages/sympy/core/function.py", line 1574 in evalf
  File "/usr/lib/python3.5/site-packages/sympy/core/function.py", line 1574 in evalf
  File "/usr/lib/python3.5/site-packages/sympy/core/function.py", line 1574 in evalf
  File "/usr/lib/python3.5/site-packages/sympy/core/function.py", line 1574 in evalf
  File "/usr/lib/python3.5/site-packages/sympy/core/function.py", line 1574 in evalf
  File "/usr/lib/python3.5/site-packages/sympy/core/function.py", line 1574 in evalf
...
  File "/usr/lib/python3.5/site-packages/sympy/core/function.py", line 1574 in evalf
  File "/usr/lib/python3.5/site-packages/sympy/core/function.py", line 1574 in evalf
  File "/usr/lib/python3.5/site-packages/sympy/core/function.py", line 1574 in evalf
  File "/usr/lib/python3.5/site-packages/sympy/core/function.py", line 1574 in evalf
  File "/usr/lib/python3.5/site-packages/sympy/core/function.py", line 1574 in evalf
  File "/usr/lib/python3.5/site-packages/sympy/core/function.py", line 1574 in evalf
  ...
Aborted (core dumped)
```
