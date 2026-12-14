# 27379: Abs(cos) not what it is assumed

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27379](https://github.com/sympy/sympy/issues/27379) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2024-12-17 |
| **Updated** | 2024-12-20 |

## Body

The following integral is calculated incorrectly:

integrate(Abs(cos(x)),(x,-pi/2,0))

According to sympy (version 1.12.1 on mac) this equals -1
Even if Abs(cos(x)) is replaced by sqrt(cos(x)**2) the result remains -1 instead of +1

The same problem does also occur in SymPy Live Shell
