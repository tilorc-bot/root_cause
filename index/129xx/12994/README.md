# 12994: count_ops() does not work with Piecewise

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12994](https://github.com/sympy/sympy/issues/12994) |
| **State** | open |
| **Labels** | `core`, `functions` |
| **Opened** | 2017-07-18 |
| **Updated** | 2019-03-06 |

## Body

copied from

https://stackoverflow.com/questions/45156771/count-ops-error-anaconda3-lib-site-packages-sympy-core-function-py

>python
Python 3.6.1 |Anaconda custom (64-bit)| (default, May 11 2017, 13:09:58) 
[GCC 4.4.7 20120313 (Red Hat 4.4.7-1)] on linux

>>> from sympy import *
>>> x,n,a=symbols('x n a')
>>> integrand=x**n*ln(a*x)
>>> anti=integrate(integrand,x)
>>> anti

Piecewise((None, Eq(n, -1)), (n*x*x**n*log(a)/(n**2 + 2*n + 1) + 
  n*x*x**n*log(x)/(n**2 + 2*n + 1) + x*x**n*log(a)/(n**2 + 2*n + 1) + 
  x*x**n*log(x)/(n**2 + 2*n + 1) - x*x**n/(n**2 + 2*n + 1), True))

>>> leafCount = count_ops(anti)

Gives

Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/home/me/anaconda3/lib/python3.6/site-packages/sympy/core/function.py", line 2473, in count_ops
    if a.is_Rational:
AttributeError: 'NoneType' object has no attribute 'is_Rational'

Is it possible to make count_ops() work with Piecewise?

