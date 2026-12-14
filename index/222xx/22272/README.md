# 22272: Matrix expressions vs Indexed behavior

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22272](https://github.com/sympy/sympy/issues/22272) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2021-10-13 |
| **Updated** | 2021-10-15 |

## Body

from #22271

There is some divergence in how MatrixSymbol/IndexedBase and MatrixElement/Indexed behave in terms of free symbols and attributes. This should have a look by someone that works with matrix expressions to see if these changes make sense.

Is there are reason to store Indexed.label as a Symbol but MatrixSymbol as a Str?

cf #10265, too, where assumptions can be stored on IndexedBase but not on MatrixSymbol.
