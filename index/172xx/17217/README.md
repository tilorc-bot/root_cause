# 17217: documentation: test(slow=True) undocumented

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17217](https://github.com/sympy/sympy/issues/17217) |
| **State** | open |
| **Labels** | `Documentation`, `Testing` |
| **Opened** | 2019-07-17 |
| **Updated** | 2019-07-17 |

## Body

Given the docstring of `test()` I initially thought that running the "slow" tests required running the python script from command line. Indeed, the table below only mentions a command line parameter `--slow`:
https://github.com/sympy/sympy/blob/a2d65f2a9c6c774404d602a941c09008e100025a/sympy/utilities/runtests.py#L340-L350

... and the corresponding keyword `slow=True` isn't documented. But it is in fact implemented:
https://github.com/sympy/sympy/blob/a2d65f2a9c6c774404d602a941c09008e100025a/sympy/utilities/runtests.py#L519
