# 21491: sympify: don't use `Mul(-1,1)` to represent -1

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21491](https://github.com/sympy/sympy/issues/21491) |
| **State** | open |
| **Labels** | `core.sympify` |
| **Opened** | 2021-05-19 |
| **Updated** | 2021-05-19 |

## Body

In #20875, an issue with printing of unevaluated expressions was raised:
```python
>>> S('y-2',evaluate=False)
y + (-1)*2
```
It might be a processing hack that is producing this. In the `evaluate=True` context this collapses to `Symbol('y') + Integer(-2)` but does not do so in the `evaluate=False` context. 

`sympify` should be fixed to not use this construction or else to figure out how to remove it before returning the result to the call.
