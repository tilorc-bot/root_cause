# 22305: LaTeX parser evaluates equations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22305](https://github.com/sympy/sympy/issues/22305) |
| **State** | open |
| **Labels** | `parsing.latex` |
| **Opened** | 2021-10-17 |
| **Updated** | 2023-08-15 |

## Body

Sometimes the LaTeX parser evaluates equations. For example:

```py
>>> from sympy.parsing.latex import parse_latex
>>> parse_latex("2x=x+x")
True
```

I would like it to produce an `Eq` object for further analysis. However, it doesn't seem to support `evaluate=False`.
