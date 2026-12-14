# 14440: Implement IPython transformer for SymPy token transformations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14440](https://github.com/sympy/sympy/issues/14440) |
| **State** | open |
| **Labels** | `IPython` |
| **Opened** | 2018-03-09 |
| **Updated** | 2018-03-09 |

## Body

SymPy provides multiple token transformation methods in `sympy.parsing.sympy_parser` and `sympy.interactive.session`.

The transformations in the IPython interactive shell(`isympy`) are done by monkey-patching `run_cell`, in `sympy.interactive.session`.

It would be nice to implement them using IPython API, `InputTransformer`.

See #13300 for more details.
