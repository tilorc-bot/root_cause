# 11023: LambdaPrinter and NumPyPrinter should have their own print methods

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11023](https://github.com/sympy/sympy/issues/11023) |
| **State** | open |
| **Labels** | `printing`, `utilities.lambdify` |
| **Opened** | 2016-04-18 |
| **Updated** | 2016-04-18 |

## Body

Right now LambdaPrinter and NumPyPrinter just inherit the print method `_sympystr` from StrPrinter. They should have their own printers, so that it's easier to define lambdify behavior for custom subclasses. 

