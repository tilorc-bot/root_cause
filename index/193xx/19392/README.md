# 19392: improving matching for Relationals

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19392](https://github.com/sympy/sympy/issues/19392) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-05-21 |
| **Updated** | 2020-05-23 |

## Body

Matching of Relationals can be improved as reported [here](https://stackoverflow.com/questions/61930194/why-matching-with-wild-on-a-relational-depends-on-order):
```python
from sympy import Wild
from sympy.abc import x,y
p = Wild('X')
(x < y).match(x < p)  # returns None
(y > x).match(p > x)  #succeeds with: {X_: y}
```
