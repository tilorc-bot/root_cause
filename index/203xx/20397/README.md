# 20397: bug in dividing polynomials by module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20397](https://github.com/sympy/sympy/issues/20397) |
| **State** | open |
| **Labels** | `Documentation`, `polys` |
| **Opened** | 2020-11-08 |
| **Updated** | 2020-12-21 |

## Body

```
In [10]: from sympy import prem, pquo
    ...: from sympy.abc import x
    ...: !pip show sympy
Name: sympy
Version: 1.6.2
Summary: Computer algebra system (CAS) in Python
Home-page: https://sympy.org
Author: SymPy development team
Author-email: sympy@googlegroups.com
License: BSD
Location: /home/maria/Desktop/env_p3.8/lib/python3.8/site-packages
Requires: mpmath
Required-by: 

In [11]: def count(f, g, modulus):
    ...:     print(f"quotient = {pquo(f, g, modulus=modulus)}")
    ...:     print(f"remainder= {prem(f, g, modulus=modulus)}")
    ...: 
    ...: count(x**2+x+3, 2*x+2, modulus=7)
quotient = 2*x
remainder= -2
```
Вut right answer is:
```
quotient = 4*x 
remainder= 3  # or =-4, assuming that (-4 mod 7) = 3
```
 That is, the output is not multiplied by ``2`` - the coefficient of the second polynomial
