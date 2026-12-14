# 22248: solve running forever

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22248](https://github.com/sympy/sympy/issues/22248) |
| **State** | open |
| **Labels** | `Performance`, `floats`, `solvers.solve` |
| **Opened** | 2021-10-10 |
| **Updated** | 2021-10-10 |

## Body

from fractions import Fraction
from pprint import pprint
from sympy import *
import numpy as np

x = symbols('x')

g = 9.81; y0 =100;  v0 = 55; m = 80; c = 15
y = y0 + (m / c) * (v0 + ((m * g) / c)) * (1 - exp(- (c / m) * x)) - ((m * g) / c) * x
print('Equation:')
print(y)

Output:

Equation:
-52.32*x + 672.373333333333 - 572.373333333333*exp(-0.1875*x)

When I try to solve this using solve, the program runs forever and don't stop, without any error message.

solve(y)





