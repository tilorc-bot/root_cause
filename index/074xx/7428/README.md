# 7428: Ability to shrink latex output.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7428](https://github.com/sympy/sympy/issues/7428) |
| **State** | open |
| **Labels** | `IPython`, `printing.latex` |
| **Opened** | 2014-04-22 |
| **Updated** | 2019-04-07 |

## Body

This is a handy function for ipython notebooks:

``` python
from IPython.display import Latex
def shrink_latex(expr, tiny=False):
    if tiny:
        size='\\tiny'
    else:
        size='\\small'
    return Latex('$'+size+sympy.latex(expr)+'$')
```

