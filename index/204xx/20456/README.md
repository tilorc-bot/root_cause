# 20456: dmp_zz_wang is sometimes slow

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20456](https://github.com/sympy/sympy/issues/20456) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-11-19 |
| **Updated** | 2023-10-26 |

## Body

There is an intermittent test failure on Travis that ultimately boils down to this call to factor being occasionally very slow:
```python
from sympy import *

a0, a1, a2, a3, a4 = symbols('a:5')
_t = Symbol('t')
x = Symbol('x')

expr = (_t**4*a4*x**4 + _t**3*a3*x**3 + _t**2*a2*x**2 + _t*a1*x + a0)**-0.5

import time
start = time.time()
print(factor(expr))
print(time.time() - start)
```
You might need to run this hundreds of times to see the slowness.

I think I have traced this down to `dmp_zz_wang` being slow for some seed values which can be reproducibly demonstrated by controlling the random seed:
```python
from sympy import *

from sympy.polys.factortools import dmp_zz_wang

mpz = ZZ

g = [[[[[[[mpz(1), mpz(0)]]]]], [[[[[]]]]], [[[[[]]]]], [[[[[]]]]], [[[[[]]]]]], [[[[[[mpz(1)], []]]]], [[[[[]]]]], [[[[[]]]]], [[[[[]]]]]], [[[[[[mpz(1)]], [[]]]]], [[[[[]]]]], [[[[[]]]]]], [[[[[[mpz(1)]]], [[[]]]]], [[[[[]]]]]], [[[[[[mpz(1)]]]], [[[[]]]]]]]

import time

for n in range(100):
    start = time.time()
    dmp_zz_wang(g, 6, ZZ, seed=n)
    print('%03d: %.3f seconds' % (n, time.time() - start))
```
This call to `dmp_zz_wang` normally takes around 0.02 seconds but sometimes takes 40 seconds. The output from the script above is:
```
000: 0.026 seconds
001: 0.021 seconds
002: 0.021 seconds
003: 0.029 seconds
004: 43.928 seconds
005: 0.021 seconds
006: 0.019 seconds
007: 0.028 seconds
008: 0.023 seconds
009: 0.023 seconds
010: 0.026 seconds
011: 0.020 seconds
012: 0.019 seconds
013: 0.019 seconds
014: 0.020 seconds
015: 0.019 seconds
016: 42.518 seconds
017: 0.020 seconds
018: 0.018 seconds
019: 0.021 seconds
020: 0.017 seconds
```
It is slow for seed values 4 and 16 and fast for all other seed values up to 704. When it is slow the time is spent in `dmp_zz_wang_hensel_lifting` but this function is not called on the runs where it is fast.

Possibly there can be improvements to the randomised testing in `dmp_zz_wang` that is used before calling `dmp_zz_wang_hensel_lifting` so that it can be avoided more reliably.

Alternatively perhaps the `dmp_zz_wang_hensel_lifting` function can be made faster.
