# 19245: Should `Eq(oo, oo)` return True?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19245](https://github.com/sympy/sympy/issues/19245) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-05-03 |
| **Updated** | 2020-05-12 |

## Body

Noticed this recently and saw it again in #14741. 

```
>>> Eq(x,x+1)
False
>>> Eq(oo,oo)
True
>>> oo + 1
oo
```
Either the first case should be unevaluated or else the 2nd case should evaluate to False because of the 3rd case.
