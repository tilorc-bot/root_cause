# 27673: Implement comprehensive testing framework for lambdify backends

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27673](https://github.com/sympy/sympy/issues/27673) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-03-01 |
| **Updated** | 2025-03-03 |

## Body

**Description:**

We should implement a more rigorous and comprehensive testing framework for ```lambdify``` backends, as suggested in https://github.com/sympy/sympy/pull/24433#issuecomment-1367541896. This framework would systematically compare outputs from different versions of lambdify (mpmath, cmath, scipy, etc.) for all relevant functions and operations.

**Current situation:**

- Individual test functions are written for each combination of backend and mathematical function.
- This approach is time-consuming and may not provide optimal test coverage.
- Bugs may go undetected due to lack of systematic comparison between backends.

**How we should approach this:**

- Create a testing framework that loops over groups of functions and backends.
- Compare results from different backends to ensure consistency.
- Implement special and random value testing for each function.

**Benefits:**

- Improved test coverage and efficiency.
- Easier addition of new backends or functions to the test suite.
- Immediate detection of inconsistencies between backends.

Originally suggested by @oscarbenjamin in https://github.com/sympy/sympy/pull/24433#issuecomment-1367541896.
