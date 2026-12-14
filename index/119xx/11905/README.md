# 11905: Disregarded parameter iszerofunc in methods inverse_LU, LUdecomposition and LUsolve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11905](https://github.com/sympy/sympy/issues/11905) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2016-12-04 |
| **Updated** | 2019-03-13 |

## Body

The methods `inverse_LU`, `LUdecomposition` and `LUsolve` take parameter `iszerofunc`. However, they fail to pass this paramerer to the more low-level methods `LUsolve` and `LUdecomposition_Simple` (passing the default value `_iszero` instead).
