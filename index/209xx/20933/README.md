# 20933: Random test failures after new release of mpmath

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20933](https://github.com/sympy/sympy/issues/20933) |
| **State** | open |
| **Labels** | `Testing`, `Uncategorised` |
| **Opened** | 2021-02-10 |
| **Updated** | 2021-02-15 |

## Body

The latest release of mpmath is causing random test failures for sympy:
```
_______ sympy/functions/special/tests/test_elliptic_integrals.py:test_P ________
Traceback (most recent call last):
  File "/home/runner/work/sympy/sympy/sympy/functions/special/tests/test_elliptic_integrals.py", line 158, in test_P
    assert td(P(rx, ry, m), m)
AssertionError
```
These failures show up in CI but to see them locally you need to install the latest version of mpmath with e.g. `pip install -U mpmath`.

Here's a script that demonstrates the problem:
```python
from sympy.testing.randtest import (test_derivative_numerically as td,
                                      random_complex_number as randcplx)
from sympy.functions.special.elliptic_integrals import elliptic_pi as P
from sympy import srepr

from sympy.abc import m

for i in range(10000):
    print(i)
    rx, ry = randcplx(), randcplx()
    assert td(P(rx, ry, m), m), str((srepr(rx), srepr(ry)))
```
The output is (should all be True):
```console
$ python test.py 
0 True
1 True
2 True
3 True
4 True
5 True
6 True
7 True
8 True
9 True
10 True
11 True
12 True
13 True
14 True
15 True
16 True
17 True
18 True
19 True
20 True
21 False
22 True
23 True
24 True
25 True
26 False
27 True
28 True
```
Possibly this is just a bug in mpmath but we need to do something about the test failures on sympy's master branch.

The change in mpmath should be bisected to find the commit in mpmath that has caused this problem.

The other issue I notice is that this script is a lot slower with the newer version of mpmath.
