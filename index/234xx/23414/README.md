# 23414: Function to test the distributions are exactly as expected

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23414](https://github.com/sympy/sympy/issues/23414) |
| **State** | open |
| **Labels** | `Testing`, `stats` |
| **Opened** | 2022-04-24 |
| **Updated** | 2022-05-31 |

## Body

In `SymPy` different libraries like `SciPy`,  `NumPy`, `PyMC3` can be used to sample distributions and
sometimes, different libraries use slightly different conventions for the parameters of the distributions. It's usually not the case, but it's better to check.
Therefore, there's a need to add a function which could test that the distributions are exactly as expected.
