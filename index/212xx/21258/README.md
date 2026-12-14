# 21258: ConditionSet object not iterable

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21258](https://github.com/sympy/sympy/issues/21258) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2021-04-07 |
| **Updated** | 2021-04-11 |

## Body

I would like to generate a simple set based on a condition to mimic set builder notation, and then enumerate its contents. I tried the following based on an example [in the docs](https://docs.sympy.org/latest/modules/sets.html):

```
from sympy import Symbol, S, ConditionSet
from sympy.abc import x

new_set = ConditionSet(x, x<7, S.Naturals)
iterable = iter(new_set)
print("done")
```

When I run this I get an error:

```
Traceback (most recent call last):
  File "test.py", line 5, in <module>
    iterable = iter(new_set)
TypeError: 'ConditionSet' object is not iterable
```

Why is it that I cannot enumerate the `ConditionSet` object? It has finite contents so I would assume this should be possible?

Thanks

