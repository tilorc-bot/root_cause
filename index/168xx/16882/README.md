# 16882: Inconsistent code generation for fractions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16882](https://github.com/sympy/sympy/issues/16882) |
| **State** | open |
| **Labels** | `codegen` |
| **Opened** | 2019-05-23 |
| **Updated** | 2026-11-03 |

## Body

Sympy currently generates C code for fractions in a very inconsistent way:
```
x = sympy.symbols("x")
sympy.printing.ccode(x/3)    # '(1.0/3.0)*x'
sympy.printing.ccode(-x/3)   # '-1.0/3.0*x'
sympy.printing.ccode(3/x)    # '3/x'
sympy.printing.ccode(-3/x)   # '-3/x'
sympy.printing.ccode(1/x)    # '1.0/x'
sympy.printing.ccode(-1/x)   # '-1/x'
```
Somehow the addition of a minus sign removes the (redundant) parenthesis, and in some cases also causes the coefficient to be printed as an integer rather than a floating point number. The latter  is particularly problematic when `x` is complex, because at least in C++, dividing an integer by a (floating point) complex number produces an error. Is there any way to make the behavior more consistent?
