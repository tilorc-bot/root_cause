# 19662: Subindices not properly parsed by parse_latex 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19662](https://github.com/sympy/sympy/issues/19662) |
| **State** | open |
| **Labels** | `parsing.latex` |
| **Opened** | 2020-06-28 |
| **Updated** | 2023-08-15 |

## Body

For subindices longer than one character, therefore enclosed in curly braces, parse_latex is trying to parse the subindex, instead of just taking the subindex as it is as part of the symbol name.

If I run

```
from sympy.parsing.latex import parse_latex
from sympy import srepr
expr = parse_latex(r"V_{AB}")
srepr(expr)
```

It yields:

`"Symbol('V_{A*B}')"`

I think it should yield instead:

`"Symbol('V_{AB}')"`

