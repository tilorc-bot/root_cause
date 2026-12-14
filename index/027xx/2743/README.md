# 2743: sympy.N(0, 100) returns 0 instead of 0.0000...0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#2743](https://github.com/sympy/sympy/issues/2743) |
| **State** | open |
| **Labels** | `core.evalf`, `floats` |
| **Opened** | 2014-01-08 |
| **Updated** | 2021-11-19 |

## Body

Evaluating sympy.N(x, 10)) on various integers x, produces Floats correct to 10 decimal places, except if x = 0.

For example:

> > > import sympy
> > > print(sympy.N(2, 10))
> > > 2.0000000000
> > > print(sympy.N(1, 10))
> > > 1.0000000000
> > > print(sympy.N(0, 10))
> > > 0

Instead print(sympy.N(0, 10)) should return the Sympy.Float 0.0000000000.

Tested in 0.7.3.

