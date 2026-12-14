# 20300: [Problem]convert to latex

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20300](https://github.com/sympy/sympy/issues/20300) |
| **State** | open |
| **Labels** | `printing`, `printing.latex`, `printing.pretty`, `unevaluated` |
| **Opened** | 2020-10-20 |
| **Updated** | 2021-12-31 |

## Body

```python
text = "5-(-4)"
expr = sympify(text, evaluate=False)
print(latex(expr))
```

output:  5 - -4
Should be:  5 - (-4) ?
