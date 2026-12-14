# 27148: Tell `sympy` to try to use the same LaTeX rendering engine as `matplotlib` if `latex` isn't installed?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27148](https://github.com/sympy/sympy/issues/27148) |
| **State** | open |
| **Labels** | `interactive` |
| **Opened** | 2024-10-08 |
| **Updated** | 2024-12-29 |

## Body

I'd like to use Python in Excel to display some LATEX math formulas in cells. 

Creating these images is easy when just using the `sympy` library, but one has to have latex installed. Python in Excel runs on Anaconda distribution and it does not include a standalone LATEX rendering library (that I am aware of).

I came up with a solution to this here, but it's really kludgy:

https://stackoverflow.com/questions/79067766/render-latex-math-in-excel-using-python-in-excel

My idea: `matplotlib`, which comes with Anaconda distribution, is able to render LATEX. I wonder if there's a way to tell `sympy` "fall back" into using the same LATEX rendering library that is being used by `matplotlib`?

