# 14639: ENH: Add the possibility to assume positive/negative real or imaginary part of complex number

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14639](https://github.com/sympy/sympy/issues/14639) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2018-04-17 |
| **Updated** | 2019-02-26 |

## Body

sympy currently does not support to assume positive or negative values of the real or imaginary part of a complex number.

Currently, the solution is to prepare another symbol, which is defined with a real and imaginary part (e.g. a = b + c*sym.I; where for positive real and imaginary part: b, c = sym.symbols('b, c', real=True, positive=True).

An example this would solve is shown here:
https://stackoverflow.com/questions/49852207/assuming-positive-real-part-of-a-complex-number-in-sympy
