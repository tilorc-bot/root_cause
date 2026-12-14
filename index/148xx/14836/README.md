# 14836: Logical operators don't have is_commutative set, subs fails with simultaneous=True

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14836](https://github.com/sympy/sympy/issues/14836) |
| **State** | open |
| **Labels** | `logic` |
| **Opened** | 2018-06-25 |
| **Updated** | 2021-08-11 |

## Body

"And" and "Or" inherit is_commutative, but the other logical operators in sympy.logic.boolalg don't have this field set.

This means that using subs with simultaneous=True and one of those operators as a replacement causes an error - 
`from sympy import *
x, y = symbols('x y')
Nand(x, y).subs({x: Nand(x, y)}, simultaneous=True)`

`Traceback (most recent call last):
  File "<string>", line 1, in <module>
  File "/base/data/home/apps/s~sympy-live-hrd/49.400254913747479351/sympy/sympy/core/basic.py", line 889, in subs
    d = Dummy(commutative=new.is_commutative)
  File "/base/data/home/apps/s~sympy-live-hrd/49.400254913747479351/sympy/sympy/core/symbol.py", line 205, in __new__
    cls._sanitize(assumptions, cls)
  File "/base/data/home/apps/s~sympy-live-hrd/49.400254913747479351/sympy/sympy/core/symbol.py", line 65, in _sanitize
    '%scommutativity must be True or False.' % whose)
ValueError: Dummy commutativity must be True or False.`

Discovered by user6655984 in stackoverflow, more details [here](https://stackoverflow.com/questions/51013093/simultaneous-replacement-of-sympy-logic-function)
