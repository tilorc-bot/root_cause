# 19465: Latex parsing of Integral

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19465](https://github.com/sympy/sympy/issues/19465) |
| **State** | open |
| **Labels** | `parsing.latex` |
| **Opened** | 2020-05-30 |
| **Updated** | 2020-12-23 |

## Body

When latex parsing an "Integral" expression (not the result from "integrate", just the integral object), how can the latex parser be told which variable is to be integrated? 

It does not understand the differential of x "\, dx" produced by latex(Integral(exp(x)*cos(x), x)) for example. 

The following example code gives me the error "sympy.parsing.latex.errors.LaTeXParsingError: I don't understand this" when referring to the term "\, dx". I could remove this term but when there are multiple variables it becomes ambiguous


from sympy import *
from sympy.parsing.latex import parse_latex
from sympy.printing import latex

x = symbols('x')
expr_latex = latex(Integral(exp(x)*cos(x),x))
print(expr_latex)
expr2 = parse_latex(expr_latex)
print(expr2) 
