# 26667: Cannot determine truth value of Relational

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26667](https://github.com/sympy/sympy/issues/26667) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-06-04 |
| **Updated** | 2024-06-04 |

## Body

Reopening the issue that was reported in #24045.

The error still occurs with the latest release 1.12.1.

The test added [here](https://github.com/sympy/sympy/blob/8c94201570737a2fc3ef8e9cc53bed01a44e8281/sympy/core/tests/test_expr.py#L2287) fails with the same exception as before:

```
  File "~/.local/lib/python3.11/site-packages/sympy-1.12.1-py3.11.egg/sympy/core/sorting.py", line 297, in ordered
    for k, value in sorted(d.items()):
                    ^^^^^^^^^^^^^^^^^
  File "~/.local/lib/python3.11/site-packages/sympy-1.12.1-py3.11.egg/sympy/core/relational.py", line 510, in __bool__
    raise TypeError("cannot determine truth value of Relational")
```
Is there a way to ensure the `test_expr.py` in `sympy/core/tests` is run?
