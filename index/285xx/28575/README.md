# 28575: Latex parser fails to recognize boundaries of the Division symbol

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28575](https://github.com/sympy/sympy/issues/28575) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-11-09 |
| **Updated** | 2025-11-25 |

## Body

Latex parse fails to determine correct arguments of the division "/" symbol.


**Steps to reproduce:**
The following expression produces "log(4/(x + 1), 2)" instead of "log(4, 2) / (x + 1)"
```python
from sympy.parsing.latex import parse_latex
latex = r"""\log_2{4} / (x +1 )"""
expr = parse_latex(latex)

print(expr)
```
**Actual result:**
log(4/(x + 1), 2)

**Expected result:**
log(4, 2) / (x + 1)

For sure, the problem is not in the printing the final result but in the parser itself.

**Additional information:**
Expression like "\frac{\log_2{4}}{(x +1 )}" are parsed absolutely correcly
