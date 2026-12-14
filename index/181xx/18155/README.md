# 18155: `init_printing()` resulting infinite loop when printing in LaTeX image

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18155](https://github.com/sympy/sympy/issues/18155) |
| **State** | open |
| **Labels** | `interactive`, `printing.latex` |
| **Opened** | 2019-12-28 |
| **Updated** | 2025-04-23 |

## Body

This symptom occurs only in IDE environment such as Spyder or Atom, where the formula image is rendered by latex.

When I start using sympy with `from sympy import *`, everything's just fine. Formulae are shown nicely.

But when I run `init_printing()`, formulae images are not displayed but result an infinite loop.

I believe something is going wrong when sympy tries to use the LaTeX program, which is installed in my computer because:

1. When I do the same job on my labtob, where LaTeX is not installed, nothing goes wrong.

2. When I pass 'mathjax', 'matplotlib', or 'svg' to `use_latex` parameter of `init_printing()`, this symptom does not happen. It only happens when I pass 'png' to it, or when I pass no parameter at all.
