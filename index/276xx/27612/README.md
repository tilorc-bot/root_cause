# 27612: Modular discrete_log some misses solutions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27612](https://github.com/sympy/sympy/issues/27612) |
| **State** | open |
| **Labels** | `ntheory` |
| **Opened** | 2025-02-17 |
| **Updated** | 2026-03-02 |

## Body

The discrete_log functions misses some of the solutions, particularly when:
modulus is unitary:

- discrete_log(1, 0, 2) = "ValueError: Log does not exist", expected: 0
- discrete_log(1, 0, 3) = "ValueError: Log does not exist", expected: 0

when the solution is equal to order, the modulus is small (< 1000) and composite:
- discrete_log(6, 2**2, 2) =  "ValueError: Log does not exist", expected: 2
-  discrete_log(10, 2**4, 2) =  "ValueError: Log does not exist", expected: 4

when modulus is big and composite:
- discrete_log(1073, 29**1, 29) = "ValueError: base is not invertible for the given modulus", expected: 1
