# 14114: exp(I*pi/4) is not evaluated

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14114](https://github.com/sympy/sympy/issues/14114) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2018-02-08 |
| **Updated** | 2019-02-27 |

## Body

`>>> exp(I*pi/2)`
`I`

`>>> exp(I*pi/4)`
`exp(I*pi/4)`

`>>> Sum((exp(pi*I/2)/2)**n, (n, 0, oo)).doit()`
`4/5 + 2*I/5`

`>>> Sum((exp(pi*I/4)/2)**n, (n, 0, oo)).doit()`
`Sum((exp(I*pi/4)/2)**n, (n, 0, oo))`
