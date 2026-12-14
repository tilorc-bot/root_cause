# 17567: Sympy gives weird complement

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17567](https://github.com/sympy/sympy/issues/17567) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2019-09-02 |
| **Updated** | 2019-09-07 |

## Body

`solveset(log(b/a**x), x)` gives Complement.
How to make sympy output `x=log(b)/log(a)` or how Wolfram `x = (log(b) + 2 i π n)/log(a)` ?
