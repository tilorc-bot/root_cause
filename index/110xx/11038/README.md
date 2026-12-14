# 11038: Support cse in the codegen module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11038](https://github.com/sympy/sympy/issues/11038) |
| **State** | open |
| **Labels** | `utilities.codegen` |
| **Opened** | 2016-04-20 |
| **Updated** | 2017-08-22 |

## Body

All of the code generators need an option to use common sub expression elimination on the expressions.

Related issues:
- #11035 
- Potential fix: https://github.com/sympy/sympy/pull/10486

