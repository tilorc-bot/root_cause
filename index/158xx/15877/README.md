# 15877: Add support for configuration of the MathML printers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15877](https://github.com/sympy/sympy/issues/15877) |
| **State** | open |
| **Labels** | `Easy to Fix`, `printing`, `printing.mathml` |
| **Opened** | 2019-01-29 |
| **Updated** | 2026-11-04 |

## Body

Currently, it is not possible to control the output of the MathML printers in detail (which is possible for e.g. the LaTeX printer). Two such cases are suggested in https://github.com/sympy/sympy/issues/14033#issuecomment-458457916 and https://github.com/sympy/sympy/issues/15871

The purpose here would be to introduce the additional code for easily allow adding flags to the MathML printers. Could easily be combined with e.g . https://github.com/sympy/sympy/issues/14033#issuecomment-458457916 , basically adding a setting check at https://github.com/sympy/sympy/blob/37c6d80a6080e8f72f33565fea1956c3ff28dfcf/sympy/printing/mathml.py#L789

This should probably only apply to the `MathMLPresentationPrinter` although the setting should be possible to pass through the `MathMLPrinter`as well. The reason is that the `MathMLContentPrinter` is just for content, not for presentation, and, hence, most flags will not be applicable.
