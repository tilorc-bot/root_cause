# 28323: simplify doesn't remove nontrivial (but solvable) false conditions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28323](https://github.com/sympy/sympy/issues/28323) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `simplify` |
| **Opened** | 2025-08-15 |
| **Updated** | 2025-09-11 |

## Body

As an example, the condition 
$$ y >= 0 & y^3 < -8 $$
doesn't get folded to false in piecewise_fold, but can be folded manually:
```python
>>> from sympy import *
>>> from sympy.abc import y
>>> test = Piecewise( (1, (y>=0) & (y**3 < -8)), (0, True) )
>>> pprint(test)
⎧                3
⎪1  for y ≥ 0 ∧ y  < -8
⎨
⎪0       otherwise
⎩
>>> pprint(piecewise_fold(test))
⎧                3
⎪1  for y ≥ 0 ∧ y  < -8
⎨
⎪0       otherwise
⎩
>>> new_args = [(e, reduce_inequalities(c)) for e, c in test.args]
>>> Piecewise(*new_args)
0
```

Would it be appropriate to add reduce_inequalities to piecewise_fold? If so, I can create a PR.
