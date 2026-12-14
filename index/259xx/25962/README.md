# 25962: parse_latex_lark _ambig

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25962](https://github.com/sympy/sympy/issues/25962) |
| **State** | open |
| **Labels** | `parsing.latex` |
| **Opened** | 2023-12-06 |
| **Updated** | 2024-01-25 |

## Body

``` python
parse_latex_lark(r"\sin(x)+23")
```
``` python
Tree('_ambig', [sin(x + 23), sin(x) + 23])
```

