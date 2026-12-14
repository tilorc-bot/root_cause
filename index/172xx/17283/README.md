# 17283: Eq in condition of Piecewise might be redundant

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17283](https://github.com/sympy/sympy/issues/17283) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `simplify` |
| **Opened** | 2019-07-27 |
| **Updated** | 2022-08-22 |

## Body

```python
>>> eq=Piecewise((0, x <= 1), (1, Eq(x, -oo)), (2, True))
>>> simplify(eq)
Piecewise((0, x <= 1), (1, Eq(x, -oo)), (2, True))
```
The result should be `Piecewise((0, x <= 1), (2, True))`: if a condition is an equality sets a previous condition to True then it is redundant. This easy case should probably be removed at instantiation.

(identified [here](https://github.com/sympy/sympy/pull/17146#discussion_r307968690))
