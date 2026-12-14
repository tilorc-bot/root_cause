# 23551: Support parsing \text and \mathrm forms of differential operator

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23551](https://github.com/sympy/sympy/issues/23551) |
| **State** | open |
| **Labels** | `parsing.latex` |
| **Opened** | 2022-05-28 |
| **Updated** | 2023-08-15 |

## Body

This is a "dual" issue of #23226 

$\int x dx$
$\int x \text{d}x$
$\int x \mathrm{d}x$
```py
>>> from sympy.parsing.latex import parse_latex
>>> parse_latex(r'\int x dx')
Integral(x, x)
>>> parse_latex(r'\int x dx')
Integral(x, x)
>>> parse_latex(r'\int x \text{d}x')
Integral(x*(text*(d*x)), x)
>>> parse_latex(r'\int x \mathrm{d}x')
Integral(x*(mathrm*(d*x)), x)
```
