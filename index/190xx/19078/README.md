# 19078: Inconsistencies in `subs`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19078](https://github.com/sympy/sympy/issues/19078) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-04-06 |
| **Updated** | 2020-04-06 |

## Body

The following examples show inconsistencies of `subs`,
```python
>>> (x*y).subs({y: z, z: t, t: 2}) # Expected 2*x
t⋅x
>>> exp(x/2 + y).subs({exp(y + 1): 2, x: 2}) # Expected 2
 y + 1
ℯ     
>>> l = [(sin(x), 2), (x, 1)]
>>> (sin(x)).subs(l)
2
>>> (sin(x)).subs(dict(l))
2
>>> sin(x).subs(reversed(l)) # Expected 2 but sin(1) looks fine too.
sin(1)
>>> l = [(x, 3), (y, x**2)]
>>> (x + y).subs(reversed(l))
12
>>> (x + y).subs(l) # Expected 12
 2    
x  + 3
>>> l = [(y, z + 2), (1 + z, 5), (z, 2)]
>>> (y - 1 + 3*x).subs(l) # Expected 5*x + 5
3⋅x + 5
```
Examples taken from https://github.com/sympy/sympy/pull/11372
