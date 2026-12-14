# 5136: assert a == a is (almost) never a test of anything

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5136](https://github.com/sympy/sympy/issues/5136) |
| **State** | open |
| **Labels** | `Bug`, `Needs Review`, `Testing`, `imported` |
| **Opened** | 2010-08-24 |
| **Updated** | 2021-11-19 |

## Body

I've done it and I take some comfort in knowing that I'm not the only one that has written a test like
```
assert log(x*y) == log(x*y)
```
The intention behind such an assertion is the hope that `log(x*y)` hasn't become `log(x)*log(y)` without warrant. But, as Aaron reminded me the other day, the above test will always be true. If the expansion happened then both the left and right sides would be the same, e.g.
```
log(x)*log(y) == log(x)*log(y)
```
The test will always be true. The better way to have written such a test would be to assert what you want *not* to be true or to focus on some other way of asserting what you want, e.g.
```
assert log(x*y) != log(x)*log(y) # but the error log(x/y) would pass, too
assert str(log(x*y)) == 'log(x*y)' # a string 'snapshot'
assert log(x*y).args == (x*y,) # but sin(x*y) would pass, too
```
So while the initial test is probably important, it is actually not testing anything and should be re-written.

There is a case where apparently identical expressions would be different:
```
Symbol('x', dummy=1) != Symbol('x', dummy=1)
```
And one would hope (and it is tested, as I recall) that
```
Symbol('x') == Symbol('x')
```
So one must exercise some caution when assuming that a test will or will not always be true.

When we have a 'cleaning up sympy day' the attached file of such tests (89 in 23 files) could be regenerated or used as a starting point.

Original issue for #5136: http://code.google.com/p/sympy/issues/detail?id=2037
Original author: https://code.google.com/u/117933771799683895267/
Original owner: https://code.google.com/u/117933771799683895267/

