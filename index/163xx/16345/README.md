# 16345: not_empty_in makes unchecked assumptions about its input

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16345](https://github.com/sympy/sympy/issues/16345) |
| **State** | open |
| **Labels** | `calculus` |
| **Opened** | 2019-03-20 |
| **Updated** | 2019-03-26 |

## Body

I noticed this when doing https://github.com/sympy/sympy/pull/16344.

In `not_empty_in`, there is this code: https://github.com/sympy/sympy/blob/f06edf42b003540cd119371440f6c226a63e5c8d/sympy/calculus/util.py#L294-L303

The code assumes that any set that isn't a finite set is an intersection with two arguments, a finite set and another set. It also assumes that the finite set will be the second argument of the intersection. 

If the algorithm can only work in this case, that is fine, but it should check the input to make sure that the object actually is what it thinks it is. Otherwise, it will produce wrong results. 
