# 23875: bisect does not warn when no sign change is detected

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23875](https://github.com/sympy/sympy/issues/23875) |
| **State** | open |
| **Labels** | `solvers` |
| **Opened** | 2022-08-03 |
| **Updated** | 2022-08-04 |

## Body

```python
>>> nsolve(exp(x),(-22,-21), solver='bisect')
-22.0000000000000
>>> sign(exp(-22)*exp(-21))
1
>>> nsolve(x**2-1,x,(2,3),solver='bisect')
Traceback (most recent call last):
...
ValueError: Could not find root within given tolerance. (9.0000000000000000052 > 2.16840434497100886801e-19)
Try another starting point or tweak arguments.
```
In both cases the *first* test should be that the function has different signs. Strictly, however, the boundaries could occur at singularities so the routine should keep track of whether it has ever verified a sign change before reporting that the function does (falsely, as in the first case) or doesn't (as in the second case) have a root in the interval.
