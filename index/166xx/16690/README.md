# 16690: simplify(Piecewise) doesn't simplify the conditionals enough

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16690](https://github.com/sympy/sympy/issues/16690) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `logic`, `simplify` |
| **Opened** | 2019-04-19 |
| **Updated** | 2021-08-12 |

## Body

```py
>>> Piecewise((x*y, And(x >= y, Eq(y, 0))), (x, Eq(x, 0)))
⎧x⋅y  for y = 0 ∧ x ≥ y
⎨
⎩ x       for x = 0
>>> simplify(Piecewise((x*y, And(x >= y, Eq(y, 0))), (x, Eq(x, 0))))
{0  for (x = 0 ∨ y = 0) ∧ (x = 0 ∨ x ≥ 0)
>>> simplify_logic(Piecewise((x*y, And(x >= y, Eq(y, 0))), (x, Eq(x, 0))).args[0].args[1])
y = 0 ∧ x ≥ y
``

It could actually be simplified even further to y = 0 ∧ x ≥ 0.
