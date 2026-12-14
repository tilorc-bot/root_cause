# 29680: Latex for f(x) ** 2

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29680](https://github.com/sympy/sympy/issues/29680) |
| **State** | open |
| **Labels** | `printing.latex` |
| **Opened** | 2026-04-13 |
| **Updated** | 2026-04-13 |

## Body

The following code (in Python 3.14.0 with sympy 1.14.0)
```
import sympy as sp
from sympy.printing.latex import LatexPrinter
f = sp.Function('f')
x = sp.symbols('x')
P = LatexPrinter()
P._print(f(x) ** 2)
```
produces `f^{2}{\\left(x \\right)}` (i.e. $f^{2}{\\left(x \\right)}$) but I think it should produce `f{\\left(x \\right)}^2` (i.e. $f{\\left(x \\right)}^2$) instead.  (Equivalent behaviour occurs when displaying the expression in a Jupyter notebook in VS Code, but I have reported it in a form that does not depend on that.)  Notation like $\sin^2(x)$ s traditionally used for $\sin(x)^2$ and similarly for a few other special functions, but for a generic function $f(x)$ the notation $f^2(x)$ should certainly mean $f(f(x))$ rather that $f(x)^2$.

I am a bit confused by the fact that Google Gemini told me that `sympy` produces $f(x)^2$ by default (and explains why that would be the right default), which is not what I am seeing either by experiment or by reading the source code.  

Relevant code is in the file `printing/latex.py` at lines 711 (`_print_Pow()`) and 1014 (`_print_Function()`).  There does not seem to be any configuration option to alter this behaviour.

