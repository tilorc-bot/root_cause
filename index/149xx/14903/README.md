# 14903: log.rewrite(atan) does not work

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14903](https://github.com/sympy/sympy/issues/14903) |
| **State** | open |
| **Labels** | `core`, `simplify` |
| **Opened** | 2018-07-12 |
| **Updated** | 2019-02-09 |

## Body

`atan(x).rewrite(log).rewrite(atan)` does not result in an expression in terms of atan.
