# 16078: integrate((sqrt(sin(x))*cos(x)**5), (x, 0, pi/2)) takes Infinite time

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16078](https://github.com/sympy/sympy/issues/16078) |
| **State** | open |
| **Labels** | `integrals.rubi` |
| **Opened** | 2019-02-26 |
| **Updated** | 2019-05-15 |

## Body

`integrate((sqrt(sin(x))*cos(x)**5), (x, 0, pi/2))` takes Infinite time. The actual result should be `64/231`.
