# 25188: Investigate numeric issue of Bird's determinant in test_kane3

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25188](https://github.com/sympy/sympy/issues/25188) |
| **State** | open |
| **Labels** | `matrices`, `physics.mechanics` |
| **Opened** | 2023-05-30 |
| **Updated** | 2025-07-14 |

## Body

In #25179 it was noticed that Bird's algorithm has numeric problems for `test_kane3.py`, when using it as determinant method inside Cramer solve. `Laplace` in contrary did not pose this problem as mentioned in [this comment](https://github.com/sympy/sympy/pull/25179#issuecomment-1566752234). It is most probable that this issue is caused by a division by almost zero of a term which was already in the matrix, but which should have fallen out. Therefore, it is necessary to investigate what division is causing this problem and if and how it can be solved.
