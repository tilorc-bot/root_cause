# 13552: incorrect density calculation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13552](https://github.com/sympy/sympy/issues/13552) |
| **State** | open |
| **Labels** | `plotting`, `stats` |
| **Opened** | 2017-10-30 |
| **Updated** | 2019-02-28 |

## Body

The following code

from sympy.stats import *
from sympy import symbols
from sympy.plotting import *
import sympy
print(sympy.__version__)
mixed =  Uniform("u1",-1,1) +  Uniform("u2",-1,1)
x = symbols("x")
d = density(mixed)(x)
plot(d, (x, -3, 3))

works incorrectly in sympy 1.1.1. It gives the following incorrect plot:
![index](https://user-images.githubusercontent.com/5690921/32178421-f421bbbe-bd8c-11e7-9a71-9eb0093d69af.png)



