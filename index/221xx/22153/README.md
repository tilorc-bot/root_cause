# 22153: OracleGate has non-Basic `lambda` arg

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22153](https://github.com/sympy/sympy/issues/22153) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2021-09-25 |
| **Updated** | 2021-09-26 |

## Body

OracleGate's second argument is a lambda (the `oracle`: "unknown callable"). SymPy Basic objects should have all Basic-type objects. This passes through `test_args` because it is skipped.
