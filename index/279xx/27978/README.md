# 27978: parse_latex fails to parse  \mathrm{d} in r"\int_a^b x^2 \, \mathrm{d}x"

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27978](https://github.com/sympy/sympy/issues/27978) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-04-22 |
| **Updated** | 2026-03-06 |

## Body

```py
from sympy.parsing.latex import parse_latex
from sympy.abc import x
from IPython.display import display
display(parse_latex(r'\int_a^b x^2\, \mathrm{d}x'))
```

`parse_latex` fails to parse  `\mathrm{d}` in `r"\int_a^b x^2 \, \mathrm{d}x"`. It should NOT produce the following:

![Image](https://github.com/user-attachments/assets/e2d1ca8b-b930-4e30-8191-d7e259ae295c)
