# 27822: sympy.init_printing(order='lex') causes IPython.display.display(sympy.S('1/2')) to run indefinitely

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27822](https://github.com/sympy/sympy/issues/27822) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-03-24 |
| **Updated** | 2025-03-24 |

## Body

```py
from sympy import S, init_printing, latex
from IPython.display import display, Math
# init_printing(order='lex')
display(S("1/2")) # run indefinitely when init_printing(order='lex') is activated.
display(Math(latex(S("1/2"))))
```
