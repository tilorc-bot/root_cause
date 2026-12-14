# 28031: Replace % string formatting with f-strings throughout the codebase

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28031](https://github.com/sympy/sympy/issues/28031) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-05-04 |
| **Updated** | 2025-08-25 |

## Body

SymPy currently uses the old %-style string formatting in many places. Since Python 3.6 introduced f-strings, we can modernize the codebase by replacing these with [f-strings](https://docs.python.org/3/reference/lexical_analysis.html#f-strings), which are more readable, have better performance than the % operator, and are generally preferred.

Example:
```
raise TypeError("dec must be finite, got %s." % dec)
```
Should become:
```
raise TypeError(f"dec must be finite, got {dec}.")
```
Run this command to locate old-style string formatting:
```
git --no-pager grep -n "%[sdif]" -- "*.py"
```
