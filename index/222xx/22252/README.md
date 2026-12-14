# 22252: Deprecation of  extract_leading_order() of core/add.py

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22252](https://github.com/sympy/sympy/issues/22252) |
| **State** | open |
| **Labels** | `Deprecation Removal`, `core`, `series` |
| **Opened** | 2021-10-11 |
| **Updated** | 2021-10-14 |

## Body

The `extract_leading_order` method of `core/add.py` is being deprecated as discussed in #22247 . Reason being that:
1) It is buggy and even after trying to improve it in the above Pr to address few cases, it won't be that challenging to think of cases where it might fail to give correct output , hence it is fragile .
2) As pointed out in the discussion , good amount of work has been done on the `as_leading_term ` method lately ,hence it should be used in place of `extract_leading_order`  which is only used by the `series` module in `order.py` that too just once  , hence would ensure consistency in the code.

This also serves as the deprecation removal tracking issue.
