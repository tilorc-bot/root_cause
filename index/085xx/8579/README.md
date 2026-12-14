# 8579: bernfrac truncates floats silently

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8579](https://github.com/sympy/sympy/issues/8579) |
| **State** | open |
| **Labels** | `Could Close`, `external` |
| **Opened** | 2014-12-08 |
| **Updated** | 2019-03-23 |

## Body

Shouldn't `bernfrac` raise when the input is not an integer? Why does it silently ignores it, making it an integer?

