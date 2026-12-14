# 21676: Evaluation issue when using parse_latex

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21676](https://github.com/sympy/sympy/issues/21676) |
| **State** | open |
| **Labels** | `parsing`, `parsing.latex` |
| **Opened** | 2021-06-28 |
| **Updated** | 2021-06-30 |

## Body

When parsing an expression in LaTeX format sympy does not pick up the multiplication:

To reproduce (in sympy 1.8):
````python
import sympy as sp
from sympy.parsing.latex import parse_latex

latex_expr = r"""\eta \left(\sqrt{2-\eta^2} + \eta \right)"""
expr = parse_latex(latex_expr)

expr.evalf(subs={'eta':0.1})
````
yields `eta(eta + sqrt(2 - eta**2))`. 

To circumvent the problem one needs to add an asterisk to the expression, i.e. `\eta * \left(`, to indicate multiplication here but this is not common in LaTeX expressions (especially when importing from other contexts). 


