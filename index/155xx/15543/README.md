# 15543: rubi_integrate in sympy 1.3 fails to integrate x w.r.t x

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15543](https://github.com/sympy/sympy/issues/15543) |
| **State** | open |
| **Labels** | `integrals.rubi` |
| **Opened** | 2018-11-25 |
| **Updated** | 2018-11-27 |

## Body

I hope this is the right place to report an issue with the command  rubi_integrate in sympy 1.3.

I am using it with Python version 3.7, and it fails to integrate x for some reason. It returns unevaluated.

```
>which python
/opt/anaconda/bin/python

>python --version
Python 3.7.0

>python
Python 3.7.0 (default, Jun 28 2018, 13:15:42) 
[GCC 7.2.0] :: Anaconda, Inc. on linux
>>> import sympy
>>> sympy.__version__
'1.3'
>>> from sympy import *
>>> from sympy.integrals.rubi.rubi import rubi_integrate 
>>> x=symbols('x')
>>> rubi_integrate(x,x)
      Integral(x, x)
```
On Linux Manjaro 18

Thank you
--Nasser

