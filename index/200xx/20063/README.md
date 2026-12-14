# 20063: sympy.TableForm produces invalid math-mode latex

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20063](https://github.com/sympy/sympy/issues/20063) |
| **State** | open |
| **Labels** | `Bug`, `printing.latex` |
| **Opened** | 2020-09-09 |
| **Updated** | 2026-02-13 |

## Body

The contract of `LatexPrinter`'s `_latex` method is to return math-mode latex. However, for `TableForm` it returns in text mode, which leads to invalid latex for code like
```python
from sympy import latex, TableForm

t = TableForm([[1, 2]])
latex([t])
```
which gives
```latex
\left[ \begin{tabular}{l l}
$1$ & $2$ \\
\end{tabular}\right]
```
Note that `\left` and `\right` are only legal inside math-mode
