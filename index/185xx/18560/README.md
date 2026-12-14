# 18560: Abstract set

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18560](https://github.com/sympy/sympy/issues/18560) |
| **State** | open |
| **Labels** | `Enhancement`, `sets` |
| **Opened** | 2020-02-03 |
| **Updated** | 2020-02-04 |

## Body

Is there any way to represent abtract sets in Sympy?
``` 
x = Symbol('x')
X = AbstractSet('X')  # Doesn't exist
```

Use cases could be sth. like:
```
set_membership = x in X  # Expecting symbolic representation x \in X here
set_membership.subs(X, FiniteSet(x, y, z))  # True
set_membership.subs(X, FiniteSet(1, 2, 3))  # False

abstract_sum = sympy.Sum(x, x in X)  # Expecting abstract summation here
abstract_sum.subs(X, {1, 5, 6})  # 12
```
