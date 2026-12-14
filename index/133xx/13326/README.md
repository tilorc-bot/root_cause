# 13326: `lambdify()` does not respect `modules`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13326](https://github.com/sympy/sympy/issues/13326) |
| **State** | open |
| **Labels** | `printing`, `utilities.lambdify` |
| **Opened** | 2017-09-19 |
| **Updated** | 2019-12-30 |

## Body

Lambda function string is created with following `Printer` in `lamdify()` if `printer=None`(default):
https://github.com/sympy/sympy/blob/3f6bed2a101836db26ed0d7ce19be4e97041dd12/sympy/utilities/lambdify.py#L369-L380

As a result, the first match in `modules` is selected as Printer, and the order of `modules` and other modules are ignored.
For example, if `modules = ["math", "mpmath", "sympy"]`(default option if NumPy is not installed), `MpmathPrinter` is used regardless of whether given expression can be lambdified with Python operations and `math`, e.g., `x**2`, or cannot be lambdified with `mpmath` but can be lambdified with `sympy`(fallback), e.g., `Integral(x)`.
