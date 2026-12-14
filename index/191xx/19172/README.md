# 19172: match function cannot match the division pattern

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19172](https://github.com/sympy/sympy/issues/19172) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-04-23 |
| **Updated** | 2020-04-23 |

## Body

`a = symbols('a ', cls=Wild)`
`pattern = -cos(a)/(tan(a) - 1)`
`expr = -cos(theta)/(tan(theta) - 1)`
`res = expr.match(pattern)`
why res is None? 
