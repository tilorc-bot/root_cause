# 22404: add utilities.typing and put SymPy friendly (consistent?) names there

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22404](https://github.com/sympy/sympy/issues/22404) |
| **State** | open |
| **Labels** | `utilities` |
| **Opened** | 2021-11-01 |
| **Updated** | 2021-11-01 |

## Body

In #22401, the Types from typing that interfere with objects imported with `from sympy import *` were renamed: Tuple, Dict, Set, and Union all get imported with a `t` prefix. It was suggested that all types that we use be located in `utilities.typing` and give a consistent name for types that we use in SymPy type checking, e.g. all types appear as tType, _Type, TYPE, Ttype or something like that. So all typing would be imported from there instead of from the standard library.
