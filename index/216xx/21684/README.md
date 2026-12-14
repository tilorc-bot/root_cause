# 21684: Print hangs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21684](https://github.com/sympy/sympy/issues/21684) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2021-06-29 |
| **Updated** | 2026-11-03 |

## Body

`(2**(2**x)).xreplace({x:23})` is evaluated fast, but printing hangs.
