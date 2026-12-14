# 19745: Weird value of a sum

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19745](https://github.com/sympy/sympy/issues/19745) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2020-07-11 |
| **Updated** | 2020-07-11 |

## Body

`Sum(x,(x,1,Integer(3)/2)).doit()` gives `15/8`. How is it calculated and how sympy handles non-integer bounds?
