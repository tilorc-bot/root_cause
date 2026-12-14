# 17995: `periodic` function needs more expandability

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17995](https://github.com/sympy/sympy/issues/17995) |
| **State** | open |
| **Labels** | `calculus` |
| **Opened** | 2019-12-03 |
| **Updated** | 2020-12-23 |

## Body

I am making a custom function which has periodicity.
I added `period()` method to it, which emulate trigonometric function's `period()` method.

When trigonometric function is passed, `periodic` function calls `period()` method of it. I think it would be nice for it to call that method (if exists) for every type of arguments. (Or, maybe a method named `_eval_period()` can be introduced)
