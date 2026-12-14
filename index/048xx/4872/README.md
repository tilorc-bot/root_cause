# 4872: rebuilding expressions with += or *= is costly

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4872](https://github.com/sympy/sympy/issues/4872) |
| **State** | open |
| **Labels** | `Bug`, `Code quality`, `Performance`, `imported` |
| **Opened** | 2009-12-19 |
| **Updated** | 2021-11-19 |

## Body

```
When I last checked, doing something like Add(*args) is significantly
faster than rebuilding the sum like

total = S.Zero
for a in args:
  ...
  total += foo

Instead, try

total = []
for a in args:
  ...
  total.append(a)
total = Add(*total)

The Add and Mul do the right thing with null lists so you don't have to
worry about that:

>>> nil=[]
>>> Add(*nil)
0
>>> Mul(*nil)
1


This is akin to the string building speedup that one gets when using
delim.join(string_pieces) rather than adding a string piece and delimiter
with the "+" operator.

I've made some changes in routines recently and saw the test run time go
from 900 seconds back down to 650 seconds. Perhaps the change happened
elsewhere, but this is something perhaps to look into.  The most recent
place in the code where I saw some of this happening was in the trig
simplification code.
```

Original issue for #4872: http://code.google.com/p/sympy/issues/detail?id=1773
Original author: https://code.google.com/u/117933771799683895267/
Original owner: https://code.google.com/u/117933771799683895267/

