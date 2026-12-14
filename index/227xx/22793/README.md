# 22793: `function_range` can falter with high-order polynomials

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22793](https://github.com/sympy/sympy/issues/22793) |
| **State** | open |
| **Labels** | `calculus`, `solvers.solveset` |
| **Opened** | 2022-01-04 |
| **Updated** | 2023-03-10 |

## Body

Some special handling should be done for higher-order polynomials whose critical points may be too complicated to resolve in symbolic form into inf/sup as demonstrated [here in this SO post](https://stackoverflow.com/questions/70546765/sympys-function-range-doesnt-work-for-seemingly-simply-functions):
```python
>>> from sympy import S
>>> from sympy.abc import x
>>> expr = S(1)/2*x**4-2*x**2-S(1)/4*x
>>> function_range(expr, x, S.Reals)
Traceback (most recent call last):
...
TypeError: The computation had not completed because of the undecidable set membership is found in every candidates.
```
