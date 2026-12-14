# 17305: ccode doesn't handle matrix Assignments with symbolic shapes

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17305](https://github.com/sympy/sympy/issues/17305) |
| **State** | open |
| **Labels** | `codegen` |
| **Opened** | 2019-07-31 |
| **Updated** | 2019-08-12 |

## Body

Attempting to use `ccode` on an `Assignment` with symbolic dimensions results in an exception:

```python
>> from sympy.abc import N
>> A, B, C = MatrixSymbol('A', N, N), MatrixSymbol('B', N, N), MatrixSymbol('C', N, N)
>> from sympy.codegen import Assignment
>> ccode(Assignment(A, B*C))
TypeError: 'Symbol' object cannot be interpreted as an integer

```

However, C code can be generated for the expression if loops are used the same way that it is done for tensor contractions.


