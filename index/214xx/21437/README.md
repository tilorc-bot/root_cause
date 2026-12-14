# 21437: log(Abs)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21437](https://github.com/sympy/sympy/issues/21437) |
| **State** | open |
| **Labels** | `core.sympify`, `functions` |
| **Opened** | 2021-05-06 |
| **Updated** | 2021-05-19 |

## Body

`log(Abs)` returns `zoo`, but the argument of `log` is `FunctionClass`.
