# 26220: parse_latex fails on "d \cdot 2"

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26220](https://github.com/sympy/sympy/issues/26220) |
| **State** | open |
| **Labels** | `parsing.latex` |
| **Opened** | 2024-02-11 |
| **Updated** | 2024-02-28 |

## Body

Not sure why this is happening:
```
>>> from sympy.parsing.latex import parse_latex
>>> parse_latex(r"c \cdot 2")
c*2
>>> parse_latex(r"2 \cdot d") 
2*d
>>> parse_latex(r"d \cdot 2") 
dcdot*2
```

Any ideas?

