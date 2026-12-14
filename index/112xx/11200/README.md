# 11200: Mathml printer piecewise error

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11200](https://github.com/sympy/sympy/issues/11200) |
| **State** | open |
| **Labels** | `Wrong Result`, `printing`, `printing.mathml` |
| **Opened** | 2016-06-06 |
| **Updated** | 2019-02-13 |

## Body

Hello,

I am using Python 2.7 with sympy 1.0, and I think I have discovered an error in the implementation of the Mathml printer. It is not able to convert a Piecewise statement to Mathml. It tries to convert it using an apply node, instead of a piecewise one.
## Minimal Code with execution error:

> import sympy
> x = sympy.Symbol('x')
> a = sympy.Piecewise((1, x < 0), (0, True))
> print sympy.printing.mathml(a)
## Second version (no execution error,  but the result is not a valid Mathml code)  :

> import sympy
> x = sympy.Symbol('x')
> a = sympy.Piecewise((1, x < 0), (0, x >= 0))
> print sympy.printing.mathml(a)

