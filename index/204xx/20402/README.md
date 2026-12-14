# 20402: simplify does not simplify Abs(cos(x))*sign(cos(x)) to cos(x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20402](https://github.com/sympy/sympy/issues/20402) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-11-09 |
| **Updated** | 2021-01-15 |

## Body

`simplify(Abs(x)*sign(x))`  # Returns: **x**. Successful!
`simplify(Abs(cos(x))*sign(cos(x)))`  # Does not return: **cos(x)**. Unsuccessful!
