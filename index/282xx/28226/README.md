# 28226: Should SeqFormula compare not equal to itself

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28226](https://github.com/sympy/sympy/issues/28226) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-07-09 |
| **Updated** | 2025-07-09 |

## Body

`sympy.SeqFormula(0) == sympy.SeqFormula(0)` gives `False`.  Should this be changed?
