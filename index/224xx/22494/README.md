# 22494: Bug: Wrong result latex-parsing \left(, \right)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22494](https://github.com/sympy/sympy/issues/22494) |
| **State** | open |
| **Labels** | `parsing.latex` |
| **Opened** | 2021-11-14 |
| **Updated** | 2021-11-14 |

## Body

The following code

```python
from sympy.parsing.latex import parse_latex
from sympy import latex, pprint
from notations.abc import *

latex_str = '\\left( a b \\right)^{x \\left( c + d \\right)}'
expr = parse_latex(latex_str)
pprint(expr)
latex(expr)
```

should print and return 

```
'\\left(a b\\right)^{x \\left(c + d \\right)}'
```

but it contains an extra "right" in the exponent:

```
'\\left(a b\\right)^{x{\\left(c + dright \\right)}}'
```

sympy version used:  1.9


