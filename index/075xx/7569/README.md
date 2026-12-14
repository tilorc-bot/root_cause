# 7569: simplify should call expand_complex

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7569](https://github.com/sympy/sympy/issues/7569) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2014-06-06 |
| **Updated** | 2019-12-21 |

## Body

See http://stackoverflow.com/q/24062112/161801 for an example (`simplify(abs(exp(I)))`). `simplify` should call `expand_complex`, which is necessary to get certain kinds of complex simplifications. 

