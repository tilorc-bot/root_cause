# 20256: Remove deprecated sympy.printing.ccode, sympy.printing.fcode, and sympy.printing.cxxcode modules

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20256](https://github.com/sympy/sympy/issues/20256) |
| **State** | open |
| **Labels** | `Deprecation Removal`, `printing` |
| **Opened** | 2020-10-13 |
| **Updated** | 2020-10-16 |

## Body

The submodules `sympy.printing.ccode`, `sympy.printing.fcode`, and `sympy.printing.cxxcode` were renamed to `sympy.printing.c`, `sympy.printing.fortran`, and `sympy.printing.cxx`, respectively. These modules were renamed because they conflict with the corresponding function names. This causes issues because `from sympy.printing import ccode` can give the function or the module, depending on whether the `ccode` submodule has been imported yet or not. See https://github.com/sympy/sympy/issues/20234#issuecomment-707574283 for a technical discussion on why this happens.

The old module names were kept intact because some public names in them are only accessible from the submodule, such as the `C99CodePrinter` class. Code that uses these should rename any imports using `sympy.printing.ccode` to `sympy.printing.c`, and so on.

This deprecation was added in SymPy 1.7.

See https://github.com/sympy/sympy/pull/20250, https://github.com/sympy/sympy/issues/20234, and https://github.com/sympy/sympy/pull/19908.
