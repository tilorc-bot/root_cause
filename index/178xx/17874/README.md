# 17874: LaTeXParsingError expected to be thrown for (3-9) (5-15

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17874](https://github.com/sympy/sympy/issues/17874) |
| **State** | open |
| **Labels** | `parsing.latex` |
| **Opened** | 2019-11-11 |
| **Updated** | 2023-09-12 |

## Body

Having latex2sympy integrated is fantastic. Though a developer reported a minor issue where closing brackets cause expressions to not be evaluated correctly.

For example (3-9) (5-15 evaluates to -6. Vs throwing a LaTeXParsingError or returning 60
