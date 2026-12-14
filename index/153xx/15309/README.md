# 15309: parse_latex(r'\pi') produces Symbol('pi')

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15309](https://github.com/sympy/sympy/issues/15309) |
| **State** | open |
| **Labels** | `parsing.latex` |
| **Opened** | 2018-09-28 |
| **Updated** | 2020-06-14 |

## Body

```py
>>> from sympy.parsing.latex import parse_latex
>>> parse_latex(r'\pi')
pi
>>> type(parse_latex(r'\pi'))
<class 'sympy.core.symbol.Symbol'>
```

It should probably use the sympy namespace to convert symbols, similar to `sympify`. 
