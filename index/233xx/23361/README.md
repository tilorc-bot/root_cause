# 23361: Matching non-commutative symbols fails

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23361](https://github.com/sympy/sympy/issues/23361) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2022-04-14 |
| **Updated** | 2022-04-15 |

## Body

Consider the following code:
```
import sympy as sp
p1,p2=sp.symbols("p_1 p_2", commutative=True)
print((p1*p2).match(sp.Wild("a")*p2))
p1,p2=sp.symbols("p_1 p_2", commutative=False)
print((p1*p2).match(sp.Wild("a")*p2))
```
The output is then
```
{a_: p_1}
None
```
I would expect non-commutative multiplication to match, too. 
I just started using sympy so I might be missing something. 
