# 15657: Python using sympy 1.3 core dumps when calling rubi_integrate

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15657](https://github.com/sympy/sympy/issues/15657) |
| **State** | open |
| **Labels** | `integrals.rubi` |
| **Opened** | 2018-12-17 |
| **Updated** | 2019-01-21 |

## Body

I am getting an `Aborted (core dumped)` from Python itself when using `rubi_integrate` in `sympy 1.3`

```
>which python
/opt/anaconda/bin/python
>python --version
Python 3.7.0

```

Here are the steps to reproduce it

```
>python
Python 3.7.0 (default, Jun 28 2018, 13:15:42) 
[GCC 7.2.0] :: Anaconda, Inc. on linux
Type "help", "copyright", "credits" or "license" for more information.
>>> from sympy import *
>>> from sympy.integrals.rubi.rubi import rubi_integrate 
>>> d,a,x,r,a,b,c,n,e=symbols('d a x r a b c n e')
>>> rubi_integrate((d+e*x**r)**3*(a+b*ln(c*x**n))/x,x)
Fatal Python error: Cannot recover from stack overflow.

Current thread 0x00007f35940eb740 (most recent call first):
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/core/basic.py", line 321 in __eq__
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/core/expr.py", line 177 in __div__
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/core/decorators.py", line 132 in binary_op_wrapper
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/core/decorators.py", line 91 in __sympifyit_wrapper
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/core/numbers.py", line 697 in __div__
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/core/decorators.py", line 91 in __sympifyit_wrapper
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/core/numbers.py", line 1649 in __div__
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/core/decorators.py", line 91 in __sympifyit_wrapper
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/core/mul.py", line 1074 in _combine_inverse
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/core/operations.py", line 200 in _matches_commutative
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/core/mul.py", line 965 in matches
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/core/operations.py", line 205 in _matches_commutative
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/core/add.py", line 397 in matches
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/core/operations.py", line 217 in _matches_commutative
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/core/add.py", line 397 in matches
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/core/power.py", line 1308 in matches
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/core/operations.py", line 205 in _matches_commutative
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/core/mul.py", line 965 in matches
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/core/operations.py", line 217 in _matches_commutative
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/core/mul.py", line 965 in matches
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/core/operations.py", line 215 in _matches_commutative
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/core/add.py", line 397 in matches
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/core/operations.py", line 205 in _matches_commutative
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/core/add.py", line 397 in matches
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/core/operations.py", line 217 in _matches_commutative
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/core/add.py", line 397 in matches
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/core/basic.py", line 1541 in match
  File "/opt/anaconda/lib/python3.7/site-packages/sympy/integrals/rubi/utility_function.py", line 1836 in CollectReciprocals
  ...
Aborted (core dumped)
>

```
Running on Linux Manjaro 18

Thank you
--Nasser

