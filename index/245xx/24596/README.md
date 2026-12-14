# 24596: Powers of undefined functions shouldn't print as f^2(x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24596](https://github.com/sympy/sympy/issues/24596) |
| **State** | open |
| **Labels** | `printing`, `printing.latex`, `printing.pretty` |
| **Opened** | 2023-01-25 |
| **Updated** | 2023-10-16 |

## Body

This is the current behavior:

```py
>>> func = Function('func')
>>> pprint(func(x)**2)
    2
func (x)
>>> latex(func(x)**2)
'\\operatorname{func}^{2}{\\left(x \\right)}
```

IMO, this notation should only be used for functions where the notation is regularly used, e.g., trig functions. For arbitrary functions, it just makes things harder to scan, or even worse, it may appear mean something different. While it's true that the alternative involves a lot more parentheses, I think it's clearer what it means. We could do `f(x)^2` but that may be ambiguous and itself hard to scan.

The pretty printer will eventually move the exponent outside, but the LaTeX printer doesn't seem to:

```py
>>> latex(func(x)**((n+1)/n))
'\\operatorname{func}^{\\frac{n + 1}{n}}{\\left(x \\right)}'
>>> pprint(func(x)**((n+1)/n))
         n + 1
         ─────
           n
(func(x))
```
