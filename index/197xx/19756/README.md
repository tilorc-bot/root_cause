# 19756: Division changes a structure of Pow

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19756](https://github.com/sympy/sympy/issues/19756) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-07-13 |
| **Updated** | 2020-07-13 |

## Body

`a=Pow(1/Integer(3), x)` is `(1/3)**x`, but `a/2` is `-(3)**(-x)/2`. Why division changes the power?
