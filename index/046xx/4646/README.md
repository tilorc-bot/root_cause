# 4646: Integer class problems in functions 'abs', 'mod'/'rmod'.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4646](https://github.com/sympy/sympy/issues/4646) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2009-07-23 |
| **Updated** | 2021-11-19 |

## Body

```
Hi,
I'm looking at the sympy code (git commit from Fri Jul 17, bce91d...b5a1a4)
and the sympy/core/numbers.Integer class more precisely.

It looks like some of the methods are "badly" implemented:

for example, __abs__ returns "self" rather than a new Integer(self.p) !
this can lead to terrible things since objects are not really immutable:
try this:
x = Integer(2)
y = abs(x)     [we expect y to hold Integer(2) right ?]
x.p = -1       [should be forbidden, but strange things can happen]
y              [surprise...]
=> -1

it's possible to make an instance really immutable, but sympy Integer
are not. Anyway, an "action" on any object must always return a new
instance, possibly a copy of itself, not itself.

also the __mod__ method returns a python int: this is inconsistent with
expected behaviour of getting an expression (Integer) ?!

last thing: it would be nice to use the self.__class__ rather than Integer
in all the __add__/__sub__/etc functions so that if someone using sympy
needs to build a class that inherits from Integer he can reuse the methods
from Integer while still obtaining an instance of his new class.

thx
axel
```

Original issue for #4646: http://code.google.com/p/sympy/issues/detail?id=1547
Original author: https://code.google.com/u/101411429488135606752/

