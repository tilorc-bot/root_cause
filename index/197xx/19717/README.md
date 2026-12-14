# 19717: Wrong result in Piecewise

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19717](https://github.com/sympy/sympy/issues/19717) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise` |
| **Opened** | 2020-07-06 |
| **Updated** | 2020-07-06 |

## Body

Please consider the following example:
```
from sympy.abc import x
from sympy import Piecewise
from sympy import Intersection
from sympy import solveset
from sympy import S
e = Piecewise((0.005, (x+2) <= 0.0100), (0.02, ((x+2) > 0.0100) & ((x+2) <= 0.0300)) )
e2 = Piecewise((0.005, (x+2) <= 0.0100), (0.02, (x+2) > 0.0100) )
e3 = Piecewise((0.005, x <= -1.99), (0.02, (x > -1.99) & (x <= -1.97)) )

# prints 0.005 as expected
print e.subs(x, -2.00)

# should print 0.005 but prints nan
print e.subs(x, -1.99)

# prints 0.02 as expected
print e.subs(x, -1.98)


# prints 0.005 as expected
print e2.subs(x, -2.00)

# should print 0.005 but prints 0.02
print e2.subs(x, -1.99)

# prints 0.02 as expected
print e2.subs(x, -1.98)



# prints 0.005 as expected
print e3.subs(x, -2.00)

# should print 0.005 and does
print e3.subs(x, -1.99)

# prints 0.02 as expected
print e3.subs(x, -1.98)
```
on a python 2.7.16 this executes to the following output:
```
python questions.py 
0.00500000000000000
nan
0.0200000000000000
0.00500000000000000
0.0200000000000000
0.0200000000000000
0.00500000000000000
0.00500000000000000
0.0200000000000000
```
The `e3` case is clear to me, it's about numerical stability, but `e` and `e2` should not give wrong results?
