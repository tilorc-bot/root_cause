# 19127: Please add Min Max and Abs to Latex capability

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19127](https://github.com/sympy/sympy/issues/19127) |
| **State** | open |
| **Labels** | `parsing.latex` |
| **Opened** | 2020-04-15 |
| **Updated** | 2023-08-22 |

## Body

If I understand it correctly, the function Max isn't supported in Sympy Latex. 

For example, in the following code, evalf fails to evaluate the formula correctly (it just returns 𝑚𝑎𝑥):

```python

from sympy.parsing.latex import parse_latex

expr = parse_latex("\max{{\\a},{\\b}}")

expr.evalf(subs={'a': 1, 'b': 0})
```

I find a similar situation with Min and Abs. 

It would be really useful if these key functions were available in Sympy Latex. I hope they can be incorporated into a future release. 

Thanks for building this useful package!
