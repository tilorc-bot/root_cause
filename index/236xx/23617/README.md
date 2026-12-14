# 23617: LaTeX dot/ddot/dddot/ddddot support

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23617](https://github.com/sympy/sympy/issues/23617) |
| **State** | open |
| **Labels** | `parsing.latex` |
| **Opened** | 2022-06-11 |
| **Updated** | 2022-06-14 |

## Body

Hi, all

I was working on some simple (okay, general relativity, but nothing in the equations I'm working with is _too_ complicated) equations, and noticed some weirdness with the handling of `\dot{x}` and friends. For example, with the following sample code:

```python
from sympy.parsing.latex import parse_latex
from sympy import *

eq = r'\dot{x} = 1'
expr = parse_latex(eq)
print(expr)
print(latex(expr))
```

The output is:
```
Eq(dot*x, 1)
dot x = 1
```

The expected output would be where the `dot*x` is an independent variable, rather than multiplication. In addition, the LaTeX output should be `\dot{x}`, however, I'm assuming the incorrect output is caused by the initial parsing issue.

If I were to change the above code to have `\ddot{x}` instead of `\dot{x}`, it would print out:

```
Eq(ddot*x, 1)
\dot{d} x = 1
```

It makes sense how it's getting there, based on the output of the equation directly, however, it still is not correct.

I would love to be able to PR in support for this, however, I'm not entirely sure _where_ this is going wrong, not to mention I don't have enough experience with syntax parsing/ASTs/etc. to understand the core reason it's having issues. Is there a simple fix I could make, like adding a symbol definition somewhere, or is this something lower-level?

Thanks!

