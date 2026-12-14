# 25271: print_mathml() does not seem to produce valid output

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25271](https://github.com/sympy/sympy/issues/25271) |
| **State** | open |
| **Labels** | `printing`, `printing.mathml` |
| **Opened** | 2023-06-20 |
| **Updated** | 2024-05-16 |

## Body

I want to use sympy for calculations and display the results in the browser via MathJax. For this, I thought of transferring the data in MathML-format.
Unfortunately, whatever expression I try to print, the result is not valid MathML code according to several MathML viewers I found online, e.g. [this one](https://www.mathjax.org/#demo). These just print the symbols without any operators etc.
Does sympy use a deprecated MathML version?

EDIT:
I tried to input the example from the [documentation](https://docs.sympy.org/latest/tutorials/intro-tutorial/printing.html#mathml)
and received:
```
 x x -1 
```
