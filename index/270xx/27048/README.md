# 27048: Order term does not simplify with terms containing log

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27048](https://github.com/sympy/sympy/issues/27048) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2024-09-09 |
| **Updated** | 2026-03-05 |

## Body

BTW, there seems to be some issue with the O object. Naively, I would expect the two commands that follow to give the same output, but that is not the case.
```
In [4]: O(x) + O(x*log(x))
Out[4]: O(x⋅log(x))

In [5]: O(x*log(x) + x)
Out[5]: O(x⋅(log(x) + 1))
```
I only noticed this because I was trying to get the right form of the O(...) terms on the RHS of the tests.

_Originally posted by @Kishore96in in [#25644comments](https://github.com/sympy/sympy/pull/25664#issuecomment-2336631068)_
