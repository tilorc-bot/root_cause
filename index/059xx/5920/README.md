# 5920: The test runner should convert warnings to exceptions.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5920](https://github.com/sympy/sympy/issues/5920) |
| **State** | open |
| **Labels** | `Bug`, `Testing`, `imported` |
| **Opened** | 2011-11-04 |
| **Updated** | 2021-11-19 |

## Body

```
This is related to 2492.

When the test runner runs, it should convert all warnings to exceptions (using warnings.filterwarnings), so that they are considered failures.
```

Original issue for #5920: http://code.google.com/p/sympy/issues/detail?id=2821
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #5591

