# 20598: Use stdlib and gmpy implementations of rationals

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20598](https://github.com/sympy/sympy/issues/20598) |
| **State** | open |
| **Labels** | `core`, `polys` |
| **Opened** | 2020-12-13 |
| **Updated** | 2021-08-20 |

## Body

There are two implementations of rational numbers in sympy: Rational (which is Basic) and PythonRational (QQ in the poly domains). When gmpy2 is installed the poly domains will use mpq instead which is significantly faster. 

The Python stdlib has the fractions module which provides the Fraction type. This is well maintained and optimised as a pure Python implementation. The gmpy implementation is in C and is much faster and should be used when possible. There is no need for sympy to reimplement rationals like this when they are both well implemented in pure Python in the stdlib and better implemented in C in an optional dependency.

We should have a compatibility module somewhere that checks for the existence of gmpy2 and uses either mpq or Fraction as an implementation of rationals. That should then be used both by the poly domains and also by Rational. Each Rational instance would internally hold a Fraction/mpz instance and use that for all calculations. The poly domains should just use mpz/Fraction directly as the instances for QQ.

Here are some timings for Fraction, PythonRational, gmpy2 and Rational:
```python
# timefrac.py

from fractions import Fraction
from sympy.polys.domains.pythonrational import PythonRational
from sympy import Rational
from gmpy2 import mpq
from random import randrange as R

nums = [(R(100), R(1, 10)) for _ in range(500)]
nums_frac = [Fraction(n, d) for n, d in nums]
nums_pr = [PythonRational(n, d) for n, d in nums]
nums_rational = [Rational(n, d) for n, d in nums]
nums_gmpy = [mpq(n, d) for n, d in nums]

def time_frac(n):
    return sum(nums_frac[:n])

def time_pr(n):
    return sum(nums_pr[:n])

def time_rational(n):
    return sum(nums_rational[:n])

def time_gmpy(n):
    return sum(nums_gmpy[:n])
```
Running those with timeit:
```console
$ python -m timeit -s 'from timefrac import time_frac' 'time_frac(500)'
200 loops, best of 5: 1.58 msec per loop
$ python -m timeit -s 'from timefrac import time_pr' 'time_pr(500)'
100 loops, best of 5: 2.19 msec per loop
$ python -m timeit -s 'from timefrac import time_rational' 'time_rational(500)'
50 loops, best of 5: 4.17 msec per loop
$ python -m timeit -s 'from timefrac import time_gmpy' 'time_gmpy(500)'
5000 loops, best of 5: 89.3 usec per loop
```
So gmpy2 is clearly fastest and should be used when available. The stdlib fractions module is faster than both PythonRational and Rational and should clearly be the preferred option when gmpy2 is not installed.

Of course a Rational class that holds a Fraction internally will still be slower than the others. Chances are this will be a small speed up but the real advantage is in not needing to maintain the code for the implementation.
