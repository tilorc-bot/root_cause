# 6717: Assumptions on replacement symbols created by cse

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6717](https://github.com/sympy/sympy/issues/6717) |
| **State** | open |
| **Labels** | `Bug`, `NonCommutative`, `Wrong Result`, `assumptions`, `imported`, `simplify` |
| **Opened** | 2013-02-07 |
| **Updated** | 2021-11-19 |

## Body

```
When cse creates replacement symbols for what it identifies as a common subexpression, it does not preserve the assumptions on that subexpression.

>>> from sympy import cse, symbols
>>> A, B = symbols('A B', commutative=False)
>>> cse(B*A*A + A*A)
([(x0, A**2)], [x0 + x0*B])
>>> cse(B*A*A - A*A*B)
([], [0])

In the above result from cse, B*A*A has been replaced by A*A*B, disregarding the noncommutativity. If you inspect the created x0 symbol, it only has default assumptions on it:

>>> cse(B*A*A + A*A)[0][0][0]
x0
>>> cse(B*A*A + A*A)[0][0][0].assumptions0
{'commutative': True}

Probably that everything we know about the assumptions on the subexpression should be passed on to the created replacement symbol. This is especially important for is_commutative, since it leads to obvious wrong results.
```

Original issue for #6717: http://code.google.com/p/sympy/issues/detail?id=3618
Original author: https://code.google.com/u/102137482174297837682/

