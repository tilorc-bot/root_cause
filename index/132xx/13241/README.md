# 13241: rubi_integrate takes over 2min to import

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13241](https://github.com/sympy/sympy/issues/13241) |
| **State** | open |
| **Labels** | `integrals.rubi` |
| **Opened** | 2017-09-02 |
| **Updated** | 2019-03-13 |

## Body

Here is a test case with the current master (96074807d8d003dbd83198d82ee0d5b16390709d) using `isympy`:
```
In [1]: %time from sympy.integrals.rubi.rubi import rubi_integrate
CPU times: user 2min 7s, sys: 160 ms, total: 2min 7s
Wall time: 2min 7s
```
