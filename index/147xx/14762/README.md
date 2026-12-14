# 14762: Simplification Error for logarithm

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14762](https://github.com/sympy/sympy/issues/14762) |
| **State** | open |
| **Labels** | `core`, `functions` |
| **Opened** | 2018-06-01 |
| **Updated** | 2019-02-10 |

## Body

`log(x,x)` simplifies to `1` which eliminate constraint that `x` have to be bigger then zero and not equal to 1 in real domain computation.
Is there a way to fix this, or change behavior to make evaluations in real domain.

Thank.
