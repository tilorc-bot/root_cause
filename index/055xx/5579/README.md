# 5579: Lambda erases assumptions on its variables

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5579](https://github.com/sympy/sympy/issues/5579) |
| **State** | open |
| **Labels** | `Bug`, `assumptions`, `imported` |
| **Opened** | 2011-06-12 |
| **Updated** | 2021-11-19 |

## Body

```
>>> x = Symbol('x', real=True)
>>> x.assumptions0
{'commutative': True,
 'complex': True,
 'imaginary': False,
 'negative': False,
 'nonnegative': True,
 'nonpositive': False,
 'nonzero': True,
 'positive': True,
 'real': True,
 'zero': False}
>>> Lambda(x, x)
Lambda(_x, _x)
>>> _.expr.assumptions0
{}
```

Original issue for #5579: http://code.google.com/p/sympy/issues/detail?id=2480
Original author: https://code.google.com/u/115599828448622896355/
Original owner: https://code.google.com/u/115599828448622896355/

