# 11812: Functions should not ignore assumptions and contexts (like sets)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11812](https://github.com/sympy/sympy/issues/11812) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2016-11-06 |
| **Updated** | 2019-03-13 |

## Body

From https://github.com/sympy/sympy/issues/11731

Hi all, well some examples:

```
>>> y = Symbols("y", integer=True)
>>> limit(cos(y*pi/2), y, oo)
<-1, 1>
>>> (y**2).subs(y, 0.1)
0.0100000000000000
```

In the first example y should be ```Or(-1, 0, 1)``` or similar because it oscillates in that numbers.
In the second example y can't be 0.1, is restricted to be a integer.

To solve this issue would be nice 2 things:
 - [ ] collection of tests to check this in different contexts and assumptions
 - [ ] Fix examples posted here

Thx. Cya.
