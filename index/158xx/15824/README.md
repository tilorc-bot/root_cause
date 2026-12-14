# 15824: Fortran printer: Multiple lines

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15824](https://github.com/sympy/sympy/issues/15824) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2019-01-22 |
| **Updated** | 2026-06-15 |

## Body

In `sympy.printing.fcode` on line https://github.com/sympy/sympy/blob/de3c43c77670a1430756e66d2d70975ee9c6affa/sympy/printing/fcode.py#L479 an exception is thrown when ""F77 init./parameter statem. req. multiple lines.". This seems to be the case, at least, when printing `FunctionDefinition` and `FunctionProtoype` see https://github.com/sympy/sympy/blob/de3c43c77670a1430756e66d2d70975ee9c6affa/sympy/printing/fcode.py#L708 and https://github.com/sympy/sympy/blob/de3c43c77670a1430756e66d2d70975ee9c6affa/sympy/printing/fcode.py#L717 as well as the related tests in https://github.com/sympy/sympy/blob/master/sympy/printing/tests/test_fcode.py

Hence, it seems like some functionality to print this on multiple lines is needed. However, some initial debugging says that maybe the the detection for throwing the exception can be improved since the actual methods seems to handle multiple lines.
