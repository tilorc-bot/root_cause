# 19823: limit((-1)**n/n,n,oo) Result depends on the sign of I

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19823](https://github.com/sympy/sympy/issues/19823) |
| **State** | open |
| **Labels** | `limits` |
| **Opened** | 2020-07-22 |
| **Updated** | 2020-11-05 |

## Body

`limit((-1)**n/n,n,oo)` fails with `Result depends on the sign of I` in gruntz.py. 

Is that a limitation of the Gruntz algorithm or an implementation bug?

`limit_seq((-1)**n/n)` gives 0, as expected
