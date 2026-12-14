# 28641: Derivative and subs with matrix expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28641](https://github.com/sympy/sympy/issues/28641) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2025-11-23 |
| **Updated** | 2025-12-18 |

## Body

```python
In [24]: i = Derivative(expr, A)

In [25]: i
Out[25]:
∂ ⎛│ j│⎞
──⎝│A │⎠
∂A

In [26]: i.subs(j, 3)
...
TypeError: MatPow base should be a matrix
```

Probably something wrong with `_eval_subs`.
