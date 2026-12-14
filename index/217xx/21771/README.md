# 21771: The following equation solving too slow (compared with Wolfram Mathematica)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21771](https://github.com/sympy/sympy/issues/21771) |
| **State** | open |
| **Labels** | `Performance`, `floats`, `polys`, `solvers.solve` |
| **Opened** | 2021-07-23 |
| **Updated** | 2023-05-31 |

## Body

The following expression:

```python3
import sympy

sympy.solve(sympy.Eq(sympy.S('59.0*(1 - 1/(ytm/2 + 1)**16)/(sqrt((ytm/2 + 1)**2) - 1) + 1000/(ytm/2 + 1)**16'), 779.92))
```
Take so long time, I cannot wait for it to return result (after several hours, it still didn't return result).

If I try to solve it in Mathematica `Solve[1000/(1+ytm/2)^16+(118 (1-1/(1+ytm/2)^16))/ytm == 779.92]`, the result will be returned before I rise my `Return` key.
