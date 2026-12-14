# 25541: Sphinx job failing in CI due to duplication of `sympy.sets.sets`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25541](https://github.com/sympy/sympy/issues/25541) |
| **State** | open |
| **Labels** | `CI`, `GitHub Actions` |
| **Opened** | 2023-08-17 |
| **Updated** | 2023-08-17 |

## Body

All Sphinx jobs are failing with the error message `/home/runner/work/sympy/sympy/doc/src/modules/sets.rst:29: WARNING: duplicate object description of sympy.sets.sets, other instance in modules/sets, use :no-index: for one of them`
