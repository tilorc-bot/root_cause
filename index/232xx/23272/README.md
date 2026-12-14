# 23272: `.count_ops()` often breaks for sets

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23272](https://github.com/sympy/sympy/issues/23272) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2022-03-22 |
| **Updated** | 2022-09-27 |

## Body

```python
from sympy import *
from sympy.abc import x

ImageSet(Lambda(x, x**2), ConditionSet(x, x > 3, Reals)).count_ops()
```
This gives an error:
```python
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/usr/lib/python3.10/site-packages/sympy/core/basic.py", line 1732, in count_ops
    return count_ops(self, visual)
  File "/usr/lib/python3.10/site-packages/sympy/core/function.py", line 3246, in count_ops
    ops = [count_ops(i, visual=visual) for i in expr]
  File "/usr/lib/python3.10/site-packages/sympy/core/function.py", line 3246, in <listcomp>
    ops = [count_ops(i, visual=visual) for i in expr]
  File "/usr/lib/python3.10/site-packages/sympy/sets/fancysets.py", line 403, in __iter__
    for i in self.base_pset:
  File "/usr/lib/python3.10/site-packages/sympy/utilities/iterables.py", line 293, in iproduct
    for e in iterables[0]:
TypeError: 'ConditionSet' object is not iterable
```
